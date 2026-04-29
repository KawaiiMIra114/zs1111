# Data Flow Diagrams v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **说明**: 本文档描述《镇锁》ARG 项目中关键数据的流转路径，包括碎片收集、门控触发和搜索反馈。

---

## 一、碎片收集数据流 (Fragment Collection Flow)

```mermaid
sequenceDiagram
    participant P as Player (Client)
    participant UI as Frontend UI
    participant API as Backend API
    participant DB as Database

    P->>UI: 访问页面 / 搜索关键词
    UI->>UI: 检测到碎片触发条件
    UI->>P: 展示碎片内容 (e.g., SA-FRAG-01)
    UI->>API: POST /api/state/fragment { fragmentId: "FRAG-01" }
    API->>DB: INSERT INTO Fragment_Progress
    DB-->>API: Success
    API-->>UI: { isChainComplete: false }
    UI->>UI: 更新本地 localStorage
    UI->>P: 提示“结构残片已收录”
```

**关键点**:
- 前端在展示碎片内容的同时，必须异步调用后端接口进行持久化。
- 若网络请求失败，前端应重试 3 次，并在 UI 上显示“同步延迟”图标。

---

## 二、OA 层受限投影门控流 (OA Restricted Projection Gate)

```mermaid
flowchart TD
    A[玩家尝试访问 OA-B2-01 / OA-DNR-01] --> B{检查 Gate_State}
    B -- OPEN + EVIDENCE --> C[显示完整证据投影]
    B -- RESTRICTED --> D{校验 Gate v2 条件}
    D -- fragment_count >= 3 --> E[升为 OPEN + EVIDENCE]
    D -- SA 层已完成 --> E
    D -- 阅读 MNT 且搜索过 Exec --> E
    D -- 均不满足 --> F[返回 RESTRICTED_PROJECTION 反馈]
    E --> C
```

**条件定义**:
- **碎片数 >= 3**: 查询 `Fragment_Progress` 表计数。
- **SA 层已完成**: 标记位，当玩家访问过 `SA-LINK-01` 后设为真。
- **阅读 MNT 且搜索过 Exec**: 复合条件，需同时满足 `OA-MNT-01` 访问记录和特定关键词搜索日志。

---

## 三、TM 层终局校验流 (TM Endgame Validation)

```mermaid
flowchart TD
    A[玩家访问 TM-COND-01] --> B[读取 Structure_State]
    B --> C{structure_integrity == COMPLETE?}
    C -- Yes --> D[显示: 结构闭合<br/>七个节点均可响应]
    C -- No --> E[显示: 结构未闭合<br/>节点响应不足]
    D --> F[进入 TM-EXEC-01 阅读三方案边界]
    E --> F
    F --> G[进入 TM-INPUT-01]
    G --> H{提交对象}
    H -- 烈火 --> I[TM-A-01]
    H -- 替换/上行 --> J[TM-B-01]
    H -- TaiYiJiuKu + COMPLETE --> K[TM-C-01]
    H -- TaiYiJiuKu + 非 COMPLETE --> L[STRUCTURE_INCOMPLETE]
```

**注意**:
- 即使收集了 7 个碎片，文案也不得显示“7/7”或“进度条”，只能显示结构闭合状态。
- `TM-INPUT-01` 是唯一执行提交面；`TM-EXEC-01` 只负责阅读三方案边界。
- 结构未闭合只拒绝 `TaiYiJiuKu`，不得禁用 `烈火` 或 `替换/上行`。

---

## 四、搜索反馈与 RTB 拦截流 (Search & RTB Interception)

```mermaid
graph TB
    Input[玩家输入关键词] --> Match{匹配 Trigger Map?}
    Match -- Yes --> CheckGate{门控是否开放?}
    Match -- No --> Default[显示默认无结果页]
    
    CheckGate -- Open --> ShowPage[展示目标页面]
    CheckGate -- Restricted --> RTB[触发检索边界反馈]
    
    RTB --> Feedback[返回受限投影文案<br/>如: '关键词过宽']
    
    ShowPage --> Log[记录 Search_Logs]
    Default --> Log
    Feedback --> Log
```

**禁词过滤**:
- 在任何反馈文案中，严禁出现“投影不足”、“解锁失败”等传统系统术语。
- 必须统一使用“受限投影”、“结构未闭合”、“语境缺失”等符合 ARG 设定的表述。
