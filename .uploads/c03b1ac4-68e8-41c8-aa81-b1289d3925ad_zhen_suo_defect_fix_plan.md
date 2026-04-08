# 《镇锁》缺陷修复计划

## 摘要

修复完善计划执行后发现的 6 项缺陷：1 项严重（OA 层时间线错误）、3 项中等（生产总表未同步、FR-FRAG-01 一致性、计划文件 ID 错误）、2 项轻微（Phase 6 文件未创建、验证报告误报澄清）。

---

## 当前状态分析

### 缺陷 1（🔴 严重）：OA 层时间线与 Canon Bible 不一致
- **文件**：`/workspace/zhen_suo_phase_4_oa_copywriting_v1.md`
- **现状**：OA-MNT-01 使用 2024-10-02 至 10-19 日期（26 处），OA-IMG-01 使用 2024-09-15，OA-NOTE-01 使用 2024-10-17，OA-LINK-EXEC-01 使用 2024-09-28 至 10-17，OA-PROC-01 使用 2024-09-20 至 09-22，OA-HR-01 使用 2024-06 至 10 月
- **Canon 正典**：赵启活动期为 2024-01 至 03-19，玩家进入约 03-20
- **正确时间线**：OA 层是赵启在调查过程中留下的内部系统记录，应使用 **2024-01 中旬至 03-19** 之间的日期

### 缺陷 2（🟡 中等）：Content Production Master Sheet 未同步
- **文件**：`/workspace/.uploads/233a2db7-85ea-4007-8e2e-cb5e3aed0877_zhen_suo_content_production_master_sheet_v_1.md`
- **现状**：Phase 6 任务表中仍将 CL-ART-01/03、AD-TICKET-THD-01、SA-ARCH-SUP-01、AD-LOG-02、OA-HR-01、TM-AFTER-A/B/C-01 标记为"文案待产"
- **实际**：这些页面在新建文案文件中已有完整文案

### 缺陷 3（🟡 中等）：FR-FRAG-01 一致性未验证
- **文件 A**：`/workspace/zhen_suo_phase_2_fr_full_copywriting_v1.md`（新建）
- **文件 B**：`/workspace/.uploads/bd62368c-7923-42a1-9db6-33f436926dc8_zhen_suo_phase_5_copywriting_v_1.md`（已有）
- **现状**：两份文件都包含 FR-FRAG-01 的文案，但未经交叉比对

### 缺陷 4（🟡 中等）：计划文件页面 ID 错误
- **文件**：`/workspace/.trae/documents/zhen_suo_document_completion_plan.md`
- **现状**：计划中列出 `SR-NEWS-01` 和 `SR-MAIL-01`，实际 IA 定义中不存在这两个 ID
- **正确**：应为 `SR-PHT-03` 和 `SR-PHT-06`

### 缺陷 5（🟢 轻微）：Phase 6 补厚文件未创建
- **现状**：计划列出 `zhen_suo_phase_6_polish_copywriting_v1.md` 但未创建
- **实际需求**：该文件用于记录 P2 页面补全状态和风格统一 pass 结果

### 缺陷 6（🟢 轻微）：验证报告误报未澄清
- **文件**：`/workspace/zhen_suo_full_chain_validation_report_v1.md`
- **现状**：报告将 FR-SUP-01、OA-DNR-01、OA-B2-01、TM-INPUT-01、TM-AFTER-A/B/C-01 标记为"缺失"
- **实际**：这些页面在 Phase 2-5 文案稿中已有完整文案

---

## 提案变更

### 修复 1：OA 层时间线修正（26 处日期替换）

将所有 OA 层日期从 9-10 月对齐到 1-3 月。映射规则：

| 原日期 | 修正日期 | 逻辑 |
|--------|---------|------|
| 2024-09-15 | 2024-01-15 | OA-IMG-01 扫描日期，赵启早期调查 |
| 2024-09-20 | 2024-02-08 | OA-PROC-01 采购日期 |
| 2024-09-21 | 2024-02-09 | OA-PROC-01 审批日期 |
| 2024-09-22 | 2024-02-10 | OA-PROC-01 验收日期 |
| 2024-09-28 | 2024-02-20 | OA-LINK-EXEC-01 记录 #001 |
| 2024-10-02 | 2024-02-25 | OA-MNT-01 维护日志 #001 |
| 2024-10-03 | 2024-02-26 | OA-LINK-EXEC-01 记录 #002 |
| 2024-10-05 | 2024-02-28 | OA-MNT-01 维护日志 #002 |
| 2024-10-08 | 2024-03-01 | OA-HR-01 转介日期 |
| 2024-10-09 | 2024-03-02 | OA-MNT-01 维护日志 #003 |
| 2024-10-11 | 2024-03-05 | OA-LINK-EXEC-01 记录 #003 |
| 2024-10-14 | 2024-03-08 | OA-MNT-01 维护日志 #004 |
| 2024-10-17 | 2024-03-11 | OA-NOTE-01 / OA-LINK-EXEC-01 #004 |
| 2024-10-19 | 2024-03-14 | OA-MNT-01 维护日志 #005 + 最后登录 |
| 2024-06 ~ 2024-10 | 2024-01 ~ 2024-03 | OA-HR-01 时间范围 |

**文件**：`/workspace/zhen_suo_phase_4_oa_copywriting_v1.md`

### 修复 2：Content Production Master Sheet 同步

更新 Phase 6 任务表，将已有文案的页面标记为"已完成"：

| 页面 | 原状态 | 新状态 | 文案来源 |
|------|--------|--------|---------|
| CL-ART-01 | 文案待产 | ✅ 已完成 | phase_1_cl_subpages |
| CL-ART-03 | 文案待产 | ✅ 已完成 | phase_1_cl_subpages |
| AD-TICKET-THD-01 | 文案待产 | ✅ 已完成 | phase_3_ad_sa |
| SA-ARCH-SUP-01 | 文案待产 | ✅ 已完成 | phase_3_ad_sa |
| AD-LOG-02 | 文案待产 | ✅ 已完成 | phase_3_ad_sa |
| OA-HR-01 | 文案待产 | ✅ 已完成 | phase_4_oa |
| TM-AFTER-A/B/C-01 | 文案待产 | ✅ 已完成 | Phase 4 文案稿（已有） |
| SA-FRAG-01/02 | P2 | ✅ 已完成 | Phase 5 文案稿（已有） |
| FR-FRAG-01 | P2 | ✅ 已完成 | Phase 5 文案稿 + phase_2_fr |
| OA-FRAG-01/02 | P2 | ✅ 已完成 | Phase 5 文案稿（已有） |
| CL-FRAG-01 | P2 | ✅ 已完成 | phase_1_cl_subpages |

**文件**：`/workspace/.uploads/233a2db7-85ea-4007-8e2e-cb5e3aed0877_zhen_suo_content_production_master_sheet_v_1.md`

### 修复 3：FR-FRAG-01 一致性验证

读取两份文件中的 FR-FRAG-01 内容，比对：
- 触发词是否一致（`err_code_7x`）
- UI 容器描述是否一致（极度破损控制台）
- 碎片内容核心信息是否一致（物理哀嚎、赵启维护日志）
- Output Terms 是否一致

如果不一致，以 Phase 5 文案稿为准，更新 FR 层文案中的 FR-FRAG-01。

**文件**：
- `/workspace/zhen_suo_phase_2_fr_full_copywriting_v1.md`
- `/workspace/.uploads/bd62368c-7923-42a1-9db6-33f436926dc8_zhen_suo_phase_5_copywriting_v_1.md`

### 修复 4：计划文件页面 ID 修正

将计划文件中所有 `SR-NEWS-01` 替换为 `SR-PHT-03`，`SR-MAIL-01` 替换为 `SR-PHT-06`。

**文件**：`/workspace/.trae/documents/zhen_suo_document_completion_plan.md`

### 修复 5：创建 Phase 6 补厚文件

创建 `zhen_suo_phase_6_polish_copywriting_v1.md`，内容为补厚状态记录：
- 各 P2 页面完成状态
- 风格统一 pass 结果
- 冗余链验证结果
- 碎片链端到端可达性确认

**文件**：`/workspace/zhen_suo_phase_6_polish_copywriting_v1.md`（新建）

### 修复 6：验证报告误报澄清

在验证报告中添加勘误说明，澄清 FR-SUP-01、OA-DNR-01、OA-B2-01、TM-INPUT-01、TM-AFTER-A/B/C-01 的文案实际存在于 Phase 2-5 文案稿中。

**文件**：`/workspace/zhen_suo_full_chain_validation_report_v1.md`

---

## 假设与决策

1. OA 层日期映射：将 9-10 月整体平移到 2-3 月，保持内部相对顺序不变
2. FR-FRAG-01 以 Phase 5 文案稿为权威来源
3. Phase 6 文件为状态记录文件，不包含新文案

## 验证步骤

1. OA 层：Grep 搜索 `2024-09|2024-10|2024-11|2024-12`，确认零匹配
2. OA 层：Grep 搜索 `2024-0[1-3]`，确认所有日期在 01-03 月范围内
3. 生产总表：确认 Phase 6 任务表中无"文案待产"标记
4. FR-FRAG-01：确认两份文件中的触发词和核心内容一致
5. 计划文件：确认无 SR-NEWS-01 和 SR-MAIL-01
