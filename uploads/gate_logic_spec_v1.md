# Gate Logic Specification v1.0

> **状态**：legacy / frozen reference  
> **替代入口**：`zhen_suo_unified_gate_projection_spec_v2.md`  
> **冻结原因**：本稿与 `zhen_suo_gate_logic_specification_v1.md`、OA supplement、Unified Patch 中的门控定义长期并存，已不再作为现役 gate 单一真源。  
> **保留用途**：仅保留早期问题门/软门原始措辞与历史示例。  
>
> **文档版本**: v1.0  
> **创建日期**: 2026-04-09  
> **说明**: 本文档定义《镇锁》所有页面访问的门控逻辑,包括软门机制、硬门机制、问题门设计。

---

## 一、门控类型定义

### 1.1 问题门 (Question Gate) - 本作核心机制

**定义**: 玩家通过输入更具体、更准确的搜索词来"解锁"更深层次的内容,而非传统的进度锁或权限等级。

**实现原理**:
```typescript
interface QuestionGate {
  triggerTerms: string[];        // 触发词列表
  matchType: 'exact' | 'fuzzy';  // 匹配类型
  resultPageId: string;          // 目标页面
  projectionLevel: ProjectionLevel; // 投影层级
}

enum ProjectionLevel {
  PUBLIC = 'public',      // 公开投影 - 外层信息
  EVIDENCE = 'evidence',  // 证据投影 - 中层信息
  RESTRICTED = 'restricted', // 受限投影 - 需条件的核心真相
  EXECUTION = 'execution' // 执行投影 - 终局层专属
}
```

**示例**:
```json
{
  "triggerTerms": ["林晓"],
  "matchType": "fuzzy",
  "resultPageId": "CL-ARCH-RSP-NAME-01",
  "projectionLevel": "public"
}
```

### 1.2 软门 (Soft Gate)

**定义**: 页面可访问,但首次访问时仅显示受限内容,满足条件后显示完整内容。

**适用页面**: OA-B2-01, OA-DNR-01

**实现逻辑**:
```typescript
interface SoftGate {
  pageId: string;
  unlockConditions: UnlockCondition[];
  restrictedView: RestrictedContent;
  fullView: FullContent;
}

interface UnlockCondition {
  type: 'fragment_count' | 'layer_completion' | 'annotation_read';
  threshold: number | boolean;
  operator: '>=' | '==' | '&&' | '||';
}

// OA-B2-01 和 OA-DNR-01 的解锁条件(满足任一即可)
// ⚠️ 修复 P0-001：移除对 OA-FRAG-02 的前置依赖，防止自锁
const oaRestrictedPagesUnlockConditions = [
  { type: 'fragment_count', threshold: 3, operator: '>=' },
  { type: 'sa_layer_completion', threshold: true, operator: '==' },
  { 
    condition: {
      type: 'annotation_read',
      pageId: 'OA-MNT-01',
      annotationCount: 'all',
      && searchedTerm: '执行接口'
    }
  }
];
```

**前端状态管理**:
```typescript
// Redux/Zustand Store
interface GameState {
  fragmentCount: number;           // 当前收集的碎片数 (0-7)
  visitedPages: Set<string>;       // 已访问页面集合
  saLayerCompleted: boolean;       // SA层是否完成阅读
  oaMntAnnotationsRead: boolean;   // OA-MNT-01批注是否读完
  searchedExecInterface: boolean;  // 是否搜索过"执行接口"
  
  // 计算属性
  canAccessFullOAB201(): boolean {
    return this.fragmentCount >= 3 || 
           this.saLayerCompleted || 
           (this.oaMntAnnotationsRead && this.searchedExecInterface);
  }
}
```

### 1.3 硬门 (Hard Gate) - 本作不使用

**明确禁止**:
- ❌ 进度条锁定
- ❌ 章节锁
- ❌ 显式权限等级("Level 3 Required")
- ❌ "必须先过A点才能进B点"的硬性端点锁

**例外**: TM层结局页的条件锁定属于"叙事性硬门",因其是游戏设计的核心抉择点,不属于传统意义上的进度锁。

---

## 二、搜索触发边界定义

### 2.1 触发词索引结构

```typescript
interface SearchIndex {
  [term: string]: SearchResult[];
}

interface SearchResult {
  pageId: string;
  relevanceScore: number;  // 相关性分数 (0-1)
  projectionLevel: ProjectionLevel;
  requiresContext?: ContextRequirement;
}

interface ContextRequirement {
  minFragmentCount?: number;
  requiredVisitedPages?: string[];
  layerRestriction?: LayerType[];
}
```

### 2.2 精确匹配 vs 模糊匹配

**精确匹配规则**:
- 触发词与用户输入完全一致(忽略大小写)
- 示例: `PHX-ALPHA` 仅在用户输入 exactly "PHX-ALPHA" 时触发
- 用途: 系统级关键词、指令集

**模糊匹配规则**:
- 使用 Levenshtein Distance ≤ 2 或包含子串匹配
- 示例: 输入 "凤凰"、"phoenix"、"凤皇" 均可匹配到 `CL-ARCH-RSP-PHX-01`
- 用途: 自然语言查询、玩家探索

### 2.3 多结果排序算法

当单个触发词对应多个搜索结果时:

```typescript
function sortSearchResults(results: SearchResult[], userContext: UserContext): SearchResult[] {
  return results.sort((a, b) => {
    // 1. 优先显示投影层级更高的结果
    const levelPriority = { execution: 4, restricted: 3, evidence: 2, public: 1 };
    if (levelPriority[a.projectionLevel] !== levelPriority[b.projectionLevel]) {
      return levelPriority[b.projectionLevel] - levelPriority[a.projectionLevel];
    }
    
    // 2. 其次按相关性分数排序
    if (a.relevanceScore !== b.relevanceScore) {
      return b.relevanceScore - a.relevanceScore;
    }
    
    // 3. 最后按页面ID字母序(稳定性)
    return a.pageId.localeCompare(b.pageId);
  });
}
```

---

## 三、PHX-ALPHA 双通道机制实现

### 3.1 通道一: 视觉彩蛋触发 ("凤凰")

**触发词**: `凤凰`、`phoenix`、`凤皇`

**行为**:
1. 加载 `CL-ARCH-RSP-PHX-01` 页面
2. 页面初始渲染为正常CL层样式
3. **0.5秒后**,整个页面突然切换为道教符箓风格(朱砂红底、篆书文字)
4. **再经过0.5秒**(总时长1秒),恢复正常CL层样式
5. 页面内容保持不变,仅视觉层短暂变化

**CSS动画实现**:
```css
@keyframes phxFlash {
  0% { filter: none; }
  50% { 
    filter: sepia(1) hue-rotate(-50deg) saturate(5);
    background-color: #C41E24; /* 朱砂红 */
  }
  100% { filter: none; }
}

.cl-arch-rsp-phx-01.phx-flash {
  animation: phxFlash 1s ease-in-out;
}

.cl-arch-rsp-phx-01.phx-flash .content-text {
  font-family: 'Ma Shan Zheng', cursive; /* 篆书替代字体 */
  color: #FFD700; /* 星辰金 */
}
```

**JavaScript触发**:
```javascript
useEffect(() => {
  if (pageId === 'CL-ARCH-RSP-PHX-01') {
    elementRef.current.classList.add('phx-flash');
    setTimeout(() => {
      elementRef.current.classList.remove('phx-flash');
    }, 1000); // 总时长1秒
  }
}, [pageId]);
```

### 3.2 通道二: 系统触发关键词 ("PHX-ALPHA")

**触发词**: `PHX-ALPHA` (精确匹配,区分大小写)

**行为**:
1. 加载 `CL-ARCH-RSP-PHX-01` 页面
2. **无视觉闪现效果**
3. 页面顶部显示额外的系统日志区块:

```
╔══════════════════════════════════════════════════╗
║  SYSTEM LOG :: PHX-ALPHA PROTOCOL                ║
║  STATUS: DORMANT                                 ║
║  LAST ACTIVATION: 2024-02-15 03:33:33            ║
║                                                  ║
║  WARNING: This protocol is reserved for         ║
║  emergency system reset. Unauthorized           ║
║  activation will trigger countermeasures.        ║
╚══════════════════════════════════════════════════╝
```

**设计意图**: 
- "凤凰"触发词给普通玩家一个神秘的视觉体验
- "PHX-ALPHA"触发词给硬核玩家揭示这是一个真实的系统协议
- 两者指向同一页面,但提供不同的信息密度

---

## 四、TM层结局锁定逻辑

### 4.1 结局A (焚毁协议)

**前置条件**: 无

**触发词**: `烈火`、`焚毁`、`方案A`

**实现**:
```typescript
function canAccessEndingA(state: GameState): boolean {
  return true; // 无条件开放
}
```

### 4.2 结局B (替换协议)

**前置条件**: 至少收集1个碎片

**触发词**: `替换`、`方案B`

**实现**:
```typescript
function canAccessEndingB(state: GameState): boolean {
  return state.fragmentCount >= 1;
}
```

**未满足条件时的提示**:
```
> 该方案尚未就绪。

> 你需要先理解这个系统的运作方式。
  去寻找那些散落的碎片。

> [返回 最终接口]
```

### 4.3 结局C (七星破阵)

**前置条件**: 收集全部7个碎片

**触发词**: `七星破阵`、`方案C`、`JiuKu`、`太一九库`

**实现**:
```typescript
function canAccessEndingC(state: GameState): boolean {
  return state.fragmentCount === 7;
}
```

**未满足条件时的提示**:
```
> 该方案尚未就绪。

> 矩阵结构不完整。
  七个节点必须全部响应,才能执行此方案。
  你还未听到机房的哀嚎。
  你还未读懂虚无的指针。

> [返回 最终接口]
```

---

## 五、错误处理协议

### 5.1 无效搜索词

**触发条件**: 用户输入的词语不在任何触发词列表中

**响应**:
```
> 未找到相关记录。

> 建议:
  - 检查拼写是否正确
  - 尝试使用更具体的术语
  - 回顾之前发现的关键词

> [返回首页]
```

### 5.2 跨层访问违规

**触发条件**: 玩家在TM层尝试访问非TM层页面

**响应**:
```
> 访问被拒绝。

> 当前处于执行层,外部导航已被屏蔽。
  你只能在此层内移动。

> 可用指令:
  - 最终接口 / 条件核对 / 执行说明 / 输入接口
  - 烈火 / 替换 / 七星破阵

> [返回 最终接口]
```

### 5.3 数据库连接失败

**触发条件**: 后端API返回5xx错误

**响应**:
```
> 系统暂时无法访问。

> 错误代码: SYS_ERR_5XX
  请稍后重试。

> [刷新页面]
```

### 5.4 本地存储损坏

**触发条件**: localStorage/sessionStorage中的数据格式异常

**响应**:
```
> 检测到本地数据异常。

> 这可能是由于浏览器缓存损坏导致。
  建议清除缓存后重新访问。

> [清除缓存并刷新]
```

**修复脚本**:
```javascript
function repairLocalStorage() {
  try {
    localStorage.removeItem('zhensuo_game_state');
    sessionStorage.clear();
    window.location.reload();
  } catch (error) {
    console.error('Failed to repair local storage:', error);
    alert('请手动清除浏览器缓存后刷新页面');
  }
}
```

---

## 六、性能预算

### 6.1 页面加载时间

- CL/FR/SR层: < 1.5s (3G网络)
- AD/SA/OA层: < 2s (3G网络)
- TM层: < 1s (3G网络,纯文本无图片)

### 6.2 搜索响应时间

- 本地索引查询: < 50ms
- 远程API查询: < 500ms (含网络延迟)

### 6.3 内存占用

- 单页面DOM节点: < 500个
- 全局状态对象: < 1MB
- 搜索索引缓存: < 5MB

---

*本文档应与 RTB Bible v1.1 保持一致,任何门控逻辑变更需同步更新两处。*
