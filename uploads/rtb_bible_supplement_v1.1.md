# 《镇锁》RTB Bible 补充规范 v1.1

> **文档版本**: v1.1  
> **创建日期**: 2026-04-09  
> **说明**: 本文档是对 Retrieval, Trigger & Boundary Bible v1 的补充,定义了核心真相页的软门机制和 PHX-ALPHA 双通道逻辑。这些内容应整合进 RTB Bible 的第4章。

---

## 补充条款 4.3-A | 核心真相页特殊规则(软门机制)

**适用范围**: OA-B2-01、OA-DNR-01

这两页属于第四幕核心真相,采用**软门机制**而非硬门锁定:

### 默认行为
当玩家首次尝试访问这两页时(通过触发词 `B2 节点负载` 或 `DNR 内部释义`),系统返回**受限投影**:
- 显示页面表头和基础元数据
- 关键字段标记为 `[受限]`
- 正文部分仅显示前2行,其余折叠
- 顶部提示:"需要更完整对象语境或更多上下文才能查看完整内容"

### 完整内容解锁条件(满足任一即可)
1. **碎片收集路径**: 收集至少3个七碎片中的任意3个
2. **SA层完成路径**: 完成SA层所有页面的阅读(SA-README-01 → SA-ARCH-GH-01 → SA-LINK-01)
3. **批注追踪路径**: 在OA-MNT-01中阅读完赵启的所有批注并搜索"执行接口"

### 设计意图
确保玩家在接触核心真相前,已经建立了足够的上下文认知(赵启的身份、林晓的遭遇、系统的掩盖行为),从而最大化第四幕的情感冲击力。同时避免硬性进度锁破坏ARG的自由探索感。

---

## 补充条款 4.4-A | PHX-ALPHA 双通道逻辑定义

**术语**: PHX-ALPHA (Phoenix Alpha / 凤凰α协议)

PHX-ALPHA 在现役口径中只承担 **CL 层视觉双通道与系统标签双通道**，不再定义终局分支。

### 通道一: 系统标签触发

**触发词**: `PHX-ALPHA`

**行为**:
- 返回 `CL-ARCH-RSP-PHX-01`
- 投影按 RTB / Gate v2 规则判定
- 页面保持标准查询结果形态

### 通道二: 视觉彩蛋触发

**触发词**: `凤凰` / `phoenix` / `凤皇`

**行为**:
- 返回同一页面 `CL-ARCH-RSP-PHX-01`
- 首次命中时触发 Daoist Visual Bible 定义的 1 秒暴力呈现
- 0.5 秒显现,0.5 秒消退,之后恢复正常 CL 页面

### 终局边界

PHX-ALPHA 不再定义玩家最终选择。终局分支唯一现役口径为:

| 方案 | 触发对象 | 权威来源 |
|---|---|---|
| A 烈火洗城 | `烈火` | Canon Bible v2 / Terminal & Ending Bible v1 |
| B 上行替代 | `替换` / `上行` | Canon Bible v2 / Terminal & Ending Bible v1 |
| C 七星破阵 | `TaiYiJiuKu` + 七碎片结构闭合 | Canon Bible v2 / Terminal & Ending Bible v1 / Gate v2 |

历史草案中的“牺牲线 / 逃离线 / 揭露线”已废弃,不得作为审查或实现依据。

---

## 补充条款 4.5-A | 本作不使用显式权限门,使用"问题门"

《镇锁》不引入以下传统游戏机制:
- ❌ 进度条
- ❌ 章节锁
- ❌ 显式权限等级(如"Level 3 Required")
- ❌ "必须先过 A 点才能进 B 点"的硬端点锁

**本作真正的边界是:**

### 你问得够不够具体。

这不是能力门,而是**问题门**。

#### 示例对比

| 玩家输入 | 结果类型 | 说明 |
|----------|----------|------|
| `林晓` | 公开投影 | 外层结果簇,只能看到官网简介 |
| `gh_0314_lx` | 证据投影 | 更具体的ID,拉出论坛处理单 |
| `gh_0314_lx 状态变更` | 深层证据 | 组合词,拉出管理员层的详细记录 |
| `B2 节点负载` | 受限投影→完整投影 | 核心真相,需满足软门条件 |
| `执行接口` | 执行投影 | 终局层专属,仅在TM层有效 |

#### 设计哲学

玩家的学习曲线不是"提升角色等级",而是:
1. **学会观察**: 从阅读中发现关键词
2. **学会组合**: 将多个线索拼接成更具体的查询
3. **学会时机**: 理解某些查询需要在特定上下文中才有意义
4. **学会质疑**: 对表面信息保持怀疑,挖掘深层真相

这种设计让"智力成长"取代"数值成长",符合ARG的核心体验。

---

## 与现有文档的关系

本文档是对 RTB Bible v1 的补充,只补齐局部边界,不得覆盖上位正典。优先级如下:

1. **最高优先级**: Canon Bible v2、Terminal & Ending Bible v1、Unified Gate Projection Spec v2
2. **次高优先级**: RTB Bible v1 原文
3. **补充优先级**: 本补充文档中未与上位文档冲突的局部规则
4. **下位文档**: Forum Bible、Admin Bible、OA Bible、Terminal Bible 等

如本补充文档与 Canon / Terminal / Gate v2 冲突,一律以上位文档为准。

---

*本文档应由后续维护者整合进 RTB Bible v2,或在 RTB Bible v1 的基础上发布正式的 v1.1 修订版。*

---

## 补充条款 4.6-A | 七碎片触发词映射表 [DEPRECATED]

> **⚠️ 修复 P0-002**：本章节定义已与 `fragment_collection_chain_v1.md` 发生冲突，现标记为 **DEPRECATED**。
> **唯一真理源**：请严格参照 `fragment_collection_chain_v1.md` 中的 `FRAG-01 ~ FRAG-07` 映射关系。

**当前生效的唯一真理源 (SSOT)**：
| 碎片编号 | Page ID | Visible Label | 所在层级 | 主触发词 |
|---|---|---|---|---|
| FRAG-01 | SA-FRAG-01 | 碎片记录 I：初始之种 | SA层 | `hash_zq_init` |
| FRAG-02 | FR-FRAG-01 | 碎片记录 II：物理哀嚎 | FR层 | `err_code_7x` |
| FRAG-03 | SA-FRAG-02 | 碎片记录 III：镇压频段 | SA层 | `fswltz_brk` |
| FRAG-04 | OA-FRAG-01 | 碎片记录 IV：虚无指针 | OA层 | `dnr_null_ptr` |
| FRAG-05 | OA-FRAG-02 | 碎片记录 V：血肉阵列 | OA层 | `b2_ghost_node` |
| FRAG-06 | CL-FRAG-01 | 碎片记录 VI：优质耗材 | CL层 | `lx_soul_dump` |
| FRAG-07 | SA-FRAG-07 | 碎片记录 VII：钥匙 | SA层 | `zq_final_commit` |

### 实现规范

#### 1. 精确匹配 vs 模糊匹配

**精确匹配**(Exact Match):
```javascript
// 只有当用户输入完全包含触发词时才触发
if (query.toLowerCase().includes(triggerTerm.toLowerCase())) {
  return fragment;
}
```

**模糊匹配**(Fuzzy Match):
```javascript
// 允许编辑距离≤2的变体
if (levenshteinDistance(query, triggerTerm) <= 2) {
  return fragment;
}
// 或同义词匹配
if (synonyms[triggerTerm].includes(query)) {
  return fragment;
}
```

#### 2. 前置条件校验

```typescript
function checkFragmentPreconditions(fragmentId: string, playerState: PlayerState): boolean {
  const preconditions: Record<string, () => boolean> = {
    'FR-FRAG-01': () => true, // FRAG-02 is precision-triggered by err_code_7x; source context lives in FR-SUP-QUOTE-01.
    'SA-FRAG-01': () => playerState.pagesRead.includes('SA-README-01'),
    'SA-FRAG-02': () => playerState.collectedFragments.includes('FRAG-01'),
    'OA-FRAG-01': () => playerState.pagesRead.includes('OA-HUB-01'),
    'OA-FRAG-02': () => playerState.collectedFragments.length >= 3,
    'SA-FRAG-07': () => {
      const saPages = ['SA-README-01', 'SA-ARCH-GH-01', 'SA-LINK-01'];
      return saPages.every(page => playerState.pagesRead.includes(page));
    }
  };
  
  const check = preconditions[fragmentId];
  return check ? check() : true; // 无条件则返回true
}
```

#### 3. 搜索结果呈现

当玩家搜索触发词时:

**未满足前置条件**:
```
⚠ 数据片段损坏

████████████████████████████████
...检测到关键词 [lx_soul_dump]...
...但上下文关联度不足...
...建议先查阅相关档案...
████████████████████████████████

[返回]
```

**已满足前置条件**:
```
✓ 碎片数据恢复成功

【Fragment-01 / LX-044-YIN 意识转储记录】
──────────────────────────────────────
转储时间: 2024-01-14 23:47
源节点: B2-Node-07
完整性: 67%

[内容正文...]

[收集此碎片] [返回]
```

#### 4. 碎片收集状态持久化

```typescript
// 前端状态管理
interface FragmentState {
  collectedFragments: string[]; // 已收集的碎片ID列表
  lastCollectedAt: Record<string, number>; // 每个碎片的收集时间戳
  totalCollected: number; // 当前收集总数
}

// 保存到localStorage
// ⚠️ 修复 P1-007：统一持久化契约，废弃旧的 'zhensuo_fragments' 键名
function saveFragmentProgress(state: FragmentState) {
  localStorage.setItem('zhensuo_fragment_state', JSON.stringify(state));
}

// 同步到后端(如用户已登录)
// ⚠️ 修复 P1-007：统一使用 POST /api/state/fragment 接口
async function syncFragmentProgress(userId: string, state: FragmentState) {
  await fetch('/api/state/fragment', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ userId, ...state })
  });
}
```


### 特殊规则

1. **Fragment-06 (`CL-FRAG-01`)**:
   - 这是七碎片结构中的第六个响应节点
   - 收集后写入 `zhensuo_fragment_state.collectedFragments`
   - 不承担 TM 层入口职责

2. **Fragment-07 (`SA-FRAG-07`)**:
   - 最后一个响应节点,也是赵启最终提交的残留
   - 收集后会触发特殊的视觉反馈(红色脉冲边框闪烁3次)
   - 自动在TM-COND-01中更新为"结构闭合"

3. **重复收集处理**:
   - 如果玩家再次搜索已收集碎片的触发词,显示"已归档"标记
   - 不重复计数,但允许重新阅读内容

---

*文档结束*
