# Error Handling Protocol v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **状态**: active  
> **说明**: 本文档把搜索、门控、投影与页面反馈中的错误分流规则从通用治理口径中抽出，补齐《镇锁》L3“Error Handling Protocol”实体；流程治理仍可参考 `72e23f7a-1d24-4960-9db1-ffb2b8655c98_fe6d6ee7-152f-474e-a5a4-def5ea87ea45_error_handling_mechanism.md`。

---

## 一、协议目标

- 定义玩家侧可感知异常的统一反馈口径
- 区分“无结果”“条件不足”“数据损坏”“冻结文档命中”“系统异常”
- 确保错误反馈不提前泄露终局信息，但保留 ARG 氛围与线索价值

---

## 二、错误分类

| 协议码 | 类型 | 触发场景 | 用户可见反馈 | 是否记录 telemetry |
|---|---|---|---|---|
| `ERR-NO-HIT` | 无命中 | 搜索词无映射 | empty state + 相近词建议 | 是 |
| `ERR-BLOCKED-CONTEXT` | 上下文不足 | 词存在，但缺前置阅读/碎片 | restricted feedback + 提示继续探索 | 是 |
| `ERR-BLOCKED-ENDING` | 终局条件不足 | 直搜 `TaiYiJiuKu` 等终局词 | 显示失败态，不透出终局正文 | 是 |
| `ERR-LEGACY-ROUTE` | 命中冻结/废弃入口 | 旧 gate / deprecated page / legacy spec | 冻结提示 + 导向现役入口 | 是 |
| `ERR-DATA-CORRUPT` | 内容损坏 | 应显示正文但数据缺段/字段异常 | 残缺页 + 系统校验失败提示 | 是 |
| `ERR-SYS-TIMEOUT` | 检索超时 | 索引响应异常 | 短暂 loading 后回退重试提示 | 是 |
| `ERR-SYS-UNKNOWN` | 未知错误 | 未归类异常 | 通用系统故障提示 | 是 |

---

## 三、反馈协议

### 3.1 无命中

```json
{
  "code": "ERR-NO-HIT",
  "ui": "empty_state",
  "message": "未找到对应记录。请回到已打开页面，使用更具体的对象词。",
  "suggestions": []
}
```

### 3.2 前置不足

```json
{
  "code": "ERR-BLOCKED-CONTEXT",
  "ui": "restricted_feedback",
  "message": "当前检索结果不足以在现有上下文中形成稳定命中。",
  "hint": "建议回到已打开页面，补充对象语境。"
}
```

### 3.3 历史入口/冻结入口

```json
{
  "code": "ERR-LEGACY-ROUTE",
  "ui": "warning_banner",
  "message": "你命中的入口属于冻结历史规范，当前结果已重定向到现役真源。",
  "redirect": "zhen_suo_unified_gate_projection_spec_v2.md"
}
```

---

## 四、与 UI 规格的映射

| 错误类型 | UI 容器 / 规范 | 备注 |
|---|---|---|
| 无命中 | `empty_state_design_v1.md` | 负责零结果态视觉与建议词 |
| 超时 / 重试中 | `loading_state_spec_v1.md` | 负责 loading / retry / timeout 展示 |
| 结构状态反馈 | `progress_visualization_v1.md` | 负责受限态到展开态的去游戏化结构反馈 |
| 详细分流与记录 | `72e23f7a-1d24-4960-9db1-ffb2b8655c98_fe6d6ee7-152f-474e-a5a4-def5ea87ea45_error_handling_mechanism.md` | 保留治理流程与工单口径 |

---

## 五、实现约束

- 终局类错误反馈必须“阻断正文但保留存在感”，不能直接说出隐藏答案
- 历史文档命中时，必须显示冻结/废弃性质，禁止静默当作现役结果返回
- 所有错误态都必须带 `code`，便于 QA 对表验证
- 默认错误建议不得暴露 `JiuKu`、`TaiYiJiuKu`、`节点示意`、`凤凰`、`OA-NOTE-01` 等玩家尚未自行发现的深层词或 Page ID
- 搜索与门控层的错误分流优先级：
  1. `ERR-SYS-TIMEOUT` / `ERR-SYS-UNKNOWN`
  2. `ERR-LEGACY-ROUTE`
  3. `ERR-BLOCKED-ENDING`
  4. `ERR-BLOCKED-CONTEXT`
  5. `ERR-NO-HIT`

---

## 六、回归检查

- [ ] 空搜索词与未知词能进入空结果态
- [ ] 终局词直搜在条件不足时不会泄露正文
- [ ] legacy / deprecated 入口会显式导向现役入口
- [ ] timeout / unknown error 有稳定回退与重试文案
- [ ] 所有错误态都能映射到 UI 规格文档
