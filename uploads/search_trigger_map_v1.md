# Search Trigger Map v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **状态**: active  
> **说明**: 本文档将《镇锁》核心搜索词、触发页面、投影层级、前置上下文与兜底行为整理为单一映射表，作为 `zhen_suo_unified_gate_projection_spec_v2.md`、`fragment_collection_chain_v1.md`、`phx_dual_channel_mechanism_v1.md` 与 OA/SA/TM 文案的搜索触发对齐入口。

---

## 一、适用范围

- 统一维护“输入什么词 → 出现什么页/结果卡片/状态反馈”
- 约束精确匹配、模糊匹配、上下文加权、空结果兜底
- 作为搜索实现、QA 回归、文案交叉验证的共同依据

关联文档：
- `zhen_suo_unified_gate_projection_spec_v2.md`
- `fragment_collection_chain_v1.md`
- `phx_dual_channel_mechanism_v1.md`
- `72e23f7a-1d24-4960-9db1-ffb2b8655c98_fe6d6ee7-152f-474e-a5a4-def5ea87ea45_error_handling_mechanism.md`
- `error_handling_protocol_v1.md`

---

## 二、核心映射表

| 触发词 | 匹配类型 | 目标页面/结果 | 投影层级 | 前置条件 | 未满足时行为 |
|---|---|---|---|---|---|
| `OA` | fuzzy | `OA-HUB-01` | public | 无 | 返回 OA 模块目录 |
| `节点示意` / `七节点结构` / `图像档案` | exact+alias | `OA-IMG-01` | evidence | 建议先到达 `OA-HUB-01`；允许直达 | 缺上下文时仍展示页面，但保留“结构意义未验证”感 |
| `JiuKu` | exact | `OA-NOTE-01` | evidence | 无 | 若用户未读 `OA-IMG-01`，结果卡增加“来自图像档案残注”提示 |
| `TaiYi` | exact | `OA-NOTE-01` → `TM-EXEC-01` 远端前影 | restricted | 阅读 `OA-NOTE-01` 后权重提升 | 未满足时只返回 NOTE，不直出终局 |
| `执行接口` | exact | `OA-LINK-EXEC-01` | restricted | 已读 `OA-MNT-01` 或 `OA-NOTE-01` 之一时权重提升 | 否则结果降权但仍可见 |
| `dnr_null_ptr` | exact | `OA-FRAG-01` | restricted | 无 | 命中后记录碎片收集状态 |
| `b2_ghost_node` | exact | `OA-FRAG-02` | restricted | 已读 `OA-FRAG-01` 时优先 | 否则允许命中，但结果附“来源未建立”提示 |
| `hash_zq_init` | exact | `SA-FRAG-01` | restricted | 无 | 命中后记录 `FRAG-01` |
| `fswltz_brk` | exact | `SA-FRAG-02` | restricted | 已获 `FRAG-01` 或读过 `SA-README-01` | 前置不足时返回残缺结果卡 |
| `zq_final_commit` | exact | `SA-FRAG-07` | execution 前置 | 已建立 SA 证据链时权重最高 | 前置不足时仅显示索引线索，不直接透出终局说明 |
| `err_code_7x` | exact | `FR-FRAG-01` | restricted | 无 | 命中后记录 `FRAG-02` |
| `lx_soul_dump` | exact | `CL-FRAG-01` | restricted | 需从源码/解码线索发现 | 直接搜索允许命中，但判为“高异常来源” |
| `凤凰` / `phoenix` / `凤皇` | fuzzy+alias | `CL-ARCH-RSP-PHX-01` | public→evidence | 无 | 首次命中触发 PHX 视觉闪现 |
| `家属` / `家人` | fuzzy | `FR-THD-FAM-01` | public | 无 | 返回家属求助帖 |
| `TaiYiJiuKu` | exact | `TM-INPUT-01` 执行对象判定 | execution | 仅在 `TM-INPUT-01` 的 `EXECUTION_SUBMIT` 模式中提交 | 结构未闭合时返回 `STRUCTURE_INCOMPLETE` |

---

## 三、排序与加权规则

### 3.1 基础排序

1. 投影层级：`execution > restricted > evidence > public`
2. 上下文满足度：已访问前置页面、已收集碎片、已读批注者优先
3. 词命中强度：精确匹配 > 别名命中 > 模糊匹配
4. 稳定性：同分时按 Page ID 排序

### 3.2 上下文加权信号

| 信号 | 权重效果 | 示例 |
|---|---|---|
| 已访问上游页面 | +0.15 ~ +0.30 | 已读 `OA-MNT-01` 时，`执行接口` 更应返回 `OA-LINK-EXEC-01` |
| 已收集碎片 | +0.20 | `TaiYiJiuKu` 仅在碎片闭合时进入终局候选 |
| 术语跨页已出现 | +0.10 | `JiuKu` 在 `OA-IMG-01`、`OA-NOTE-01` 间形成增强 |
| 高危直搜 | -0.10 ~ -0.25 | 无上下文直搜终局词时降权或转失败态 |

---

## 四、空结果与异常输入兜底

| 场景 | 系统行为 | 归属协议 |
|---|---|---|
| 无任何命中 | 返回 empty state + 建议相近词 | `empty_state_design_v1.md` |
| 仅命中冻结/历史词 | 返回 legacy warning，不回流为现役真源 | `error_handling_protocol_v1.md` |
| 命中高权限词但条件不足 | 返回 restricted feedback，不泄露正文 | `error_handling_protocol_v1.md` |
| 多结果分数接近 | 默认返回单一 canonical record；仅 RTB 批准的 result cluster 可返回列表并标明 primary/related | `retrieval_trigger_boundary_bible_v_1.md` |
| 输入含错别字 | 允许别名/模糊修正，但记录 telemetry | `72e23f7a-1d24-4960-9db1-ffb2b8655c98_fe6d6ee7-152f-474e-a5a4-def5ea87ea45_error_handling_mechanism.md` |

---

## 五、实现约束

```typescript
interface TriggerMapEntry {
  term: string;
  aliases?: string[];
  matchType: 'exact' | 'fuzzy' | 'exact+alias' | 'fuzzy+alias';
  targetPageId: string;
  projectionLevel: 'public' | 'evidence' | 'restricted' | 'execution';
  requires?: {
    visitedPages?: string[];
    minFragments?: number;
    notes?: string;
  };
  onBlocked: 'downgrade_result' | 'show_restricted_feedback' | 'show_empty_with_hint';
}
```

强制约束：
- 触发映射变更后，必须同步检查 OA/SA/TM 文案中的“触发方式”字段
- 任何终局词不得绕过条件直接展示终局正文
- legacy / deprecated 词只可返回冻结提示，不可被重新标记为 active canonical

---

## 六、回归检查清单

- [ ] `OA-IMG-01` 可由 `节点示意` / `七节点结构` / `图像档案` 命中
- [ ] `JiuKu` 先到 `OA-NOTE-01`，不越级到 TM
- [ ] `TaiYiJiuKu` 在 `TM-INPUT-01` 内条件不足时返回 `STRUCTURE_INCOMPLETE`
- [ ] 七碎片主触发词均能命中各自页面
- [ ] `凤凰` 命中 PHX 页面并触发双通道前置机制
- [ ] 空结果、限制结果、历史词结果均有对应反馈
