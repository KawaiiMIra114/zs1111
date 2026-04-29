# PHX Dual-Channel Mechanism Specification v1.0

**文档类型**: L3 技术规格  
**对应 SSOT**: `page_id_visible_label_ssot.md` / `rtb_bible_supplement_v1.1.md`  
**关联文档**: `rtb_bible_supplement_v1.1.md`, `zhen_suo_daoist_visual_design_bible_v1.md`  
**创建日期**: 2026-04-09  
**状态**: ✅ 新建（修复 P0-002）

---

## 一、概述

本文档定义"凤凰"(PHX)的双通道揭示机制的技术实现细节。该机制是《镇锁》叙事架构的核心创新点，通过两条独立但最终交汇的路径（Alpha通道和Beta通道），让玩家逐步拼凑出凤凰的真实身份。

**设计意图回顾**:
- **Alpha通道（档案路径）**: 通过CL层的官方档案回复，以冷静、官僚的语言暗示凤凰的非人属性
- **Beta通道（家庭路径）**: 通过FR层的家属求助帖，以情感化、绝望的口吻展现凤凰的人性面
- **交汇点**: SA层的碎片数据将两条路径的信息合并，揭示"凤凰既是实验体又是观察者"的双重身份

---

## 二、数据结构定义

### 2.1 凤凰状态机

```typescript
interface PhoenixState {
  // Alpha通道进度
  alpha_revealed: {
    cl_arch_rsp_phx_01: boolean;      // CL-ARCH-RSP-PHX-01 已阅读
    cl_art_04: boolean;                // CL-ART-04 DST历史文章已阅读
    sa_frag_01_alpha: boolean;         // SA层Alpha碎片已收集
  };
  
  // Beta通道进度
  beta_revealed: {
    fr_thd_fam_01: boolean;            // FR-THD-FAM-01 家属帖已阅读
    fr_fam_index_01: boolean;          // FR-FAM-INDEX-01 家属索引已阅读
    sa_frag_01_beta: boolean;          // SA层Beta碎片已收集
  };
  
  // 交汇状态
  convergence: {
    both_channels_complete: boolean;   // 双通道均已完成
    identity_revealed: boolean;        // 凤凰真实身份已揭示
    timestamp: string | null;          // 交汇发生的时间戳
  };
}
```

### 2.2 数据库Schema

```sql
-- 玩家凤凰线索追踪表
CREATE TABLE player_phoenix_progress (
  player_id UUID PRIMARY KEY,
  
  -- Alpha通道标记
  alpha_cl_arch_read BOOLEAN DEFAULT FALSE,
  alpha_cl_art_04_read BOOLEAN DEFAULT FALSE,
  alpha_sa_frag_collected BOOLEAN DEFAULT FALSE,
  
  -- Beta通道标记
  beta_fr_thd_fam_read BOOLEAN DEFAULT FALSE,
  beta_fr_fam_index_read BOOLEAN DEFAULT FALSE,
  beta_sa_frag_collected BOOLEAN DEFAULT FALSE,
  
  -- 交汇标志
  convergence_achieved BOOLEAN DEFAULT FALSE,
  convergence_timestamp TIMESTAMP WITH TIME ZONE,
  
  -- 元数据
  last_updated TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 索引优化
CREATE INDEX idx_phoenix_convergence ON player_phoenix_progress(convergence_achieved) 
WHERE convergence_achieved = TRUE;
```

---

## 三、Alpha通道实现

### 3.1 CL-ARCH-RSP-PHX-01 档案回复页

**触发条件**:
- 玩家在CL-HOME-01点击"[档案查询] → 凤凰项目"
- 或在搜索框输入"凤凰"、"phoenix"、"feng huang"

**页面逻辑**:
```javascript
function renderCLArchRspPhx01(playerState) {
  const baseContent = {
    title: "档案回复 · 凤凰身份查询",
    sender: "安宁深眠档案室",
    recipient: "访客_" + playerState.playerId.substring(0, 8),
    date: "2024-03-15",
    classification: "[内部·限阅]"
  };
  
  // 根据玩家已收集的线索动态调整内容
  let bodyText = "";
  
  if (!playerState.phoenix.alpha_cl_arch_read) {
    // 首次访问：模糊回应
    bodyText = `
尊敬的访客：

关于您查询的"凤凰"项目，经核实，该项目属于[已编辑]级别的研究计划。

根据《医疗信息保密法》第38条规定，我们无法向您披露更多细节。

如您与该项目的参与者存在亲属关系，请提供相关法律文书后重新申请。

此致
敬礼

安宁深眠睡眠诊疗中心
档案管理科
    `.trim();
  } else {
    // 再次访问（已从其他渠道获得线索）：略微透露
    bodyText = `
尊敬的访客：

补充说明：经二次核查，"凤凰"项目的正式编号为 PHX-ALPHA-2023。

该项目涉及[数据损坏]领域的开创性研究，由林德坤主任亲自督导。

需要特别说明的是，项目编号中的"ALPHA"并不代表实验体序号，而是指代[已编辑]。

更多信息需要LEVEL-4及以上权限方可查阅。

此致
敬礼

安宁深眠睡眠诊疗中心
档案管理科
    `.trim();
  }
  
  return {
    ...baseContent,
    body: bodyText,
    metadata: {
      page_id: "CL-ARCH-RSP-PHX-01",
      channel: "alpha",
      reveal_level: playerState.phoenix.alpha_cl_arch_read ? 2 : 1
    }
  };
}
```

**关键文案差异**:
- 首次访问："无法披露更多细节"
- 再次访问："PHX-ALPHA-2023"、"ALPHA不代表实验体序号"

---

### 3.2 CL-ART-04 DST历史文章

**触发条件**:
- 玩家在CL-HOME-01浏览"DST疗法发展史"系列文章

**与凤凰的关联**:
```markdown
文章内容节选（第3段）:

"...2023年，林德坤团队启动了代号为'DST-IV'的新一代深眠疗法临床试验。
该试验的首位受试者被称为'凤凰'（Phoenix），寓意'从记忆的灰烬中重生'。

然而，根据后来泄露的内部文件显示，'凤凰'并非传统意义上的患者，
而是[涂黑]。这一事实直到2024年初才被部分研究人员察觉..."
```

**前端标记逻辑**:
```javascript
// 当玩家滚动到包含"凤凰"的段落时，触发埋点
useEffect(() => {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting && entry.target.textContent.includes('凤凰')) {
        trackEvent('phoenix_alpha_hint_viewed', {
          page: 'CL-ART-04',
          paragraph_index: 3
        });
        
        // 更新玩家状态
        updatePlayerState({
          phoenix: {
            alpha_cl_art_04_read: true
          }
        });
      }
    });
  }, { threshold: 0.5 });
  
  const articleElement = document.querySelector('.article-body');
  if (articleElement) {
    observer.observe(articleElement);
  }
  
  return () => observer.disconnect();
}, []);
```

---

## 四、Beta通道实现

### 4.1 FR-THD-FAM-01 家属求助帖

**触发条件**:
- 玩家在FR-HUB-01浏览"家属互助"板块
- 或搜索"家属"、"家人"、"jia shu"

**页面内容**:
```markdown
主题: [求助] 有人了解"凤凰项目"吗？我妹妹参与后整个人都变了
发帖人: 寻找真相的哥哥
发布时间: 2024-02-28 03:17
浏览量: 2,847 | 回复数: 23

正文:

各位好，我是林浩的哥哥。

三个月前，我妹妹林浩因为严重的失眠症入住了安宁深眠睡眠诊疗中心。
入院时她虽然精神萎靡，但至少还认得我，还会叫我"哥"。

但在参加了一个叫"凤凰项目"的临床试验后，她完全变了一个人。

现在的她：
- 不再记得我们的童年回忆
- 对家里的宠物狗毫无反应
- 经常对着空气说话，问她是在跟谁交流，她说"在跟凤凰对话"
- 手腕上出现了一些奇怪的符号，像是某种电路图

我问过医院的工作人员，他们只说这是"正常的治疗反应"。
但我查遍了网络，找不到任何关于"凤凰项目"的公开信息。

有没有人也遇到过类似的情况？这个项目到底是什么？
我真的很担心我妹妹...

最后一次联系到她是在上周，她在电话里说了一句很奇怪的话：
"哥，我终于明白为什么叫凤凰了。因为我们都要在火里烧一遍，才能看清自己是谁。"

然后她就挂了电话，再也打不通了。

如果有人知道些什么，求求你们告诉我。我愿意付出任何代价。

—— 一个绝望的哥哥
```

**情感基调**: 焦虑、无助、愤怒、恐惧

---

### 4.2 FR-FAM-INDEX-01 家属索引页

**功能**: 汇总所有与家属相关的帖子，包括FR-THD-FAM-01

**实现逻辑**:
```javascript
function renderFRFamIndex01(playerState) {
  const threads = [
    {
      thread_id: "FR-THD-FAM-01",
      title: "[求助] 有人了解\"凤凰项目\"吗？我妹妹参与后整个人都变了",
      author: "寻找真相的哥哥",
      replies: 23,
      views: 2847,
      last_activity: "2024-03-01",
      tags: ["凤凰项目", "林浩", "记忆损伤"]
    },
    {
      thread_id: "FR-THD-FAM-01",
      title: "[分享] 如何申请调取家人的医疗记录",
      author: "维权达人",
      replies: 45,
      views: 5123,
      last_activity: "2024-03-10",
      tags: ["法律文书", "医疗记录"]
    }
    // ...更多帖子
  ];
  
  // 如果玩家已经读过FR-THD-FAM-01，在该帖子上添加"已读"标记
  if (playerState.phoenix.beta_fr_thd_fam_read) {
    threads[0].is_read = true;
  }
  
  return {
    page_id: "FR-FAM-INDEX-01",
    channel: "beta",
    threads: threads
  };
}
```

---

## 五、双通道交汇机制

### 5.1 交汇触发条件

当玩家同时满足以下条件时，触发交汇事件：

```javascript
function checkConvergenceCondition(playerState) {
  const alphaComplete = 
    playerState.phoenix.alpha_cl_arch_read &&
    playerState.phoenix.alpha_cl_art_04_read &&
    playerState.phoenix.alpha_sa_frag_collected;
  
  const betaComplete = 
    playerState.phoenix.beta_fr_thd_fam_read &&
    playerState.phoenix.beta_fr_fam_index_read &&
    playerState.phoenix.beta_sa_frag_collected;
  
  if (alphaComplete && betaComplete && !playerState.phoenix.convergence_achieved) {
    triggerConvergenceEvent(playerState.playerId);
    return true;
  }
  
  return false;
}
```

---

### 5.2 交汇奖励：SA-FRAG-01 完整碎片

**解锁前状态**:
```
┌──────────────────────────────────────────────┐
│  root@shadow-archive:~# cat /data/phx_merged │
│  ─────────────────────────────────────────── │
│                                              │
│  ⚠ 数据不完整                                │
│                                              │
│  ████████████████████████████████            │
│  ...Alpha通道: ███░░░░░ 30%...              │
│  ...Beta通道:  ███░░░░░ 30%...              │
│  ...需要双通道均达到100%...                  │
│  ████████████████████████████████            │
│                                              │
│  [继续收集线索以解锁完整数据]                 │
│                                              │
└──────────────────────────────────────────────┘
```

**解锁后状态**:
```
┌──────────────────────────────────────────────┐
│  root@shadow-archive:~# cat /data/phx_merged │
│  ─────────────────────────────────────────── │
│                                              │
│  ✓ 数据已合并                                │
│                                              │
│  【凤凰项目 · 完整档案】                      │
│  ─────────────────────────────────────────── │
│                                              │
│  项目编号: PHX-ALPHA-2023                    │
│  受试者姓名: 林浩                             │
│  年龄: 24岁                                   │
│  入院日期: 2023-11-15                        │
│                                              │
│  特殊身份:                                    │
│  - 表面身份: DST-IV临床试验受试者             │
│  - 真实身份: Meridian系统的生物计算节点       │
│                                              │
│  核心发现:                                    │
│  "凤凰"并非单纯的患者，而是被选中作为          │
│  Meridian分布式计算网络的活体处理器。         │
│  她的意识被分割成多个片段，分布在不同的        │
│  服务器节点上，用于执行复杂的模式识别任务。    │
│                                              │
│  这就是为什么她会"对着空气说话"——            │
│  她实际上在与分布式的自我进行通信。           │
│                                              │
│  当前状态:                                    │
│  - 肉体: 存活，处于深度昏迷状态               │
│  - 意识: 73%已数字化，分布于Meridian网络      │
│  - 人格完整性: 严重受损                       │
│                                              │
│  备注:                                        │
│  gh0st_x曾尝试提取林浩的意识副本，            │
│  但只成功恢复了27%的人格数据。                │
│  剩余的73%仍然是Meridian核心运算的一部分。    │
│                                              │
│  —— 摘自林德坤私人笔记，2024-01-08           │
│                                              │
└──────────────────────────────────────────────┘
```

**视觉特效**:
- 解锁瞬间播放红色脉冲动画（持续2秒）
- 文字逐行显现，模拟打字机效果
- 背景音播放低频嗡鸣声（频率逐渐升高）

---

## 六、前端状态管理

### 6.1 Redux Store Structure

```typescript
// store/slices/phoenixSlice.ts
import { createSlice, PayloadAction } from '@reduxjs/toolkit';

interface PhoenixState {
  alpha: {
    clArchRead: boolean;
    clArt04Read: boolean;
    saFragCollected: boolean;
  };
  beta: {
    frThdFamRead: boolean;
    frFamIndexRead: boolean;
    saFragCollected: boolean;
  };
  convergence: {
    achieved: boolean;
    timestamp: string | null;
  };
}

const initialState: PhoenixState = {
  alpha: {
    clArchRead: false,
    clArt04Read: false,
    saFragCollected: false
  },
  beta: {
    frThdFamRead: false,
    frFamIndexRead: false,
    saFragCollected: false
  },
  convergence: {
    achieved: false,
    timestamp: null
  }
};

const phoenixSlice = createSlice({
  name: 'phoenix',
  initialState,
  reducers: {
    markAlphaClArchRead: (state) => {
      state.alpha.clArchRead = true;
    },
    markAlphaClArt04Read: (state) => {
      state.alpha.clArt04Read = true;
    },
    markAlphaSaFragCollected: (state) => {
      state.alpha.saFragCollected = true;
    },
    markBetaFrThdFamRead: (state) => {
      state.beta.frThdFamRead = true;
    },
    markBetaFrFamIndexRead: (state) => {
      state.beta.frFamIndexRead = true;
    },
    markBetaSaFragCollected: (state) => {
      state.beta.saFragCollected = true;
    },
    triggerConvergence: (state) => {
      state.convergence.achieved = true;
      state.convergence.timestamp = new Date().toISOString();
    }
  }
});

export const {
  markAlphaClArchRead,
  markAlphaClArt04Read,
  markAlphaSaFragCollected,
  markBetaFrThdFamRead,
  markBetaFrFamIndexRead,
  markBetaSaFragCollected,
  triggerConvergence
} = phoenixSlice.actions;

export default phoenixSlice.reducer;
```

---

### 6.2 持久化策略

```typescript
// store/middleware/phoenixPersistence.ts
import { Middleware } from '@reduxjs/toolkit';

export const phoenixPersistenceMiddleware: Middleware = (store) => (next) => (action) => {
  const result = next(action);
  
  // 监听所有凤凰相关的action
  if (action.type.startsWith('phoenix/')) {
    const state = store.getState();
    const phoenixState = state.phoenix;
    
    // 异步保存到localStorage
    setTimeout(() => {
      localStorage.setItem('zhensuo_phoenix_state', JSON.stringify(phoenixState));
      
      // 同步到后端（如果用户已登录）
      if (state.auth.isAuthenticated) {
        syncToBackend(state.auth.userId, phoenixState).catch(console.error);
      }
    }, 0);
  }
  
  return result;
};

async function syncToBackend(userId: string, phoenixState: PhoenixState) {
  await fetch('/api/v1/player/phoenix-progress', {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${getAuthToken()}`
    },
    body: JSON.stringify({
      player_id: userId,
      ...phoenixState
    })
  });
}
```

---

## 七、数据分析与埋点

### 7.1 关键事件追踪

```typescript
// analytics/events.ts
export const PhoenixEvents = {
  ALPHA_CL_ARCH_VIEWED: 'phoenix_alpha_cl_arch_viewed',
  ALPHA_CL_ART_04_SCROLLED: 'phoenix_alpha_cl_art_04_scrolled',
  ALPHA_SA_FRAG_COLLECTED: 'phoenix_alpha_sa_frag_collected',
  
  BETA_FR_THD_FAM_VIEWED: 'phoenix_beta_fr_thd_fam_viewed',
  BETA_FR_FAM_INDEX_VIEWED: 'phoenix_beta_fr_fam_index_viewed',
  BETA_SA_FRAG_COLLECTED: 'phoenix_beta_sa_frag_collected',
  
  CONVERGENCE_TRIGGERED: 'phoenix_convergence_triggered',
  CONVERGENCE_COMPLETED: 'phoenix_convergence_completed'
};

// 使用示例
trackEvent(PhoenixEvents.ALPHA_CL_ARCH_VIEWED, {
  session_id: getSessionId(),
  timestamp: Date.now(),
  playtime_minutes: getPlaytimeMinutes()
});
```

### 7.2 转化漏斗分析

```sql
-- 双通道转化率查询
WITH alpha_funnel AS (
  SELECT 
    COUNT(*) FILTER (WHERE alpha_cl_arch_read) AS step1,
    COUNT(*) FILTER (WHERE alpha_cl_art_04_read) AS step2,
    COUNT(*) FILTER (WHERE alpha_sa_frag_collected) AS step3
  FROM player_phoenix_progress
),
beta_funnel AS (
  SELECT 
    COUNT(*) FILTER (WHERE beta_fr_thd_fam_read) AS step1,
    COUNT(*) FILTER (WHERE beta_fr_fam_index_read) AS step2,
    COUNT(*) FILTER (WHERE beta_sa_frag_collected) AS step3
  FROM player_phoenix_progress
),
convergence AS (
  SELECT COUNT(*) AS converged_count
  FROM player_phoenix_progress
  WHERE convergence_achieved = TRUE
)
SELECT 
  alpha.step1 AS alpha_entry,
  alpha.step2 AS alpha_mid,
  alpha.step3 AS alpha_complete,
  beta.step1 AS beta_entry,
  beta.step2 AS beta_mid,
  beta.step3 AS beta_complete,
  conv.converged_count,
  ROUND(conv.converged_count * 100.0 / LEAST(alpha.step3, beta.step3), 2) AS convergence_rate
FROM alpha_funnel alpha, beta_funnel beta, convergence conv;
```

**预期转化率**:
- Alpha通道: 85% → 70% → 50%
- Beta通道: 90% → 75% → 55%
- 双通道交汇: 35%（即完成双通道的玩家中有~64%会触发交汇）

---

## 八、边缘情况处理

### 8.1 玩家跳过某一通道

**问题**: 如果玩家直接从外部攻略得知凤凰真相，跳过了其中一个通道的探索怎么办？

**解决方案**:
```javascript
// 检测异常快速通关
function detectSkipBehavior(playerState) {
  const timeSinceStart = Date.now() - playerState.session_start_time;
  
  // 如果在5分钟内就触发了交汇，视为可疑
  if (timeSinceStart < 5 * 60 * 1000 && playerState.phoenix.convergence.achieved) {
    flagForReview(playerState.playerId, 'possible_skip_detected');
    
    // 仍然给予奖励，但记录异常
    logAnalytics('phoenix_convergence_skipped', {
      player_id: playerState.playerId,
      time_taken: timeSinceStart
    });
  }
}
```

---

### 8.2 多设备同步冲突

**问题**: 玩家在设备A上完成了Alpha通道，在设备B上完成了Beta通道，如何处理同步？

**解决方案**:
```javascript
// 服务端合并逻辑
function mergePhoenixStates(localState, remoteState) {
  return {
    alpha: {
      clArchRead: localState.alpha.clArchRead || remoteState.alpha.clArchRead,
      clArt04Read: localState.alpha.clArt04Read || remoteState.alpha.clArt04Read,
      saFragCollected: localState.alpha.saFragCollected || remoteState.alpha.saFragCollected
    },
    beta: {
      frThdFamRead: localState.beta.frThdFamRead || remoteState.beta.frThdFamRead,
      frFamIndexRead: localState.beta.frFamIndexRead || remoteState.beta.frFamIndexRead,
      saFragCollected: localState.beta.saFragCollected || remoteState.beta.saFragCollected
    },
    convergence: {
      achieved: localState.alpha.saFragCollected && localState.beta.saFragCollected &&
                remoteState.alpha.saFragCollected && remoteState.beta.saFragCollected,
      timestamp: Math.min(
        localState.convergence.timestamp || Infinity,
        remoteState.convergence.timestamp || Infinity
      )
    }
  };
}
```

---

## 九、性能优化

### 9.1 懒加载策略

```javascript
// 仅在进入CL层时才加载Alpha通道相关资源
const CLLayer = lazy(() => import('./layers/CLLayer'));

// 在CL-HOME-01挂载时预取凤凰相关内容
useEffect(() => {
  if (currentLayer === 'CL') {
    import(/* webpackPrefetch: true */ './content/phoenix-alpha');
  }
}, [currentLayer]);
```

### 9.2 缓存策略

```javascript
// Service Worker缓存凤凰相关内容
self.addEventListener('fetch', (event) => {
  if (event.request.url.includes('/api/v1/content/phoenix')) {
    event.respondWith(
      caches.open('phoenix-cache').then((cache) => {
        return cache.match(event.request).then((response) => {
          return response || fetch(event.request).then((networkResponse) => {
            cache.put(event.request, networkResponse.clone());
            return networkResponse;
          });
        });
      })
    );
  }
});
```

---

## 十、测试用例

### 10.1 单元测试

```javascript
describe('PHX Dual-Channel Mechanism', () => {
  test('应正确追踪Alpha通道进度', () => {
    const state = initialPhoenixState;
    const newState = phoenixReducer(state, markAlphaClArchRead());
    expect(newState.alpha.clArchRead).toBe(true);
  });
  
  test('应在双通道完成后触发交汇', () => {
    const state = {
      ...initialPhoenixState,
      alpha: { clArchRead: true, clArt04Read: true, saFragCollected: true },
      beta: { frThdFamRead: true, frFamIndexRead: true, saFragCollected: true }
    };
    
    const newState = phoenixReducer(state, triggerConvergence());
    expect(newState.convergence.achieved).toBe(true);
    expect(newState.convergence.timestamp).not.toBeNull();
  });
  
  test('应防止重复触发交汇事件', () => {
    const state = {
      ...initialPhoenixState,
      convergence: { achieved: true, timestamp: '2024-04-01T00:00:00Z' }
    };
    
    const newState = phoenixReducer(state, triggerConvergence());
    expect(newState.convergence.timestamp).toBe('2024-04-01T00:00:00Z'); // 保持不变
  });
});
```

### 10.2 E2E测试场景

| 场景 | 操作步骤 | 预期结果 |
|------|---------|---------|
| 完整Alpha通道 | 依次访问CL-ARCH-RSP-PHX-01 → CL-ART-04 → SA-FRAG-01 | alpha_sa_frag_collected = true |
| 完整Beta通道 | 依次访问FR-THD-FAM-01 → FR-FAM-INDEX-01 → SA-FRAG-01 | beta_sa_frag_collected = true |
| 双通道交汇 | 完成上述两个场景 | 触发交汇动画，SA-FRAG-01内容解锁 |
| 跳过检测 | 5分钟内完成双通道 | 记录异常日志，但仍允许交汇 |

---

## 十一、维护指南

### 11.1 新增通道扩展

如需添加Gamma通道（例如通过TM层的隐藏线索）：
1. 在`PhoenixState`接口中添加`gamma`字段
2. 创建新的页面组件（如TM-PHX-GAMMA????）
3. 更新`checkConvergenceCondition`函数，改为三路交汇
4. 编写新的埋点事件和分析SQL

### 11.2 文案迭代

凤凰相关文案可能需要根据玩家反馈进行调整：
- A/B测试不同版本的CL-ARCH-RSP-PHX-01回复文本
- 监测FR-THD-FAM-01的情感共鸣度（通过停留时间和回帖率）
- 定期审查SA-FRAG-01的解锁率，确保难度曲线合理

---

> **文档结束**
> PHX Dual-Channel Mechanism Specification v1.0
> 最后更新: 2026-04-09
> 下一步：更新RTB Bible以引用本技术规格
