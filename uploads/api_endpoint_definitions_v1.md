# API Endpoint Definitions v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **说明**: 本文档定义《镇锁》ARG 项目前后端交互的核心 API 接口、请求/响应格式及错误码。

---

## 一、状态同步接口 (State Sync)

### 1.1 获取玩家全局状态
**Endpoint**: `GET /api/state/{user_id}`

**Response (200 OK)**:
```json
{
  "userId": "uuid-string",
  "fragments": ["FRAG-01", "FRAG-03"],
  "structure": {
    "fragmentCount": 2,
    "structureIntegrity": "PARTIAL",
    "cRouteEligible": false
  },
  "pageStates": {
    "OA-B2-01": {
      "gateType": "GATE_RESTRICTED_PROJECTION",
      "accessState": "RESTRICTED",
      "projectionLevel": "RESTRICTED"
    },
    "TM-INPUT-01": {
      "gateType": "GATE_EXECUTION_SUBMIT",
      "accessState": "EXECUTION_ONLY",
      "projectionLevel": "EXECUTION"
    }
  },
  "lastSyncedAt": "2026-04-10T12:00:00Z"
}
```

### 1.2 同步碎片收集状态
**Endpoint**: `POST /api/state/fragment`

**Request Body**:
```json
{
  "userId": "uuid-string",
  "fragmentId": "FRAG-02",
  "triggerKeyword": "err_code_7x",
  "clientTimestamp": 1712750400000
}
```

**Response (200 OK)**:
```json
{
  "status": "success",
  "message": "Fragment already collected or newly acquired.",
  "newTotalFragments": 2,
  "isChainComplete": false
}
```

**Error Responses**:
- `400 Bad Request`: `fragmentId` 不在合法范围内 (FRAG-01 ~ FRAG-07)。

---

## 二、搜索与检索边界接口 (Search & RTB)

### 2.1 执行站内搜索
**Endpoint**: `POST /api/search`

**Request Body**:
```json
{
  "userId": "uuid-string",
  "keyword": "hash_zq_init"
}
```

**Response (200 OK)**:
```json
{
  "matchedPageId": "SA-FRAG-01",
  "visibleLabel": "碎片记录 I：初始之种",
  "projectionLevel": "EVIDENCE",
  "feedbackCode": "NONE",
  "feedbackMessage": null
}
```

**RTB 反馈逻辑**:
若关键词触发了检索边界，返回以下两类之一：

1. 查询不足 / 受限投影
```json
{
  "matchedPageId": null,
  "projectionLevel": "RESTRICTED",
  "feedbackCode": "ERR-BLOCKED-CONTEXT",
  "runtimeCode": "RESTRICTED_PROJECTION",
  "feedbackMessage": "当前仅形成受限投影，建议补充对象语境。"
}
```

2. 终局结构未闭合（仅 TM 提交相关流程）
```json
{
  "matchedPageId": null,
  "projectionLevel": "EXECUTION",
  "feedbackCode": "ERR-BLOCKED-ENDING",
  "runtimeCode": "STRUCTURE_INCOMPLETE",
  "feedbackMessage": "结构未闭合 / 节点响应不足。"
}
```

3. 无命中 / 历史入口 / 系统异常
```json
{
  "matchedPageId": null,
  "projectionLevel": "PUBLIC",
  "feedbackCode": "ERR-NO-HIT",
  "feedbackMessage": "未找到对应记录。请回到已打开页面，使用更具体的对象词。",
  "suggestions": []
}
```

```json
{
  "matchedPageId": null,
  "projectionLevel": "PUBLIC",
  "feedbackCode": "ERR-LEGACY-ROUTE",
  "feedbackMessage": "你命中的入口属于冻结历史规范，当前结果已重定向到现役真源。",
  "redirect": "zhen_suo_unified_gate_projection_spec_v2.md"
}
```

```json
{
  "matchedPageId": null,
  "projectionLevel": "PUBLIC",
  "feedbackCode": "ERR-SYS-TIMEOUT",
  "feedbackMessage": "检索响应超时，请稍后重试。"
}
```

---

## 三、执行提交接口 (Execution Submit)

### 3.1 提交终局执行对象
**Endpoint**: `POST /api/execution/submit`

**Request Body**:
```json
{
  "userId": "uuid-string",
  "pageId": "TM-INPUT-01",
  "executionObject": "TaiYiJiuKu"
}
```

**Response (200 OK, 方案 A/B)**:
```json
{
  "submissionStatus": "ACCEPTED",
  "matchedPageId": "TM-A-01",
  "projectionLevel": "EXECUTION",
  "feedbackCode": "NONE",
  "runtimeCode": null
}
```

**Response (200 OK, 方案 C 结构未闭合)**:
```json
{
  "submissionStatus": "REJECTED_STRUCTURE_INCOMPLETE",
  "matchedPageId": null,
  "projectionLevel": "EXECUTION",
  "feedbackCode": "ERR-BLOCKED-ENDING",
  "runtimeCode": "STRUCTURE_INCOMPLETE",
  "feedbackMessage": "结构未闭合 / 节点响应不足。"
}
```

**执行判定**:
- `烈火` → `TM-A-01`
- `替换` / `上行` → `TM-B-01`
- `TaiYiJiuKu` 且 `structureIntegrity=COMPLETE` → `TM-C-01`
- `TaiYiJiuKu` 且结构未闭合 → `ERR-BLOCKED-ENDING` + `runtimeCode=STRUCTURE_INCOMPLETE`
- 其他输入 → `ERR-NO-HIT`，不得进入普通搜索召回

**隔离约束**:
- 仅 `TM-INPUT-01` 可调用本接口。
- 本接口不得复用 `/api/search` 的排序、结果簇、模糊召回。
- 结构不完整只拒绝 `TaiYiJiuKu`，不得禁用 `烈火` 或 `替换/上行`。

---

## 四、门控校验接口 (Gate Validation)

### 4.1 检查页面门控状态
**Endpoint**: `GET /api/gate/page/{user_id}/{page_id}`

**Response (200 OK)**:
```json
{
  "pageId": "OA-DNR-01",
  "gateType": "GATE_RESTRICTED_PROJECTION",
  "accessState": "RESTRICTED",
  "projectionLevel": "RESTRICTED",
  "reason": "context_not_sufficient",
  "feedbackCode": "ERR-BLOCKED-CONTEXT",
  "runtimeCode": "RESTRICTED_PROJECTION",
  "currentFragmentCount": 2
}
```

### 4.2 检查终局结构闭合状态
**Endpoint**: `GET /api/gate/structure/{user_id}`

**Response (200 OK)**:
```json
{
  "structureIntegrity": "NEAR_COMPLETE",
  "cRouteEligible": false,
  "feedbackCode": "STRUCTURE_INCOMPLETE",
  "hintTier": "near_complete"
}
```

**泄露约束**:
- 面向客户端的响应不得返回 `fragmentCount`、`missingFragments` 或任何可推导“缺哪一片”的字段。
- 具体缺片明细仅允许写入服务端 telemetry / QA 日志。

---

## 五、通用错误码 (Global Error Codes)

| 错误码 | HTTP 状态 | 描述 |
|--------|-----------|------|
| `USER_NOT_FOUND` | 404 | 用户 ID 不存在 |
| `INVALID_FRAGMENT_ID` | 400 | 无效的碎片标识符 |
| `INVALID_PAGE_ID` | 400 | 请求了不存在的 Page ID |
| `QUERY_INSUFFICIENT` | 200 | 搜索词过宽或对象语境不足，属于运行时检索反馈 |
| `RESTRICTED_PROJECTION` | 200 | 当前仅形成受限投影，不返回完整记录；建议作为 `runtimeCode` 使用 |
| `STRUCTURE_INCOMPLETE` | 200 | 终局结构未闭合 / 节点响应不足；建议作为 `runtimeCode` 使用 |
| `ERR-NO-HIT` | 200 | 无命中，进入空结果态 |
| `ERR-BLOCKED-CONTEXT` | 200 | 存在相关记录，但前置上下文不足 |
| `ERR-BLOCKED-ENDING` | 200 | 终局条件不足，阻断正文但保留存在感 |
| `ERR-LEGACY-ROUTE` | 200 | 命中冻结/废弃入口，需重定向现役真源 |
| `ERR-DATA-CORRUPT` | 200 | 命中记录但内容损坏，返回残缺页与校验失败提示 |
| `ERR-SYS-TIMEOUT` | 503 | 检索超时，前端应回退到 loading/retry 态 |
| `ERR-SYS-UNKNOWN` | 500 | 未归类系统异常 |
| `RATE_LIMIT_EXCEEDED` | 429 | 搜索频率过高，请稍后再试 |
| `INTERNAL_SERVER_ERROR` | 500 | 服务器内部异常 |

---

## 六、幂等性要求 (Idempotency)

- `POST /api/state/fragment` 接口必须具备幂等性。如果玩家重复提交同一个碎片的收集请求，服务器应返回 `200 OK` 并告知“已收集”，而不是报错或重复插入数据。
- **⚠️ 修复 P1-006**：已移除 `409 Conflict` 错误码定义，确保前后端重试逻辑一致。
- `POST /api/search` 接口不要求幂等性，但必须保证在相同用户状态下，对同一关键词的搜索结果一致。
- `POST /api/search` 与终局 `EXECUTION_SUBMIT` 语义必须隔离；`TM-INPUT-01` 的执行提交不得通过普通搜索接口伪装实现。
- `POST /api/execution/submit` 在同一用户状态与同一 `executionObject` 下必须返回一致判定；A/B 不受 C 路结构完整性影响。
- 玩家可见错误反馈统一使用 `error_handling_protocol_v1.md` 的 `ERR-*` 协议码；若需要保留 gate/runtime 内部语义，使用附加字段 `runtimeCode`。

---

## 七、持久化与同步契约 (Persistence Contract)

- **本地存储键名**: 统一使用 `zhensuo_fragment_state` 作为碎片键；结构与页面门控状态统一挂在 `zhensuo_runtime_state`。
- **同步接口**: 统一使用 `POST /api/state/fragment` 进行碎片状态的云端同步；页面门控状态通过 `GET /api/gate/page/...` 与 `GET /api/gate/structure/...` 读取。
- **⚠️ 修复 P1-007**：废弃 `zhensuo_fragments` 及 `PUT /api/v1/player/fragments` 等过时定义，防止缓存恢复与登录同步时的状态分裂。
- **终局失败反馈纪律**: C 路失败统一返回 `STRUCTURE_INCOMPLETE`，不得返回“投影不足/未形成稳定投影”。
- **错误协议对齐**: 对前端暴露 `feedbackCode` 时，优先使用 `ERR-*` 协议码；`STRUCTURE_INCOMPLETE`、`RESTRICTED_PROJECTION` 等运行时语义通过 `runtimeCode` 保留。
