# Database Schema v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **说明**: 本文档定义《镇锁》ARG 项目后端数据库的核心表结构、字段定义及索引策略。

---

## 一、核心数据表 (Core Tables)

### 1.1 Users (玩家账户表)

| 字段名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `user_id` | UUID | Yes | 玩家唯一标识符 |
| `session_token` | VARCHAR(255) | Yes | 会话令牌，用于持久化登录状态 |
| `created_at` | TIMESTAMP | Yes | 账户创建时间 |
| `last_active` | TIMESTAMP | Yes | 最后活跃时间 |
| `device_fingerprint` | VARCHAR(512) | No | 设备指纹，用于跨设备状态同步校验 |

### 1.2 Fragment_Progress (碎片收集进度表)

| 字段名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `id` | SERIAL | Yes | 主键 |
| `user_id` | UUID | Yes | 外键，关联 Users 表 |
| `fragment_id` | VARCHAR(20) | Yes | 碎片ID (FRAG-01 ~ FRAG-07) |
| `collected_at` | TIMESTAMP | Yes | 收集时间戳 |
| `trigger_keyword` | VARCHAR(50) | No | 触发该碎片的搜索关键词 |

**业务逻辑**:
- `fragment_id` 必须为以下值之一：`FRAG-01`, `FRAG-02`, `FRAG-03`, `FRAG-04`, `FRAG-05`, `FRAG-06`, `FRAG-07`。
- 每个用户对同一个 `fragment_id` 只能有一条记录（唯一约束）。

### 1.3 Gate_State (门控与投影状态表)

| 字段名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `user_id` | UUID | Yes | 外键，关联 Users 表 |
| `page_id` | VARCHAR(30) | Yes | 页面ID，如 `OA-B2-01`、`OA-DNR-01`、`TM-COND-01` |
| `gate_type` | VARCHAR(40) | Yes | `GATE_NONE` / `GATE_PRECISION` / `GATE_RESTRICTED_PROJECTION` / `GATE_STRUCTURE` / `GATE_EXECUTION_SUBMIT` |
| `access_state` | VARCHAR(32) | Yes | `OPEN` / `RESTRICTED` / `BLOCKED_STRUCTURE` / `EXECUTION_ONLY` |
| `projection_level` | VARCHAR(20) | Yes | `PUBLIC` / `EVIDENCE` / `RESTRICTED` / `EXECUTION` |
| `last_evaluated_at` | TIMESTAMP | Yes | 最近一次门控判定时间 |
| `condition_snapshot` | JSONB | No | 条件快照（碎片数、SA链状态、批注完成度等） |

**统一门控定义**:
- `OA-B2-01` / `OA-DNR-01`：`GATE_RESTRICTED_PROJECTION`。默认 `RESTRICTED`，满足任一条件后升为 `OPEN + EVIDENCE` 投影。
- `TM-COND-01`：`GATE_STRUCTURE`。依据 `structure_integrity` 返回结构不完整/接近闭合/完整。
- `TM-INPUT-01`：`GATE_EXECUTION_SUBMIT`。页面可达后进入 `EXECUTION_ONLY` 提交态；不再复用普通搜索解锁模型。

### 1.4 Search_Logs (搜索日志表)

| 字段名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `log_id` | BIGSERIAL | Yes | 主键 |
| `user_id` | UUID | Yes | 外键，关联 Users 表 |
| `keyword` | VARCHAR(100) | Yes | 搜索关键词 |
| `result_page_id` | VARCHAR(30) | No | 命中的页面ID |
| `searched_at` | TIMESTAMP | Yes | 搜索时间 |
| `feedback_code` | VARCHAR(32) | Yes | 统一错误/反馈码：`NONE` / `QUERY_INSUFFICIENT` / `RESTRICTED_PROJECTION` / `STRUCTURE_INCOMPLETE` / `ERR-NO-HIT` / `ERR-BLOCKED-CONTEXT` / `ERR-BLOCKED-ENDING` / `ERR-LEGACY-ROUTE` / `ERR-DATA-CORRUPT` / `ERR-SYS-TIMEOUT` / `ERR-SYS-UNKNOWN` |
| `projection_level` | VARCHAR(20) | No | 本次返回的投影层级 |
| `is_rtb_triggered` | BOOLEAN | Yes | 是否触发了检索边界(RTB)逻辑 |

**错误码对齐约束**:
- 搜索日志中的 `feedback_code` 需兼容 gate spec 旧四码与 `error_handling_protocol_v1.md` 新增 `ERR-*` 协议码，作为统一审计字段。
- 若返回的是玩家可感知异常，优先记录 `ERR-*` 协议码；`QUERY_INSUFFICIENT` / `RESTRICTED_PROJECTION` / `STRUCTURE_INCOMPLETE` 保留给 gate/runtime 语义层。
- 推荐同时在 `condition_snapshot` 或派生 telemetry 中记录 `ui_code` 与 `runtime_code`，避免前端反馈码与门控内部码混淆。

### 1.5 Structure_State (结构闭合状态表)

| 字段名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `user_id` | UUID | Yes | 外键，关联 Users 表 |
| `fragment_count` | INTEGER | Yes | 当前碎片数（0-7） |
| `structure_integrity` | VARCHAR(24) | Yes | `NONE` / `PARTIAL` / `NEAR_COMPLETE` / `COMPLETE` |
| `c_route_eligible` | BOOLEAN | Yes | 方案 C 是否可提交 |
| `updated_at` | TIMESTAMP | Yes | 更新时间 |

### 1.6 Defect_Registry (缺陷闭环表)

| 字段名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| `defect_id` | VARCHAR(40) | Yes | 缺陷编号 |
| `title` | VARCHAR(255) | Yes | 缺陷主题 |
| `status` | VARCHAR(32) | Yes | `OPEN` / `FIX_IN_PROGRESS` / `FIX_APPLIED` / `VERIFICATION_PENDING` / `VERIFIED` / `CLOSED` / `REOPENED` / `WONT_FIX` |
| `affected_files` | JSONB | Yes | 受影响文件路径数组 |
| `verification_evidence` | JSONB | No | lint / diff / review / report 证据 |
| `updated_at` | TIMESTAMP | Yes | 最近更新时间 |

---

## 二、索引与性能优化 (Indexes)

```sql
-- 加速碎片进度查询
CREATE INDEX idx_fragment_progress_user ON Fragment_Progress(user_id);
CREATE UNIQUE INDEX idx_unique_user_fragment ON Fragment_Progress(user_id, fragment_id);

-- 加速门控状态读取
CREATE UNIQUE INDEX idx_gate_state_user_page ON Gate_State(user_id, page_id);

-- 加速搜索历史回溯
CREATE INDEX idx_search_logs_user_time ON Search_Logs(user_id, searched_at DESC);
CREATE INDEX idx_search_logs_feedback_code ON Search_Logs(feedback_code);

-- 加速结构闭合判定
CREATE UNIQUE INDEX idx_structure_state_user ON Structure_State(user_id);

-- 加速缺陷闭环追踪
CREATE INDEX idx_defect_registry_status ON Defect_Registry(status);
```

---

## 三、数据持久化策略 (Persistence Strategy)

1. **本地优先 (Local-First)**: 
   - 玩家的碎片收集状态、结构闭合状态和门控投影状态首先在 `localStorage` 中更新，以保证 UI 响应速度。
   - 随后通过异步 API（碎片同步 + gate 状态读取）同步到后端数据库。

2. **冲突解决 (Conflict Resolution)**:
   - 以后端服务器时间为权威时间源。
   - 若检测到本地状态与云端不一致（如玩家清除了缓存），以云端 `Fragment_Progress`、`Structure_State`、`Gate_State` 的组合结果为准进行恢复。

3. **状态语义纪律**:
   - 不再使用 `OA_SOFT_GATE` / `TM_HARD_GATE` 这类粗粒度布尔锁命名作为唯一状态源。
   - 所有终局 C 路失败必须由 `structure_integrity` 与 `feedback_code=STRUCTURE_INCOMPLETE` 共同表达。
   - 玩家可见错误反馈必须与 `error_handling_protocol_v1.md` 对齐：无命中、上下文不足、历史入口、数据损坏、超时、未知异常均应落入 `ERR-*` 协议码。
   - `STRUCTURE_INCOMPLETE` 仍保留为终局运行时语义；若要面向玩家反馈，可映射为 `ERR-BLOCKED-ENDING` 并在 telemetry 中同时保留 runtime code。
   - 缺陷治理侧必须区分 `FIX_APPLIED` 与 `CLOSED`，不得混用。

4. **隐私与合规**:
   - `Search_Logs` 表中的 `keyword` 字段在存储 30 天后将进行匿名化处理（Hash 脱敏）。
   - `Users` 表不包含任何现实世界身份信息（PII）。
