# 《镇锁》缺陷闭环矩阵 v1

> 状态：ACTIVE  
> 目的：把“发现缺陷”“已改文件”“已验证”“正式关闭”拆成不同状态，明确 `FIX_APPLIED` 与 `CLOSED` 不等价。

---

## 1. 生命周期定义

| 状态 | 含义 | 是否可继续流转 |
|---|---|---|
| `OPEN` | 缺陷已确认，尚未落改动 | 是 |
| `FIX_IN_PROGRESS` | 正在修改文档/实现 | 是 |
| `FIX_APPLIED` | 改动已落到目标文件，但尚未完成交叉验证 | 是 |
| `VERIFICATION_PENDING` | 已提交验证清单，等待人工/脚本/回归验证 | 是 |
| `VERIFIED` | 验证通过，证据齐全 | 是 |
| `CLOSED` | 已验证且已在注册表/总表/报告中同步闭环 | 否 |
| `REOPENED` | 已关闭后发现仍有断裂 | 是 |
| `WONT_FIX` | 决定不修 | 否 |

强制规则：

- `FIX_APPLIED` 只表示“文件改了”，不表示“问题闭了”
- 只有 `VERIFIED` 之后，且治理文档已同步，才允许 `CLOSED`
- 任何影响多份文档的一致性缺陷，必须在 registry / sheet / report 全同步后才可关闭

---

## 2. 缺陷矩阵

| Defect ID | 主题 | 现状 | 证据文件 | 下一步关闭条件 |
|---|---|---|---|---|
| `REG-001` | legacy registry 错配与重复分层 | `VERIFIED` | `active_document_registry_v1.md`, `document_registry_v2.md`, `document_registry_v2.json`, `document_registry_v2.csv`, `core_document_manifest.json` | 新增 L3 实体已入 registry/manifests，待 lint 后可闭环 |
| `REG-002` | `Phase 5 Closure` 现役状态确认 | `VERIFIED_CLOSED` | `phase_5_closure_copywriting_v1.md`, `core_document_manifest.json`, `document_registry_v2.json` | Phase 5 Closure 已作为活跃收束文案纳入 registry/manifests；旧版 Phase 5 废弃稿仅保持归档历史参考，不得覆盖现役 Phase 5 Closure |
| `GATE-001` | Gate 语义仍混用软/硬/权限式表述 | `VERIFIED` | `zhen_suo_unified_gate_projection_spec_v2.md`, `database_schema_v1.md`, `api_endpoint_definitions_v1.md` | 已统一为 gate/access/projection/structure 语言；DB/API 口径一致，lint PASS | 
| `GATE-002` | OA-B2-01 / OA-DNR-01 软门未并回主规范 | `VERIFIED` | `zhen_suo_unified_gate_projection_spec_v2.md`, `database_schema_v1.md`, `api_endpoint_definitions_v1.md` | OA-B2-01 / OA-DNR-01 已并回 unified gate spec，且 DB/API 已同步统一门定义；lint PASS |
| `TERM-001` | 术语真义分散、口径漂移 | `VERIFIED` | `zhen_suo_term_truth_glossary_v1.md`, `zhen_suo_content_production_master_sheet_v_1.md`, `zhen_suo_full_chain_validation_report_v1.md` | 术语真义表已建立，并被生产总表与 QA 文档显式引用为权威基准 |
| `FLOW-001` | 人物汇合与论坛导流未独立冻结 | `VERIFIED` | `zhen_suo_character_convergence_map_v1.md`, `zhen_suo_forum_routing_map_v1.md`, `core_document_manifest.json`, `document_registry_v2.*` | 两份冻结文档已落盘，并已入 registry/json/csv/core manifest；lint PASS |
| `DATA-001` | DB/API 使用旧 gate 状态模型 | `VERIFIED` | `database_schema_v1.md`, `api_endpoint_definitions_v1.md`, `error_handling_protocol_v1.md`, `zhen_suo_unified_gate_projection_spec_v2.md` | 已迁移到 access/projection/structure 模型，并补齐 `ERR-*` + runtimeCode 双层错误语义；lint PASS |
| `QA-001` | 自动校验入口缺失 | `VERIFIED` | `zhen_suo_document_lint_spec_v1.md`, `scripts/zhen_suo_doc_lint.py`, `search_trigger_map_v1.md`, `error_handling_protocol_v1.md` | 已补跑 lint：PASS / error_count=0；新文档实体与 registry/manifests 一致 |

---

## 3. 关闭门槛

一个缺陷从 `FIX_APPLIED` 到 `CLOSED`，至少满足：

- 已列明受影响文件
- 已完成至少一次交叉验证
- 已更新 production / registry / validation report 中的引用入口
- 已有可追溯证据（lint、diff、报告或验证记录）

---

## 4. 验收清单

- 任一缺陷都可区分“代码/文档已改”与“闭环已完成”
- 报告、计划、总表、注册表对同一缺陷状态一致
- 不再出现“已修复但未验证仍标关闭”的写法
