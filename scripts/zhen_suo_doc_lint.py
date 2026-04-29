#!/usr/bin/env python3
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPLOADS = ROOT / 'uploads'

errors = []


def add(rule, path, message):
    errors.append({'rule': rule, 'path': str(path), 'message': message})


files = sorted(p for p in UPLOADS.iterdir() if p.is_file())
file_names = {p.name for p in files}
md_files = [
    p for p in files
    if p.suffix.lower().startswith('.md')
    or '.md.' in p.name.lower()
    or p.name.lower().endswith('.deprecated')
]

texts = {}
for p in md_files:
    try:
        texts[p.name] = p.read_text(encoding='utf-8-sig')
    except Exception as e:
        add('LINT-000', p, f'read_error: {e}')

active_names = set()
try:
    core_manifest = json.loads((UPLOADS / 'core_document_manifest.json').read_text(encoding='utf-8-sig'))
    active_names = {
        e['logical_name']
        for e in core_manifest.get('entries', [])
        if e.get('lifecycle') == 'active'
    }
except Exception as e:
    add('LINT-001', UPLOADS / 'core_document_manifest.json', f'core manifest parse error: {e}')

# LINT-002: generated registry artifacts must exist.
for target in [
    'document_registry_v2.json',
    'document_registry_v2.csv',
    'document_registry_v2.md',
    'core_document_manifest.json',
    'archive_document_manifest.json',
]:
    if target not in file_names:
        add('LINT-002', UPLOADS, f'missing generated artifact: {target}')

# LINT-003: single active gate spec exists; legacy gate docs must not pretend to be active.
active_gate = 'zhen_suo_unified_gate_projection_spec_v2.md'
if active_gate not in file_names:
    add('LINT-003', UPLOADS, 'missing active gate spec v2')

legacy_gate_docs = [
    'gate_logic_spec_v1.md',
    'bdeb06b0-a5a1-4d40-bcd2-95c138da8c2b_zhen_suo_gate_logic_specification_v1.md',
    'phase_4_oa_supplement_b2_dnr.md',
]
for name in legacy_gate_docs:
    text = texts.get(name, '')
    if text and 'legacy' not in text.lower() and 'merged into active canon' not in text.lower():
        add('LINT-003', UPLOADS / name, 'legacy gate-related doc not explicitly frozen/merged')

# LINT-004: production sheet page IDs must exist in SSOT.
sheet = 'ba22dcbc-f666-46ed-a0e2-1a33126ee633_233a2db7-85ea-4007-8e2e-cb5e3aed0877_zhen_suo_content_production_master_sheet_v_1.md'
ssot = 'e08c128c-3037-47d0-b81b-f695ab67003f_189313b6-e2c9-4299-bd98-7ce3d94e3050_page_id_visible_label_ssot.md'
if sheet in texts and ssot in texts:
    ssot_ids = set(re.findall(r'\|\s*([A-Z]{2,}(?:-[A-Z0-9]+)+-\d{2})\s*\|', texts[ssot]))
    sheet_ids = set(re.findall(r'\|\s*([A-Z]{2,}(?:-[A-Z0-9]+)+-\d{2})\s*\|', texts[sheet]))
    ignore_prefixes = ('PDB-', 'IA-', 'PB-', 'ART-', 'UI-')
    for pid in sorted(sheet_ids - ssot_ids):
        if not pid.startswith(ignore_prefixes):
            add('LINT-004', UPLOADS / sheet, f'page id missing in SSOT: {pid}')

# LINT-005: active docs must not reference Gate Logic Spec v1 as an active dependency.
for name in sorted(active_names & set(texts.keys())):
    for idx, line in enumerate(texts[name].splitlines(), start=1):
        if 'Gate Logic Spec v1' in line and 'legacy' not in line.lower() and '历史' not in line:
            add('LINT-005', f'{UPLOADS / name}:{idx}', 'active doc references Gate Logic Spec v1')

# LINT-006: no player-visible permission/unlock/progress wording, except explicit ban examples.
forbidden_visible = [
    '权限不足',
    '需要更高权限',
    'ACCESS_LEVEL',
    '未解锁',
    '还差 X 个碎片',
    '收集进度：X/7',
    '只剩最后',
    'EXECUTE PROTOCOL',
    '输入 EXECUTE',
]
allowed_context = ['禁止', '不得', '不能', '绝不能', '避免', '禁用', '历史参考', 'legacy', '取代关系']
for name in sorted(active_names & set(texts.keys())):
    for idx, line in enumerate(texts[name].splitlines(), start=1):
        for pat in forbidden_visible:
            if pat in line and not any(marker in line for marker in allowed_context):
                add('LINT-006', f'{UPLOADS / name}:{idx}', f'forbidden visible wording: {pat}')

# LINT-007: TM-INPUT-01 must be an execution submit page.
tm_docs = [
    '6dccc010-cdb3-4a3b-adbc-912384e2569f_zhen_suo_phase_4_tm_copywriting_v1.md',
    '1f854069-5ddb-4571-a6e7-1a3d1ac29899_d991b573-e5bb-454f-9dd4-97b5bc74c843_zhen_suo_terminal_ending_bible_v_1.md',
]
if not any('TM-INPUT-01' in texts.get(name, '') and 'GATE_EXECUTION_SUBMIT' in texts.get(name, '') for name in tm_docs):
    add('LINT-007', UPLOADS, 'TM-INPUT-01 missing GATE_EXECUTION_SUBMIT definition')

# LINT-008: active docs must not cite deprecated/missing Phase 5 as source.
for name in sorted(active_names & set(texts.keys())):
    if name.startswith('document_registry_v2') or 'universal_document_review_system' in name:
        continue
    text = texts[name]
    if 'phase_5_copywriting_v_1.md.DEPRECATED' in text or 'Phase 5 文案稿' in text:
        add('LINT-008', UPLOADS / name, 'active doc references deprecated/missing Phase 5 source')

# LINT-009: registry/manifests should have matching declared counts.
for manifest_name, count_field in [
    ('core_document_manifest.json', 'count'),
    ('archive_document_manifest.json', 'count'),
    ('document_registry_v2.json', 'file_count'),
]:
    try:
        data = json.loads((UPLOADS / manifest_name).read_text(encoding='utf-8-sig'))
        expected = len(data.get('entries', []))
        if data.get(count_field) != expected:
            add('LINT-009', UPLOADS / manifest_name, f'{count_field}={data.get(count_field)} but entries={expected}')
    except Exception as e:
        add('LINT-009', UPLOADS / manifest_name, f'parse error: {e}')

result = {
    'status': 'PASS' if not errors else 'FAIL',
    'error_count': len(errors),
    'errors': errors,
}
print(json.dumps(result, ensure_ascii=False, indent=2))
