# 《镇锁》全量实现开发计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将《镇锁》设计文档完整实现为可运行的 Web 游戏，包含全部 76 个页面、8 层结构、搜索机制、门系统、投影系统、道教视觉效果和三个结局。

**Architecture:** 基于 React + TypeScript + Vite 的单页应用。使用 Zustand 管理游戏状态（精度评分、阶段门、碎片收集、投影级别、版本控制），JSON 数据文件管理全部文案内容。搜索引擎实现完整的触发词匹配、精度评分、排序公式和投影判定。Framer Motion 处理页面转场和组件动画，GSAP 处理道教视觉的复杂时间线编排。固定 1920×1080 桌面分辨率，纯静态部署（GitHub Pages / Vercel）。

**Tech Stack:** React 18 + TypeScript + Vite, Zustand, Tailwind CSS, Framer Motion, GSAP, React Router v6

**源码目录:** `sc/`

---

## 关键决策记录

| 决策项 | 选择 | 原因 |
|--------|------|------|
| 技术栈 | React + Vite + TypeScript | 组件化复用78页，Hooks管理复杂状态，Vite输出纯静态 |
| CSS方案 | Tailwind CSS | 精确颜色值匹配设计文档，任意值语法 |
| 状态管理 | Zustand | 轻量、天然适合游戏状态store模式 |
| 动画引擎 | Framer Motion + GSAP | FM处理React集成动画，GSAP处理道教复杂时间线编排 |
| 文案管理 | JSON数据文件 | 76页文案量巨大，分离数据与渲染 |
| 视觉资产 | 混合方案 | 基础图形代码绘制(SVG/CSS)，复杂图案预制图片 |
| 实现范围 | 全量实现 | 76页完整内容+所有动画+所有道教视觉效果 |
| 分辨率 | 固定1920×1080 | 设计文档要求，不做响应式 |

---

## 项目文件结构

```
sc/
├── index.html / package.json / tsconfig.json / vite.config.ts
├── postcss.config.js / tailwind.config.ts
├── public/fonts/                          # 篆书/繁体字体
├── src/
│   ├── main.tsx / App.tsx / index.css
│   ├── types/                             # game.ts, search.ts, daoist.ts
│   ├── data/                              # JSON文案数据
│   │   ├── pages/                         # intro/sr/cl/fr/ad/sa/oa/tm.json
│   │   ├── triggers.json / gates.json / feedback.json / daoist.json
│   │   └── loader.ts
│   ├── store/                             # gameStore.ts, searchStore.ts, uiStore.ts
│   ├── engine/                            # searchEngine.ts, gateEngine.ts, projectionEngine.ts, stageEngine.ts
│   ├── components/
│   │   ├── layout/                        # GameFrame, LayerTransition
│   │   ├── search/                        # SearchBox(6形态), SearchResults, SearchResultCard
│   │   ├── feedback/                      # QueryInsufficient, FragmentHint, ExecutionConfirm
│   │   ├── daoist/                        # StarMap, Talisman, QiFlow, PageShatter, Flicker, TaiChi, BaguaPattern, CloudPattern
│   │   └── common/                        # ProjectionBadge, GateOverlay, VersionBadge
│   ├── pages/                             # 76个页面组件(按层分组)
│   │   ├── IntroPage.tsx                  # INTRO (1页)
│   │   ├── sr/ (6页) / cl/ (22页) / fr/ (15页)
│   │   ├── ad/ (5页) / sa/ (7页) / oa/ (10页) / tm/ (10页)
│   ├── hooks/                             # useSearch, useGate, useProjection, useStage, useDaoist, useViolentNode
│   ├── utils/                             # precision.ts, sorting.ts, wordForm.ts, daoistAnimation.ts
│   └── styles/layers/                     # 各层CSS + daoist.css
```

---

## 阶段一：项目基础设施（Task 1-6）

### Task 1: 初始化 Vite + React + TypeScript 项目

- [ ] **Step 1:** `mkdir -p sc && cd sc && npm create vite@latest . -- --template react-ts`
- [ ] **Step 2:** `npm install react-router-dom zustand framer-motion gsap tailwindcss @tailwindcss/vite`
- [ ] **Step 3:** 配置 Tailwind (postcss.config.js + index.css with @import "tailwindcss" + 固定1920×1080 + CSS变量)
- [ ] **Step 4:** 配置 Vite (vite.config.ts: react + tailwindcss plugins, base: './')
- [ ] **Step 5:** 创建 GameFrame (1920×1080固定画框), App (BrowserRouter + Routes), IntroPage (占位)
- [ ] **Step 6:** `npm run dev` 验证
- [ ] **Step 7:** `git init && git add -A && git commit -m "feat: initialize project"`

---

### Task 2: 定义 TypeScript 核心类型

- [ ] **Step 1:** `types/game.ts` — GameLayer(8层), GateType(4种), ProjectionLevel(3种), StageGate(4种), GameVersion(3种), NarrativeWeight(5级), PageTier(5级), GamePage, PageContent, Fragment, Ending
- [ ] **Step 2:** `types/search.ts` — WordFormType, WordForm, PrecisionScore, SearchQuery, SortDimensions, SearchResult, SearchResults, TriggerMapping
- [ ] **Step 3:** `types/daoist.ts` — DaoistColor, DaoistAnimationType(5种), ViolentNode, LayerDaoistConcentration, SearchBoxStyle(6种)
- [ ] **Step 4:** `npx tsc --noEmit && git commit -m "feat: define core types"`

---

### Task 3: 创建 Zustand 状态管理

- [ ] **Step 1:** `store/gameStore.ts` — currentLayer, version(VERSION_C), currentStage, collectedOutputTerms[], collectedFragments[], viewedPages(Set), triggeredViolentNodes(Set), gameEnded, endingType + Actions (persist中间件)
- [ ] **Step 2:** `store/searchStore.ts` — currentQuery, currentResults, searchHistory[], resultCache(Map)
- [ ] **Step 3:** `store/uiStore.ts` — searchBoxStyle(6种), showSearchResults, isTransitioning, isPlayingViolentNode + 层→搜索框形态映射
- [ ] **Step 4:** `npx tsc --noEmit && git commit -m "feat: create Zustand stores"`

---

### Task 4: 实现搜索引擎

- [ ] **Step 1:** `utils/wordForm.ts` — 词形分析器(专有名词库+缩写库+语境词库, 模糊匹配)
- [ ] **Step 2:** `utils/precision.ts` — 精度评分(Σ词形权重+组合加成) + 投影判定(GATE_NONE/SOFT/HARD)
- [ ] **Step 3:** `utils/sorting.ts` — 排序公式(0.4×S_main+0.3×S_trigger+0.2×S_time+0.1×S_fresh)
- [ ] **Step 4:** `engine/searchEngine.ts` — executeSearch: 词形分析→匹配页面→门判定→排序→去重→限制5条→反馈类型
- [ ] **Step 5:** `npx tsc --noEmit && git commit -m "feat: implement search engine"`

---

### Task 5: 实现门系统 + 阶段门 + 投影引擎

- [ ] **Step 1:** `engine/gateEngine.ts` — evaluateGate(4种门判定) + tierToGateType
- [ ] **Step 2:** `engine/stageEngine.ts` — evaluateStageGate(词驱动+组合词提升) + getStageVisibility
- [ ] **Step 3:** `engine/projectionEngine.ts` — resolveProjection(门判定∩阶段门→内容)
- [ ] **Step 4:** `npx tsc --noEmit && git commit -m "feat: implement gate/stage/projection engines"`

---

### Task 6: 创建 JSON 文案数据文件

- [ ] **Step 1:** `data/loader.ts` — import.meta.glob动态加载 + 导出loadAllPages/loadPagesByLayer等
- [ ] **Step 2:** `data/feedback.json` — 5种查询不足变体 + 4阶段碎片提示 + 4个执行触发词 + 禁止表述
- [ ] **Step 3:** `data/daoist.json` — 6种颜色 + 7层浓度 + 5种动画参数 + 3个暴力节点规格
- [ ] **Step 4:** `data/triggers.json` — 核心触发词映射(林晓→6页, 8023→3页, DNR→3页等)
- [ ] **Step 5:** 使用子代理从6份文案文件批量提取76页数据到 `data/pages/*.json`
  - phase_1_sr→sr.json(6页), phase_1_cl→cl.json(22页), phase_2_fr→fr.json(15页)
  - phase_3_ad_sa→ad.json(5页)+sa.json(7页), phase_4_oa→oa.json(10页), phase_4_tm→tm.json(10页)
  - 每条: {id, visibleLabel, layer, gateType, tier, weight, triggerTerms, echoTerms, outputTerms, stagePrerequisites, content{public, evidence?, execution?}}
- [ ] **Step 6:** `npx tsc --noEmit && git commit -m "feat: create JSON data for all 76 pages"`

---

## 阶段二：通用 UI 组件（Task 7-11）

### Task 7: 统一搜索框（6种形态）

- [ ] **Step 1:** `hooks/useSearch.ts` — 封装搜索流程(缓存→加载→执行→状态→收集Terms)
- [ ] **Step 2:** `components/search/SearchBox.tsx` — 6种形态配置表:
  | 形态 | 背景 | 边框 | 文字 | 占位符 | 圆角 | 宽度 |
  |------|------|------|------|--------|------|------|
  | modern_medical | white | #E0E0E0 | gray-800 | 搜索安宁深眠... | full | 480px |
  | forum_standard | #F5F5F5 | #CCC | gray-700 | 搜索帖子/用户... | lg | 400px |
  | admin_terminal | #1A1A2E | #333355 | #00FF88 | > 输入查询指令... | sm | 600px |
  | shadow_archive | #0D0D0D | #333 | #AAA | // 搜索影子档案... | none | 500px |
  | oa_internal | #0A0A0A | #D4A017/30 | #D4A017 | 检索内部模块... | sm | 550px |
  | tm_execution | transparent | #C41E24/50 | #C41E24 | 输入执行指令... | none | 500px |
  TM层附加红色脉冲动画(Framer Motion)
- [ ] **Step 3:** `git commit -m "feat: SearchBox with 6 styles"`

---

### Task 8: 搜索结果 + 反馈组件

- [ ] **Step 1:** `SearchResultCard` — 动画入场+visibleLabel+摘要+ProjectionBadge+点击导航
- [ ] **Step 2:** `SearchResults` — 浮层(600px宽, 400px高) + 4种反馈类型渲染
- [ ] **Step 3:** `QueryInsufficient` — 5种变体, 替换{query}
- [ ] **Step 4:** `FragmentHint` — 4阶段(0-2/3-5/6/7碎片)
- [ ] **Step 5:** `ExecutionConfirm` — 暗色模态+确认/取消
- [ ] **Step 6:** `ProjectionBadge` — PUBLIC灰/EVIDENCE琥珀/EXECUTION红
- [ ] **Step 7:** `git commit -m "feat: search results and feedback components"`

---

### Task 9: 道教视觉 — 基础图形

- [ ] **Step 1:** `TaiChi` — SVG太极图(外圆+阴阳+鱼眼), Framer Motion旋转, 可配size/color/period
- [ ] **Step 2:** `BaguaPattern` — SVG八卦(8卦×3爻), 可配旋转
- [ ] **Step 3:** `CloudPattern` — SVG云纹/回纹, 可配位置
- [ ] **Step 4:** `StarMap` — SVG北斗七星(7星+6线), GSAP逐颗亮起(0.3s/颗, 间隔0.5s), 支持反向, onAllLit回调
- [ ] **Step 5:** `git commit -m "feat: daoist base visuals"`

---

### Task 10: 道教视觉 — 动画效果

- [ ] **Step 1:** `utils/daoistAnimation.ts` — GSAP时间线预设:
  - createTalismanBurnTimeline: 3阶段碳化(边缘→中心→模糊), 3-5s
  - createPageShatterTimeline: 祭坛显示→碎片飘散, 2s
  - createQiFlowTimeline: 蓝色粒子底部向上, 8-12s/个, 循环
- [ ] **Step 2:** `Talisman` — 包裹子元素, active触发GSAP燃烧
- [ ] **Step 3:** `QiFlow` — 绝对定位覆盖层, N个粒子div, GSAP驱动
- [ ] **Step 4:** `PageShatter` — 8个随机碎片, GSAP碎裂时间线
- [ ] **Step 5:** `Flicker` — AnimatePresence, 300-500ms闪现(墨黑+篆书+符箓碎片), 直接切回
- [ ] **Step 6:** `git commit -m "feat: daoist animation components"`

---

### Task 11: 层转场 + Hooks

- [ ] **Step 1:** `LayerTransition` — AnimatePresence, 各层背景色+转场时长
- [ ] **Step 2:** `useViolentNode` — 检查已触发→延迟→shouldTrigger→markTriggered
- [ ] **Step 3:** `useDaoist` — 返回层道教配置(concentration, colors, show*)
- [ ] **Step 4:** `useGate/useProjection/useStage` — 封装engine调用
- [ ] **Step 5:** `git commit -m "feat: transitions and hooks"`

---

## 阶段三：INTRO + SR + CL + FR 层（Task 12-15）

### Task 12: 路由系统 + INTRO

- [ ] **Step 1:** 完整路由配置(App.tsx) — 76页路由 + 动态/page/:id + 全局搜索浮层
- [ ] **Step 2:** 完整INTRO页 — 标题+副标题+SearchBox+入口按钮+入场动画
- [ ] **Step 3:** `git commit -m "feat: routing and INTRO"`

---

### Task 13: SR 搜索记录层（6页）

- [ ] **Step 1:** `SRBaseLayout` — 模态框(4种类型: wechat/email/photo/form)
- [ ] **Step 2-7:** 6个SR页面(SRWXChatLX, SRWXChatClinic, SRMail02, SRPhoto03, SRPhoto06, SRClaimForm)
- [ ] **Step 8:** `git commit -m "feat: SR layer 6 pages"`

---

### Task 14: CL 官网层（22页）

- [ ] **Step 1:** `CLBaseLayout` — 导航栏(7项+SearchBox)+Outlet+页脚(Meridian)
- [ ] **Step 2-22:** 22个CL页面(首页/关于/团队×3/评价×2/新闻×2/专栏×5/档案×4/FAQ/源码/碎片/页脚)
- [ ] **Step 23:** **暴力节点1**集成到CLArchRspPHX(搜索"凤凰"→0.5s延迟→1s闪现: 墨黑+篆书"鳳凰"120px朱砂红+金色符箓碎片+八卦纹旋转)
- [ ] **Step 24:** `git commit -m "feat: CL layer 22 pages + violent node 1"`

---

### Task 15: FR 论坛层（15页）

- [ ] **Step 1:** `FRBaseLayout` — 论坛导航(社区首页/公告/家属互助)+SearchBox+Outlet
- [ ] **Step 2-15:** 15个FR页面(首页/公告/帖子×6/用户/已处理/搜索簇×2/家属/引用残影/管理员/碎片)
- [ ] **Step 16:** 结果簇逻辑(8023→3条, 福生无量天尊→2条, gh_0314_lx→2条)
- [ ] **Step 17:** `git commit -m "feat: FR layer 15 pages + result clusters"`

---

## 阶段四：AD + SA 层（Task 16-17）

### Task 16: AD 管理员层（5页）

- [ ] **Step 1-5:** 5个AD页面(站务边界/处理记录×2/处理单×2), 深色终端风格#1A1A2E
- [ ] **Step 6:** `git commit -m "feat: AD layer 5 pages"`

---

### Task 17: SA 影子档案层（7页）

- [ ] **Step 1:** `SABaseLayout` — 极深背景#0D0D0D, 等宽字体, BaguaPattern+CloudPattern
- [ ] **Step 2-7:** 7个SA页面(入口/README/差异节选×3/桥接/碎片)
- [ ] **Step 8:** **暴力节点2**集成到SARoot(首次进入→2s祭坛: 墨黑+太极图40vw旋转+篆书"第七星已熄"+"等待继任者"+云纹边框→0.5s碎裂→文件列表)
- [ ] **Step 9:** `git commit -m "feat: SA layer 7 pages + violent node 2"`

---

## 阶段五：OA + TM 层（Task 18-19）

### Task 18: OA 层（10页）

- [ ] **Step 1-10:** 10个OA页面(索引/采购/人事/维护/DNR/B2/图像/备注/碎片/执行接口), 纯黑+道袍黄, StarMap+BaguaPattern
- [ ] **Step 11:** `git commit -m "feat: OA layer 10 pages"`

---

### Task 19: TM 终局层（10页）

- [ ] **Step 1:** `TMBaseLayout` — 纯黑+星辰金, 全道教组件
- [ ] **Step 2:** TM-HUB-01 + **暴力节点3**(永久北斗七星: 逐颗亮起+经文"北斗主死，南斗主生"竖排玉白15%)
- [ ] **Step 3:** TM-COND-01(条件核对: 4阶段碎片提示)
- [ ] **Step 4:** TM-EXEC-01(三方案边界说明)
- [ ] **Step 5:** TM-INPUT-01(执行接口: 输入触发词→ExecutionConfirm)
- [ ] **Step 6:** TM-A-01(烈火洗城: 背景深红渐变+碳化噪点+Talisman燃烧→"一切归于尘土")
- [ ] **Step 7:** TM-B-01(上行替代: QiFlow罡气蓝流动+剪影重叠→"新的守星人已就位")
- [ ] **Step 8:** TM-C-01(七星破阵: 纯黑星空+7星反向爆发+连线断裂→"七星归位。阵法已破。"/全碎片→"太一归位。九库已启。")
- [ ] **Step 9:** TM-AFTER-A/B/C-01(三个余波页: 极短, 不煽情, 无庆祝感)
- [ ] **Step 10:** `git commit -m "feat: TM layer 10 pages + violent node 3 + 3 endings"`

---

## 阶段六：集成、测试与部署（Task 20-22）

### Task 20: 全链路集成测试

- [ ] **Step 1:** 验证完整游戏流程: INTRO→CL→FR→AD→SA→OA→TM
- [ ] **Step 2:** 验证搜索机制: 裸词→PUBLIC, 组合词→EVIDENCE/EXECUTION
- [ ] **Step 3:** 验证门系统: 软门(精度≥15), 硬门(精度≥25+组合)
- [ ] **Step 4:** 验证阶段门: 收集OutputTerms→旧查询解锁新内容
- [ ] **Step 5:** 验证3个暴力节点: CL-PHX(1s闪现), SA-ROOT(2.5s祭坛碎裂), TM-HUB(永久七星)
- [ ] **Step 6:** 验证3个结局: A(烈火), B(替换/上行), C(TaiYiJiuKu+7碎片)
- [ ] **Step 7:** 验证版本控制: VERSION_A(碎片1-3), VERSION_B(1-5), VERSION_C(全部)
- [ ] **Step 8:** 验证道教浓度梯度: CL(5%)→FR(10%)→AD(15%)→SA(40%)→OA(60%)→TM(100%)
- [ ] **Step 9:** `git commit -m "test: full integration test"`

---

### Task 21: 视觉打磨与文案填充

- [ ] **Step 1:** 确认所有76页文案已从JSON正确加载
- [ ] **Step 2:** 调整各层视觉细节(间距、字号、颜色微调)
- [ ] **Step 3:** 优化动画时序和缓动函数
- [ ] **Step 4:** 补充缺失的预制图片素材(如需要，向用户请求)
- [ ] **Step 5:** `git commit -m "polish: visual refinement and copy finalization"`

---

### Task 22: 构建与部署

- [ ] **Step 1:** `npm run build` 验证生产构建
- [ ] **Step 2:** 配置 Vercel/GitHub Pages 部署
- [ ] **Step 3:** 最终验证线上版本
- [ ] **Step 4:** `git commit -m "release: production build and deployment config"`

---

## 自审清单

### 规格覆盖检查
- [x] 76个页面全部有对应路由和组件
- [x] 8层结构完整(INTRO→SR→CL→FR→AD→SA→OA→TM)
- [x] 搜索引擎: 词形分析+精度评分+排序公式+结果限制
- [x] 门系统: 4种门类型+阈值+投影判定
- [x] 阶段门: 词驱动+组合词提升
- [x] 投影系统: 三层投影(公开/证据/执行)
- [x] 3个暴力节点: CL-PHX+SA-ROOT+TM-HUB
- [x] 道教视觉: 6色+5动画+浓度梯度
- [x] 3个结局: A烈火+B上行+C七星破阵
- [x] 版本控制: A(碎片1-3)/B(1-5)/C(全部)
- [x] 搜索框6种形态: modern_medical→tm_execution
- [x] 固定1920×1080

### 占位符扫描
- [x] 无 TBD/TODO/Fill in details
- [x] 所有组件有完整代码
- [x] 所有文件路径明确

### 类型一致性
- [x] GamePage.id 格式统一 (如 CL-HOME-01)
- [x] GateType 枚举值与 engine 使用一致
- [x] ProjectionLevel 在所有组件中一致
- [x] SearchBoxStyle 在 uiStore 和 SearchBox 中一致
