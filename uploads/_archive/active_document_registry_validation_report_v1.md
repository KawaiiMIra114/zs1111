# 《镇锁》active_document_registry_v1 验证报告 v1

> 验证日期：2026-04-10  
> 验证范围：`/mnt/d/axm/ds3/zsv2/zs1111/uploads` 全量文档语料  
> 结论：`active_document_registry_v1.md` 已冻结为历史索引；现役引用应切换到 `document_registry_v2.*` 与 `*_document_manifest.json`。

---

## 一、执行摘要

- 扫描物理文件：105
- legacy registry 对账条目：52
- 对账结果：
  - `exact_match`: 19
  - `renamed_present`: 31
  - `wrong_mapping`: 1
  - `missing`: 1

核心结论：
- 旧 registry 最大问题不是“文档大量缺失”，而是“逻辑名/短文件名”与“真实 UUID 前缀物理文件”长期漂移。
- `Shadow Archive Bible v1` 存在实质性错配，属于 P1。
- `Phase 5 Closure` 被标成现役，但语料中未找到对应物理文件，属于 P1。
- 本文件内部存在层级混排与重复标题，不能继续充当生产入口。

---

## 二、P1 问题

### P1-001 `Shadow Archive Bible v1` 错配

- legacy 声称文件名：`zhen_suo_admin_shadow_archive_ia_page_bible_v1.md`
- 实际逻辑文档：`Admin & Shadow Archive Bible v1`
- 实际物理文件：`b1e6da02-6de7-44bc-a3e3-e707f5da0389_b3b5dc98-e506-44bb-9b68-22650d3ef3a6_zhen_suo_admin_shadow_archive_bible_v_1.md`
- 错配文件：`22f5d17c-7cde-4aac-8ec1-9b5d9a38693d_c9464715-fa07-46bb-aed5-64379c750f8f_zhen_suo_admin_shadow_archive_ia_page_bible_v_1.md`
- 风险：自动加载会把 Bible 与 IA+Page Bible 混为一份，导致结构定义与叙事约束串档。

### P1-002 `Phase 5 Closure` 误标现役

- legacy 声称文件名：`zhen_suo_phase_5_comprehensive_closure_v1.md`
- 物理扫描结果：未找到该文件
- 仅发现历史稿：`d2374c72-8f08-4204-ac3b-4d2c2feb93e8_bd62368c-7923-42a1-9db6-33f436926dc8_zhen_suo_phase_5_copywriting_v_1.md.DEPRECATED`
- 风险：下游若信任旧 registry，会把不存在的现役文件当作真实依赖。

---

## 三、P2 问题

### P2-001 短文件名与物理文件名系统性漂移

典型样例：
- `canon_bible_v2.md` → `c1fab5ee-29e4-4055-854b-a3902e530606_e50f6389-0fc0-409b-ac93-751248aead0d_zhen_suo_canon_bible_v_2.md`
- `experience_bible_v2.md` → `2343dffb-56ef-4594-a352-d854a77c3c85_92f5c602-fd8c-40d2-bd81-915918aa45d2_zhen_suo_experience_bible_v_2.md`
- `page_id_visible_label_ssot.md` → `e08c128c-3037-47d0-b81b-f695ab67003f_189313b6-e2c9-4299-bd98-7ce3d94e3050_page_id_visible_label_ssot.md`

影响：
- 旧 registry 不能直接作为脚本输入；文件存在不等于短文件名存在。
- 任何依赖 basename 精确匹配的自动化都会误判 missing。

### P2-002 版本标签口径不统一

- legacy 写法：`SSOT v1`
- 物理文件标题：`v1.0`
- 历史审计文本中还存在 `v1.2` 口头引用

处理原则：
- 以后统一以物理文件标题 + v2 registry 映射为准，不再用口头版本号代替真实文件身份。

### P2-003 结构层级混排

- 文件内出现两段 `## 🟢 L3 - 工程技术层`
- 第二段实际混入门控/机制规格，与前段工程表结构不一致
- L2 文案层被夹在 L3 表之间，阅读与解析都容易误解

---

## 四、处置结果

已生成并落盘：
- `document_registry_v2.json`
- `document_registry_v2.csv`
- `document_registry_v2.md`
- `core_document_manifest.json`
- `archive_document_manifest.json`

已执行：
- 在 `active_document_registry_v1.md` 顶部添加冻结说明与替代入口
- 将 legacy registry 降级为历史记录，不再作为现役单一真理源

---

## 五、后续使用规则

- 机器读取：优先使用 `document_registry_v2.json`
- 人工查阅：优先使用 `document_registry_v2.md`
- 只取现役核心/生产文档：使用 `core_document_manifest.json`
- 查审计、计划、废弃与历史材料：使用 `archive_document_manifest.json`
- 不再新增任何依赖 `active_document_registry_v1.md` 的自动化逻辑

---

## 六、验证结论

`active_document_registry_v1.md` 可以保留，但只能作为 frozen legacy 文档存在；自本报告起，`document_registry_v2.*` 与 manifests 才是《镇锁》文档治理的有效入口。
