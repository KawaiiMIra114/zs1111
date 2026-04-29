# Fragment Collection Chain v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-09  
> **说明**: 本文档定义《镇锁》七碎片的收集依赖关系、触发词映射、状态持久化逻辑。

---

## 一、七碎片清单

> **重要说明**：本文档以 Phase 5/6 终局设定为准，定义了七碎片的最终顺序、Page ID、触发词和可见标签。任何 L2 文案或 SSOT 中的碎片定义必须与此表保持一致。

| 碎片编号 | Page ID | Visible Label | 所在层级 | 主触发词 | 收集阶段 |
|---------|---------|---------------|---------|---------|---------|
| FRAG-01 | SA-FRAG-01 | 碎片记录 I：初始之种 | SA层 | `hash_zq_init` | 早期(进入SA层后) |
| FRAG-02 | FR-FRAG-01 | 碎片记录 II：物理哀嚎 | FR层 | `err_code_7x` | 早期(论坛探索) |
| FRAG-03 | SA-FRAG-02 | 碎片记录 III：镇压频段 | SA层 | `fswltz_brk` | 中期(SA层内) |
| FRAG-04 | OA-FRAG-01 | 碎片记录 IV：虚无指针 | OA层 | `dnr_null_ptr` | 中期(OA层探索) |
| FRAG-05 | OA-FRAG-02 | 碎片记录 V：血肉阵列 | OA层 | `b2_ghost_node` | 中后期(OA层内) |
| FRAG-06 | CL-FRAG-01 | 碎片记录 VI：优质耗材 | CL层 | `lx_soul_dump` | 后期(CL层深挖) |
| FRAG-07 | SA-FRAG-07 | 碎片记录 VII：钥匙 | SA层 | `zq_final_commit` | 终局(SA层末尾) |

---

## 二、碎片获取流程图

```
游戏开始
    ↓
[多线探索 - 无固定顺序]
    │
    ├──→ [SA层入口]
    │       SA-ROOT-01 (影子档案根目录)
    │           ├→ SA-README-01 (赵启说明)
    │           ├→ SA-FRAG-01 ←─────── FRAG-01 获得 (hash_zq_init)
    │           └→ SA-LINK-01 (关联证据索引)
    │                   └→ SA-FRAG-07 ←─── FRAG-07 获得 (zq_final_commit, 终局钥匙)
    │
    ├──→ [FR层探索]
    │       FR-THD-FSWLTZ-01 / FR-THD-EXP-01 等帖子
    │           └→ FR-FRAG-01 ←───────── FRAG-02 获得 (err_code_7x)
    │
    ├──→ [SA层内继续]
    │       阅读 SA-FRAG-01 后
    │           └→ SA-FRAG-02 ←───────── FRAG-03 获得 (fswltz_brk)
    │
    ├──→ [OA层探索]
    │       OA-HUB-01 → [FRAG] 模块
    │           ├→ OA-FRAG-01 ←───────── FRAG-04 获得 (dnr_null_ptr)
    │           └→ OA-FRAG-02 ←───────── FRAG-05 获得 (b2_ghost_node)
    │
    └──→ [CL层深挖]
            CL-ARCH-RSP-LX-01 / CL-SRC-01
                └→ CL-FRAG-01 ←───────── FRAG-06 获得 (lx_soul_dump)
    ↓
[七碎片完整]
    ↓
TM-COND-01 显示"结构接近闭合"
    ↓
TM-EXEC-01 解锁方案C (输入 TaiYiJiuKu)
```

---

## 三、碎片触发词详细定义

### 3.1 FRAG-01 (SA-FRAG-01) - 初始之种

**触发路径**:
1. 玩家进入 SA-ROOT-01（影子档案根目录）
2. 在文件列表中找到 `SA-FRAG-01`
3. 点击或通过搜索 `hash_zq_init` 直接进入

**触发词映射**:
```json
{
  "pageId": "SA-FRAG-01",
  "primaryTrigger": "hash_zq_init",
  "secondaryTriggers": ["初始哈希", "赵启初始化"],
  "matchType": "exact",
  "caseSensitive": false,
  "discoveryMethod": "direct_access_from_SA_ROOT_or_search"
}
```

### 3.2 FRAG-02 (FR-FRAG-01) - 物理哀嚎

**触发路径**:
1. 玩家在 `FR-SUP-QUOTE-01` 的系统折叠记录中发现非标准错码；`FR-THD-EXP-01` 与 `FR-THD-FSWLTZ-01` 仅作为提示来源
2. 搜索 `err_code_7x` 进入 `FR-FRAG-01`

**触发词映射**:
```json
{
  "pageId": "FR-FRAG-01",
  "primaryTrigger": "err_code_7x",
  "secondaryTriggers": ["错误代码7X", "系统报错残影"],
  "matchType": "exact",
  "caseSensitive": false,
  "canonicalSource": "FR-SUP-QUOTE-01",
  "optionalHintPages": ["FR-THD-EXP-01", "FR-THD-FSWLTZ-01"],
  "discoveryMethod": "hidden_error_code_in_processed_quote_residue"
}
```

### 3.3 FRAG-03 (SA-FRAG-02) - 镇压频段

**触发路径**:
1. 阅读 SA-FRAG-01 后，页面底部出现"下一个碎片"链接
2. 或在 SA 层文档中发现变异拼音线索，搜索 `fswltz_brk`

**触发词映射**:
```json
{
  "pageId": "SA-FRAG-02",
  "primaryTrigger": "fswltz_brk",
  "secondaryTriggers": ["福生无量突破", "音频破解"],
  "matchType": "exact",
  "caseSensitive": false,
  "discoveryMethod": "link_from_SAFRAG01_or_search"
}
```

### 3.4 FRAG-04 (OA-FRAG-01) - 虚无指针

**触发路径**:
1. 玩家在 OA-HUB-01 看到 `[FRAG] 碎片` 模块
2. 点击进入 `OA-FRAG-01`，或搜索 `dnr_null_ptr`

**触发词映射**:
```json
{
  "pageId": "OA-FRAG-01",
  "primaryTrigger": "dnr_null_ptr",
  "secondaryTriggers": ["空指针", "DNR虚无"],
  "matchType": "exact",
  "caseSensitive": false,
  "discoveryMethod": "oa_hub_frag_module_or_search"
}
```

### 3.5 FRAG-05 (OA-FRAG-02) - 血肉阵列

**触发路径**:
1. 阅读 OA-FRAG-01 后，页面底部显示"还有更多未归档数据"链接
2. 或在 B2 节点负载报告的表格缝隙中发现异常采购串，搜索 `b2_ghost_node`

**触发词映射**:
```json
{
  "pageId": "OA-FRAG-02",
  "primaryTrigger": "b2_ghost_node",
  "secondaryTriggers": ["幽灵节点", "血肉服务器"],
  "matchType": "exact",
  "caseSensitive": false,
  "discoveryMethod": "link_from_OAFRAG01_or_search"
}
```

### 3.6 FRAG-06 (CL-FRAG-01) - 优质耗材

**触发路径**:
1. 玩家在 CL-ARCH-RSP-LX-01 页面查看源码，或在 CL-SRC-01 中发现 Base64 编码字符串
2. 解码后得到触发词 `lx_soul_dump`
3. 搜索 `lx_soul_dump` 进入 `CL-FRAG-01`

**触发词映射**:
```json
{
  "pageId": "CL-FRAG-01",
  "primaryTrigger": "lx_soul_dump",
  "secondaryTriggers": ["灵魂转储", "林晓意识备份"],
  "matchType": "exact",
  "caseSensitive": false,
  "discoveryMethod": "base64_decode_from_CL_SRC_01"
}
```

### 3.7 FRAG-07 (SA-FRAG-07) - 钥匙

**触发路径**:
1. 阅读 SA-LINK-01（关联证据索引）后，发现"证据链缺口:#3-#6已损毁,#7幸存"的提示
2. 或在 SA-README-01 最底部找到 Base64 码，解码后搜索 `zq_final_commit`

**触发词映射**:
```json
{
  "pageId": "SA-FRAG-07",
  "primaryTrigger": "zq_final_commit",
  "secondaryTriggers": ["最终提交", "赵启终局"],
  "matchType": "exact",
  "caseSensitive": false,
  "discoveryMethod": "SA_LINK_01_clue_or_base64_from_SA_README_01",
  "note": "这是解锁结局C的最终钥匙，收集后将激活 TM-COND-01 的结构闭合状态"
}
```

---

## 四、碎片收集状态持久化

### 4.1 本地存储Schema

```typescript
interface FragmentState {
  collectedFragments: Set<string>;  // 已收集的碎片ID集合
  lastCollectedAt: {                // 每个碎片的收集时间戳
    [fragmentId: string]: number;
  };
  totalCollected: number;           // 当前收集总数 (computed)
}

// localStorage key: 'zhensuo_fragment_state'
// ⚠️ 修复 P1-007：统一持久化契约，废弃 rtb_bible_supplement 中的旧定义
// 示例数据:
{
  "collectedFragments": ["FRAG-01", "FRAG-02", "FRAG-03"],
  "lastCollectedAt": {
    "FRAG-01": 1712345678901,
    "FRAG-02": 1712349278901,
    "FRAG-03": 1712352878901
  },
  "totalCollected": 3
}
```

### 4.2 同步接口契约

- **Endpoint**: `POST /api/state/fragment`
- **Payload**: `{ userId, fragmentId, triggerKeyword }`
- **⚠️ 修复 P1-007**：统一使用此接口进行碎片状态同步，废弃 `PUT /api/v1/player/fragments`。

### 4.2 状态同步逻辑

```typescript
class FragmentManager {
  private storageKey = 'zhensuo_fragment_state';
  
  // 标记碎片为已收集
  markFragmentCollected(fragmentId: string): void {
    const state = this.loadState();
    if (!state.collectedFragments.has(fragmentId)) {
      state.collectedFragments.add(fragmentId);
      state.lastCollectedAt[fragmentId] = Date.now();
      state.totalCollected = state.collectedFragments.size;
      this.saveState(state);
      
      // 触发全局事件,供TM-COND-01监听
      window.dispatchEvent(new CustomEvent('fragment_collected', {
        detail: { fragmentId, totalCount: state.totalCollected }
      }));
    }
  }
  
  // 检查是否收集完整
  isComplete(): boolean {
    const state = this.loadState();
    return state.totalCollected === 7;
  }
  
  // 获取已收集的碎片列表
  getCollectedFragments(): string[] {
    const state = this.loadState();
    return Array.from(state.collectedFragments).sort();
  }
  
  private loadState(): FragmentState {
    const data = localStorage.getItem(this.storageKey);
    if (!data) {
      return {
        collectedFragments: new Set(),
        lastCollectedAt: {},
        totalCollected: 0
      };
    }
    const parsed = JSON.parse(data);
    return {
      ...parsed,
      collectedFragments: new Set(parsed.collectedFragments)
    };
  }
  
  private saveState(state: FragmentState): void {
    localStorage.setItem(this.storageKey, JSON.stringify({
      ...state,
      collectedFragments: Array.from(state.collectedFragments)
    }));
  }
}
```

### 4.3 防作弊机制

**问题**: 玩家可能通过修改localStorage伪造碎片收集状态

**解决方案**:
1. **服务器端验证**: 关键操作(如访问TM-C-01)时,向后端发送请求验证碎片收集真实性
2. **行为日志**: 记录每个碎片的访问时间、停留时长、前置页面,检测异常模式
3. **哈希校验**: 对状态数据进行HMAC签名,防止简单篡改

```typescript
// 简化的防作弊验证
function validateFragmentCollection(state: FragmentState): boolean {
  // 检查时间戳合理性(不能在1秒内收集7个碎片)
  const timestamps = Object.values(state.lastCollectedAt);
  if (timestamps.length >= 2) {
    const minInterval = 30000; // 最少30秒间隔
    for (let i = 1; i < timestamps.length; i++) {
      if (timestamps[i] - timestamps[i-1] < minInterval) {
        console.warn('Suspicious fragment collection pattern detected');
        return false;
      }
    }
  }
  
  // 检查前置条件(例如SA-FRAG-01必须在访问SA-ROOT-01后才能获得)
  // ... 更多验证逻辑
  
  return true;
}
```

---

## 五、碎片Hint系统

### 5.1 TM-COND-01中的渐进提示

**阶段一 (0-2碎片)**:
```
> 矩阵中存在大量沉默区域。
  节点之间几乎没有信号传递。
  结构断裂严重。

> 节点响应不足
```

**阶段二 (3-5碎片)**:
```
> 部分节点已建立连接。
  但仍有断裂带将它们彼此隔绝。
  你能感觉到——它们在等待彼此。
  
  你还未听到机房的哀嚎。        ← 暗示FR/SA层痛苦证据
  你还未读懂虚无的指针。        ← 暗示OA层DNR异常
  有些碎片仍沉默于矩阵深处。

> 节点响应不足
```

**阶段三 (6碎片)**:
```
> 结构出现致命缺口。
  整个矩阵都在向沉默区域发出信号。
  你听到了吗？
  
  钥匙的形状已经显现,但闭合路径仍不稳定。
  去回查仍未形成稳定投影的残注。

> 结构仍未闭合
```

### 5.2 可选的碎片追踪UI

**设计原则**: 不主动提供；若玩家搜索 `结构状态` 或 `我还缺什么`,可显示一个极简的结构提示界面，但不显示数量。

**触发词**: `结构状态`、`我还缺什么`、`fragment status`

**响应页面**:
```
╔══════════════════════════════════════════════════╗
║  结构响应状态                                     ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  ● 已响应节点：官网残像                           ║
║  ● 已响应节点：维护残句                           ║
║  ○ 静默节点：来源未稳定                           ║
║  ○ 静默节点：来源未稳定                           ║
║  ○ 静默节点：来源未稳定                           ║
║  ○ 静默节点：来源未稳定                           ║
║  ○ 静默节点：来源未稳定                           ║
║                                                  ║
║  结构未闭合                                       ║
║                                                  ║
║  [关闭]                                           ║
║                                                  ║
╚══════════════════════════════════════════════════╝
```

**注意**: 此页面仅为辅助工具,不影响核心ARG体验。 hardcore玩家可以完全不使用此功能。

---

## 六、碎片内容完整性校验

### 6.1 每个碎片的必需元素

所有碎片页面必须包含:
1. **唯一标识符**: 明确的Fragment ID (FRAG-01 ~ FRAG-07)
2. **来源标注**: 该碎片从哪个页面/情境中提取
3. **叙事信息**: 推进剧情的关键线索
4. **收集确认**: 访问即自动标记为已收集(无需额外操作)

### 6.2 碎片之间的关联性

- FRAG-01 & FRAG-02: 早期线索,暗示"林晓的意识被转移"
- FRAG-03 & FRAG-04: 赵启的证据包,揭示"8023项目的真相"
- FRAG-05: 编号跳跃暗示"#3-#6已损毁",增加神秘感
- FRAG-06 & FRAG-07: OA层的补充证据,完善拼图

**设计意图**: 碎片不是随机散落,而是按叙事节奏分布在各个层级,引导玩家逐步深入。

---

*本文档应与 `zhen_suo_unified_gate_projection_spec_v2.md` 和 RTB Bible v1.1 保持一致。*
