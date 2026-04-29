# Search Trigger Lexicon & Boundary Specification v1.0

**文档类型**: L3 技术规格
**对应 SSOT**: `search_trigger_map_v1.md`, `zhen_suo_unified_gate_projection_spec_v2.md`, `error_handling_protocol_v1.md`
**关联文档**: `rtb_bible_supplement_v1.1.md`, `api_endpoint_definitions_v1.md`, `information_architecture_master_table_*.md`
**创建日期**: 2026-04-09
**状态**: active / compatibility appendix

---

## 一、概述

本文档只保留搜索触发的匹配算法、容错与缓存策略。触发词到页面的权威映射以 `search_trigger_map_v1.md` 为准，门控与投影以 `zhen_suo_unified_gate_projection_spec_v2.md` 为准，玩家可见错误码以 `error_handling_protocol_v1.md` 为准。

**核心原则**:
1. **模糊容错**: 支持拼音首字母、常见错别字、繁简体混用
2. **层级隔离**: 不同层级的相同关键词返回不同匹配对象；多结果列表仅限 RTB 批准的 result cluster
3. **渐进揭露**: 部分关键词需满足前置条件才返回完整结果
4. **反作弊保护**: 禁止通过正则穷举所有可能组合

---

## 二、搜索接口定义

### 2.1 API Endpoint

```http
POST /api/search
Content-Type: application/json

{
  "userId": "uuid-string",
  "keyword": string
}
```

玩家状态不由客户端请求体直传，服务端通过 `GET /api/state/{user_id}`、`Fragment_Progress`、`Gate_State` 与 `Structure_State` 读取并判定。

### 2.2 响应格式

```json
{
  "matchedPageId": "CL-ARCH-RSP-PHX-01",
  "visibleLabel": "查询结果 · PHX-ALPHA（凤凰）",
  "projectionLevel": "PUBLIC",
  "feedbackCode": "SEARCH_MATCH_PUBLIC",
  "match": {
    "queryNormalized": "凤凰",
    "matchType": "exact",
    "confidence": 0.95
  }
}
```

默认搜索响应必须是单一 canonical record，不返回 `total_count`、`hidden_results_count` 或任何会泄露受限页面存在性的计数。只有 RTB Bible 显式批准的 result cluster 才允许返回列表结构，且必须使用 `clusterId`、`primaryPageId`、`relatedPageIds` 与 `feedbackCode` 标注。

---

## 三、触发词分类体系

### 3.1 一级触发词（核心真相类）

这些词汇直接关联主线剧情，必须在多个层级中返回相关结果。

| 触发词 | 变体 | 命中页面 | 层级过滤 | 前置条件 |
|--------|------|---------|---------|---------|
| 3楼 | 三楼, 3F, third floor, san lou | CL-ARCH-RSP-PHX-01, FR-THD-GH-01, SA-README-01, OA-NOTE-01, TM-AFTER-B-01 | 无 | 无 |
| 8023 | 八零二三, ba ling er san | FR-THD-8023-01, FR-SRH-8023-01, AD-TICKET-THD-01, SA-ROOT-01, SA-ARCH-8023-01 | 无 | 无 |
| DST | dst, Deep Sleep Therapy, 深眠疗法 | CL-ART-01, CL-ART-04, CL-ARCH-RSP-NAME-01, SA-ARCH-GH-01, SA-ARCH-8023-01, OA-HUB-01, TM-HUB-01 | 无 | 无 |
| gh0st_x | ghost_x, gh0st, ghost x | CL-REV-17, FR-THD-GH-01, FR-USR-GH-01, FR-SUP-01, AD-TICKET-GH-01, SA-ROOT-01, SA-README-01, SA-LINK-01, OA-B2-01, OA-LINK-EXEC-01, TM-AFTER-A-01 | 无 | 无 |
| 凤凰 | phoenix, feng huang, PHX | CL-ARCH-RSP-PHX-01, FR-THD-FAM-01, FR-FAM-INDEX-01, SA-FRAG-01, OA-DNR-01, TM-AFTER-A-01, TM-AFTER-B-01 | 无 | 无 |
| 林浩 | lin hao, LH-2024-001 | SR-WX-CLINIC-01, CL-ARCH-RSP-LX-01, FR-THD-FAM-01, SA-FRAG-01 | 无 | 无 |
| 记忆清除 | 记忆模糊, memory wipe, 失忆 | SR-MAIL-02, CL-ART-04, CL-ARCH-RSP-LX-01, FR-THD-FAM-01, FR-FAM-INDEX-01, SA-FRAG-01, OA-DNR-01, TM-AFTER-A-01 | 无 | 无 |

**实现示例**:
```javascript
// 前端搜索逻辑伪代码
if (normalizeQuery(query).includes('3楼') || normalizeQuery(query).includes('三楼')) {
  return buildSingleSearchResponse({
    matchedPageId: 'CL-ARCH-RSP-PHX-01',
    visibleLabel: getFullVisibleLabel('CL-ARCH-RSP-PHX-01'),
    projectionLevel: 'PUBLIC',
    feedbackCode: 'SEARCH_MATCH_PUBLIC',
    matchType: 'exact',
    confidence: 1.0
  });
}
```

---

### 3.2 二级触发词（线索延伸类）

这些词汇提供支线信息或背景故事，通常在特定层级才有意义。

| 触发词 | 变体 | 命中页面 | 层级过滤 | 前置条件 |
|--------|------|---------|---------|---------|
| 投诉 | complaint, tousu, CCP | SR-CLM-01, FR-SUP-01, FR-SUP-QUOTE-01 | SR, FR | 无 |
| 工单 | ticket, gongdan | AD-TICKET-THD-01, AD-TICKET-GH-01 | AD | 无 |
| 管理员日志 | admin log, rizi, OA | OA-PROC-01, OA-HR-01, OA-NOTE-01 | OA | 需从OA-HUB-01进入 |
| 碎片 | fragment, suipian, FRAG | FR-THD-8023-01, FR-THD-GH-01, FR-FAM-INDEX-01, SA-FRAG-01, OA-FRAG-01, OA-FRAG-02 | FR, SA, OA | 无 |
| EXECUTE | execute protocol, 执行协议 | OA-FRAG-02, TM-HUB-01 | OA, TM | 需在OA层收集至少3个碎片 |

**特殊规则**:
- "EXECUTE"在OA层仅在满足碎片条件后才出现在搜索结果中
- "投诉"在SR层返回CCP-2024-03891，在FR层返回论坛求助帖

---

### 3.3 三级触发词（隐藏彩蛋类）

这些词汇不会直接出现在任何可见文案中，需要玩家通过推理或外部线索获得。

| 触发词 | 来源提示 | 命中页面 | 解锁条件 |
|--------|---------|---------|---------|
| TaiYi | TM-C-01结局文本提及 | SA-ARCH-GH-01 | 已完成一次结局C |
| Meridian | OA-PROC-01进程名中的root@meridian | CL-ARCH-RSP-NAME-01 | 无 |
| eng_01 | OA-HR-01人员档案中的匿名工程师 | SA-README-01 | 已从OA-HR-01看到P004条目 |
| B2专区 | OA-HUB-01导航菜单 | OA-B2-01 | 需从OA-HUB-01点击[DNR]链接，不可直接搜索到达 |
| Level-5 | OA-HR-01权限等级 | OA-HR-01 | 无 |

**反作弊措施**:
```javascript
// 禁止直接搜索"B2专区"到达OA-B2-01
if (query === 'B2专区' && !playerState.flags.includes('unlocked_from_oa_hub')) {
  return {
    matchedPageId: null,
    visibleLabel: null,
    projectionLevel: "PUBLIC",
    feedbackCode: "ERR-NO-HIT"
  };
}
```

---

## 四、层级过滤规则

### 4.1 跨层级搜索行为矩阵

| 当前层级 | 允许搜索的范围 | 特殊限制 |
|---------|--------------|---------|
| INTRO | 仅INTRO自身 | 无 |
| SR | SR + CL（浅层） | 无法搜索到FR/SA/OA/TM的内容 |
| CL | CL + FR + AD | 可搜索到大部分中层内容 |
| FR | FR + AD + SA | 可搜索到Shadow Archive |
| AD | AD + SA + OA | 可搜索到OA层入口 |
| SA | SA + OA + TM | 可搜索到终局层 |
| OA | OA + TM | 接近终局 |
| TM | 仅TM自身 | 终局层隔离，无法回溯 |

**实现逻辑**:
```javascript
const layerHierarchy = ['INTRO', 'SR', 'CL', 'FR', 'AD', 'SA', 'OA', 'TM'];
const currentLayerIndex = layerHierarchy.indexOf(currentLayer);

// 只返回当前层级及之前层级的结果（TM层除外）
if (currentLayer !== 'TM') {
  filteredResults = allResults.filter(r =>
    layerHierarchy.indexOf(r.layer) <= currentLayerIndex
  );
} else {
  // TM层只能搜索TM自身
  filteredResults = allResults.filter(r => r.layer === 'TM');
}
```

---

### 4.2 软门机制集成

对于采用软门机制的页面（OA-B2-01, OA-DNR-01），搜索结果需根据玩家状态动态调整：

```javascript
function getSearchResultForSoftGate(pageId, playerState) {
  if (pageId === 'OA-B2-01' || pageId === 'OA-DNR-01') {
    // 以 zhen_suo_unified_gate_projection_spec_v2.md 为唯一现役依据，移除 OA-FRAG-02 依赖
    const isUnlocked = playerState.fragmentCount >= 3 ||
                       playerState.saLayerCompleted ||
                       (playerState.oaMntAnnotationsRead && playerState.hasSearchedExecInterface);

    if (!isUnlocked) {
      return {
        matchedPageId: pageId,
        visibleLabel: getFullVisibleLabel(pageId),
        projectionLevel: 'RESTRICTED',
        feedbackCode: 'ERR-BLOCKED-CONTEXT',
        previewText: '████████████████ 投影边界溢出...'
      };
    }
  }

  // 正常返回完整结果
  return {
    matchedPageId: pageId,
    visibleLabel: getFullVisibleLabel(pageId),
    projectionLevel: getProjectionLevel(pageId),
    feedbackCode: 'SEARCH_MATCH_PUBLIC',
    previewText: getPreviewText(pageId)
  };
}
```

---

## 五、模糊匹配算法

### 5.1 拼音转换表

```javascript
const pinyinMap = {
  '三楼': ['san lou', 'sl'],
  '凤凰': ['feng huang', 'fh', 'phoenix'],
  '林浩': ['lin hao', 'lh'],
  '记忆清除': ['ji yi qing chu', 'jyqc']
};

function normalizeQuery(query) {
  let normalized = query.toLowerCase().trim();

  // 繁简转换
  normalized = traditionalToSimplified(normalized);

  // 拼音匹配
  for (const [chinese, pinyins] of Object.entries(pinyinMap)) {
    if (normalized === chinese || pinyins.includes(normalized)) {
      return chinese; // 统一转换为中文标准形式
    }
  }

  return normalized;
}
```

### 5.2 编辑距离容错

对于长度≤4的短词，允许1个字符的编辑距离：

```javascript
import { levenshteinDistance } from 'string-similarity';

function isFuzzyMatch(query, target) {
  if (query.length <= 4) {
    return levenshteinDistance(query, target) <= 1;
  }
  return query.includes(target) || target.includes(query);
}

// 示例: "凤皇" → 匹配 "凤凰"
// 示例: "ghos" → 匹配 "gh0st_x"
```

---

## 六、性能预算与缓存策略

### 6.1 响应时间要求

| 指标 | 目标值 | 降级方案 |
|------|-------|---------|
| P95延迟 | < 200ms | 返回缓存响应 |
| P99延迟 | < 500ms | 返回 canonical record，延迟加载 RTB 批准的 result cluster |
| 冷启动 | < 1s | 显示骨架屏 |

### 6.2 客户端缓存

```javascript
// 使用LocalStorage缓存最近10次搜索
const SEARCH_CACHE_KEY = 'zhensuo_search_cache';

function getCachedSearchResponse(query) {
  const cache = JSON.parse(localStorage.getItem(SEARCH_CACHE_KEY) || '{}');
  return cache[normalizeQuery(query)] || null;
}

function setCachedSearchResponse(query, response) {
  const cache = JSON.parse(localStorage.getItem(SEARCH_CACHE_KEY) || '{}');
  cache[normalizeQuery(query)] = response;

  // 保持最多10条缓存
  const keys = Object.keys(cache);
  if (keys.length > 10) {
    delete cache[keys[0]];
  }

  localStorage.setItem(SEARCH_CACHE_KEY, JSON.stringify(cache));
}
```

---

## 七、错误处理

### 7.1 错误码映射

| 协议码 | runtimeCode | 前端展示 |
|--------|-------------|----------|
| `ERR-NO-HIT` | null | "未找到对应记录。可尝试更具体的术语或查看现有模块入口。" |
| `ERR-BLOCKED-CONTEXT` | `RESTRICTED_PROJECTION` | "当前仅形成受限投影，建议补充对象语境。" |
| `ERR-BLOCKED-ENDING` | `STRUCTURE_INCOMPLETE` | "结构未闭合 / 节点响应不足。" |
| `ERR-LEGACY-ROUTE` | null | "你命中的入口属于冻结历史规范，当前结果已重定向到现役真源。" |
| `RATE_LIMIT_EXCEEDED` | null | "搜索频率过高，请稍后再试。" |

### 7.2 防刷机制

```javascript
// 每分钟最多搜索20次
const RATE_LIMIT_WINDOW = 60 * 1000; // 1分钟
const RATE_LIMIT_MAX = 20;

let searchTimestamps = [];

function checkRateLimit() {
  const now = Date.now();
  searchTimestamps = searchTimestamps.filter(t => now - t < RATE_LIMIT_WINDOW);

  if (searchTimestamps.length >= RATE_LIMIT_MAX) {
    throw new Error('RATE_LIMIT_EXCEEDED');
  }

  searchTimestamps.push(now);
}
```

---

## 八、测试用例

### 8.1 单元测试

```javascript
describe('Search Trigger Lexicon', () => {
  test('应匹配"3楼"的所有变体', () => {
    expect(search('3楼').matchedPageId).toBe('CL-ARCH-RSP-PHX-01');
    expect(search('三楼').matchedPageId).toBe('CL-ARCH-RSP-PHX-01');
    expect(search('3F').matchedPageId).toBe('CL-ARCH-RSP-PHX-01');
  });

  test('应在TM层隔离其他层级结果', () => {
    const response = search('凤凰', 'TM');
    expect(response.matchedPageId === null || response.matchedPageId.startsWith('TM-')).toBe(true);
  });

  test('应对未形成稳定投影的软门返回受限预览', () => {
    const response = search('B2专区', 'OA', { fragments: [] });
    expect(response.projectionLevel).toBe('RESTRICTED');
    expect(response.previewText).toContain('████');
  });

  test('应阻止直接搜索B2专区', () => {
    const response = search('B2专区', 'CL', { flags: [] });
    expect(response.matchedPageId).toBeNull();
    expect(response.feedbackCode).toBe('ERR-NO-HIT');
  });
});
```

### 8.2 集成测试场景

| 场景 | 操作步骤 | 预期结果 |
|------|---------|---------|
| 新手引导 | 在SR层搜索"诊所" | 返回SR-WX-CLINIC-01 |
| 碎片收集 | 在FR层搜索"8023" | 返回FR-THD-8023-01和FR-SRH-8023-01 |
| 终局前影 | 在OA层完成执行接口前影后搜索"最终接口" | 返回TM-HUB-01索引投影 |
| 结局C通关后 | 在SA层搜索"TaiYi" | 返回SA-ARCH-GH-01（首次搜索无结果） |

---

## 九、维护指南

### 9.1 新增触发词流程

1. 在SSOT中注册新的Page ID
2. 在本文件的"三级触发词分类体系"中添加词条
3. 更新IA Master Table中的"搜索触发词"字段
4. 在前端搜索组件中添加对应的匹配逻辑
5. 编写单元测试覆盖新词条

### 9.2 废弃触发词处理

当某个页面被移除或重构时：
1. 在本文件中标记该词条为`@deprecated`
2. 保留3个版本周期后再物理删除
3. 添加重定向规则指向新页面（如有）

---

> **文档结束**
> Search Trigger Lexicon & Boundary Specification v1.0
> 最后更新: 2026-04-09
> 下一步：创建 PHX Dual-Channel Mechanism Spec
