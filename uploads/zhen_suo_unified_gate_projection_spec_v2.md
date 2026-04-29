# 《镇锁》Unified Gate, Projection & Execution Spec v2

> 版本：v2.0  
> 状态：ACTIVE / SSOT  
> 生效日期：2026-04-10  
> 取代关系：统一吸收 `gate_logic_spec_v1.md`、`zhen_suo_gate_logic_specification_v1.md`、`phase_4_oa_supplement_b2_dnr.md` 中的门控定义，以及 `Unified Correction & Integration Patch v1` 中与 gate / projection / execution 相关的强制修订口径。  
> 上位依赖：`Retrieval, Trigger & Boundary Bible v1`、`page_id_visible_label_ssot.md`、`Terminal & Ending Bible v1`、`OA Bible v1`

---

## 1. 目标

本稿只解决四件事：

- 统一《镇锁》的门控语义，不再并存两套 gate spec
- 明确 RTB / OA / TM / Terminal 在“搜索、投影、执行”上的边界
- 把 OA-B2-01 / OA-DNR-01 的软门规则并回主规范
- 把终局层的“执行提交”与普通搜索彻底分离

本稿生效后：

- `Gate Logic` 的唯一现役解释以本稿为准
- 旧稿可保留，但只能作为历史来源，不可再单独定义新规则
- 任何下位 Bible / Page Bible / 生产总表 / DB / API 若与本稿冲突，以本稿为准

---

## 2. 单一原则

### 2.1 一个输入面，两种运行模式

全游戏只有一个统一搜索框，但底层只允许两种模式：

- `RETRIEVAL`：检索/触发模式，用于 SR / CL / FR / AD / SA / OA
- `EXECUTION_SUBMIT`：执行提交模式，只允许在 `TM-INPUT-01` 内生效

禁止第三种半搜索半执行的混合模式。

### 2.2 默认返回的是投影，不是权限报错

《镇锁》不使用“你没有权限”作为主要失败语义。  
未满足条件时，只允许返回以下三类结果：

- `QUERY_INSUFFICIENT`：查询过宽、精度不够、对象语境不足
- `RESTRICTED_PROJECTION`：可给出残影/摘要/字段遮罩，但不暴露核心内容
- `STRUCTURE_INCOMPLETE`：仅用于终局结构未闭合、节点响应不足、执行条件不成立

### 2.3 深层记录必须由组合词或结构条件触发

- 裸词只能拉出公开投影或结果簇入口
- 深层记录必须由组合 Trigger Terms 或结构条件触发
- 论坛层“结果簇”是审批特例，不是默认搜索返回

---

## 3. 统一枚举

### 3.1 Projection Level

| 枚举 | 中文 | 用途 |
|---|---|---|
| `PUBLIC` | 公开投影 | 表层可见信息、基础摘要、入口页 |
| `EVIDENCE` | 证据投影 | 脱敏后的证据、后台残片、影子档案差异节选 |
| `RESTRICTED` | 受限投影 | 可以看见对象轮廓，但关键字段遮罩或不完整 |
| `EXECUTION` | 执行投影 | 终局条件、执行说明、执行接口、执行结果 |

说明：

- `RESTRICTED` 是投影形态，不是权限等级
- `EXECUTION` 只用于终局层及其直接前置结构页

### 3.2 Gate Type

| 枚举 | 中文 | 含义 |
|---|---|---|
| `GATE_NONE` | 无门 | 命中即返回目标内容 |
| `GATE_PRECISION` | 精度门 | 由 Trigger 组合精度决定能否进入深层记录 |
| `GATE_RESTRICTED_PROJECTION` | 受限投影门 | 页面可见，但默认只给摘要/遮罩版 |
| `GATE_STRUCTURE` | 结构门 | 由碎片链、结构完整度、前置对象闭合决定 |
| `GATE_EXECUTION_SUBMIT` | 执行提交门 | 仅 `TM-INPUT-01` 可用，输入不再执行搜索而是提交方案 |

### 3.3 Retrieval / Execution Mode

| 枚举 | 含义 | 适用范围 |
|---|---|---|
| `RETRIEVAL` | 普通触发网络检索 | SR / CL / FR / AD / SA / OA / TM 非输入页 |
| `EXECUTION_SUBMIT` | 终局提交模式 | 仅 `TM-INPUT-01` |

---

## 4. 层级边界

### 4.1 RTB（全局）

RTB 冻结的是：

- Trigger / Echo / Output Terms 三分法
- 统一搜索框 + 关键词触发网络
- 结果簇的例外条件
- 深层记录不得被通用搜索引擎化

RTB 不直接负责：

- 具体页面是否进入受限投影
- OA-B2 / OA-DNR 的局部软门条件
- TM 终局执行提交的交互切换

这些由本稿下推落地。

### 4.2 OA（系统真相层）

OA 层只允许：

- `RETRIEVAL` 模式
- `PUBLIC` / `EVIDENCE` / `RESTRICTED` 三种投影
- 通过局部受限投影门，逐步放出 B2 / DNR 真相页

OA 层禁止：

- 直接进入执行提交
- 用“访问级别告警”炫耀更深层秘密
- 把敏感字段写成未鉴权即可全开浏览

### 4.3 TM / Terminal（终局执行层）

TM 层分两段：

- `TM-HUB-01`、`TM-COND-01`、`TM-EXEC-01` 仍处于 `RETRIEVAL` 模式，但投影级别是 `EXECUTION`
- `TM-INPUT-01` 开始切为 `EXECUTION_SUBMIT`

进入 `TM-INPUT-01` 后：

- 搜索框 UI 可复用，但行为必须熔断普通检索
- 输入 `TaiYiJiuKu`、`烈火`、`替换/上行` 时，系统判定的是提交方案，不是搜词
- 若 C 条件未闭合，只能回 `STRUCTURE_INCOMPLETE`，禁止回任何游戏化锁定提示

---

## 5. OA 关键页统一门控

### 5.1 OA-B2-01 / OA-DNR-01 统一规则

这两个页面共享同一套门控定义：

- `page_ids`: `OA-B2-01`, `OA-DNR-01`
- `gate_type`: `GATE_RESTRICTED_PROJECTION`
- `default_projection`: `RESTRICTED`
- `full_projection`: `EVIDENCE`

### 5.2 解锁条件（满足任一即可）

- `fragment_count >= 3`
- `sa_chain_completed == true`
- `oa_mnt_annotations_complete == true AND searched_exec_interface == true`

### 5.3 明确禁止的错误实现

- 禁止把 `OA-FRAG-02` 设为 OA-B2-01 / OA-DNR-01 前置条件
- 禁止把“访问级别告警”写成可枚举的权限等级提示
- 禁止把这两个页面做成必须先点击隐藏热区才能打开

### 5.4 受限投影文案口径

OA 层受限投影只能使用：

- 当前仅形成受限投影
- 建议补充对象语境
- 当前记录仅返回局部字段/局部监控片段

禁止使用：

- 访问级别不足
- 请提升权限
- 管理员可见

---

## 6. TM 关键页统一门控

### 6.1 TM-COND-01

- `gate_type`: `GATE_STRUCTURE`
- 作用：显示结构完整度，不承担方案提交
- A / B 版本：必须能稳定显示 `STRUCTURE_INCOMPLETE`
- C 版本：七碎片齐备时可显示 `STRUCTURE_COMPLETE`

### 6.2 TM-INPUT-01

- `gate_type`: `GATE_EXECUTION_SUBMIT`
- `input_mode`: `EXECUTION_SUBMIT`
- 允许提交：`烈火`、`替换` / `上行`、`TaiYiJiuKu`
- 不允许复用普通搜索排序、结果簇、模糊召回

### 6.3 方案 C 失败反馈

当玩家在 `TM-INPUT-01` 输入 `TaiYiJiuKu` 但七碎片未闭合时：

返回：

- `submissionStatus = REJECTED_STRUCTURE_INCOMPLETE`
- `feedbackCode = STRUCTURE_INCOMPLETE`
- `feedbackMessage = 结构未闭合 / 节点响应不足`

禁止返回：

- 通用访问级别报错
- 泛化解锁提示
- 显式等级要求文案

---

## 7. 状态模型（跨文档统一）

### 7.1 Gate Evaluation Result

| 字段 | 值 |
|---|---|
| `access_state` | `OPEN` / `RESTRICTED` / `BLOCKED_STRUCTURE` / `EXECUTION_ONLY` |
| `projection_level` | `PUBLIC` / `EVIDENCE` / `RESTRICTED` / `EXECUTION` |
| `feedback_code` | `NONE` / `QUERY_INSUFFICIENT` / `RESTRICTED_PROJECTION` / `STRUCTURE_INCOMPLETE` |

### 7.2 结构闭合判定

| 字段 | 值 |
|---|---|
| `fragment_count` | 0-7 |
| `structure_integrity` | `NONE` / `PARTIAL` / `NEAR_COMPLETE` / `COMPLETE` |
| `c_route_eligible` | `true/false` |

建议映射：

- 0-2 → `PARTIAL`
- 3-5 → `PARTIAL`
- 6 → `NEAR_COMPLETE`
- 7 → `COMPLETE`

---

## 8. 文档执行顺序

任何实现、排期、数据契约、验收，按以下顺序解释：

1. `zhen_suo_unified_gate_projection_spec_v2.md`
2. `zhen_suo_retrieval_trigger_boundary_bible_v_1.md`
3. `page_id_visible_label_ssot.md`
4. `zhen_suo_oa_bible_v_1.md`
5. `zhen_suo_terminal_ending_bible_v_1.md`
6. `zhen_suo_content_production_master_sheet_v_1.md`
7. `database_schema_v1.md` / `api_endpoint_definitions_v1.md`

---

## 9. 对旧稿的处置

以下文件保留，但降级为 `legacy / frozen reference`：

- `gate_logic_spec_v1.md`
- `zhen_suo_gate_logic_specification_v1.md`
- `phase_4_oa_supplement_b2_dnr.md`
- `zhensuo-Unified-Correction-&-Integration-Patch-v1.md`

它们不得再新增独立规则；只允许提供历史背景与原始措辞来源。

---

## 10. 验收清单

- OA-B2-01 / OA-DNR-01 共用同一套受限投影门定义
- `TM-INPUT-01` 与普通搜索物理隔离
- A / B 版本只验证 `STRUCTURE_INCOMPLETE` 反馈，不验证 C 成功可达
- DB / API / production sheet 中不再出现 `TM_HARD_GATE` 这类误导性命名
- 所有终局失败反馈统一去游戏化，不再出现通用锁定口径
