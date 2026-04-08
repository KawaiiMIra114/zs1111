# 《镇锁》第二轮审查 · 全部修复计划

## 概述

基于第二轮全面审查发现的 14 项问题，排除 1 项误报（M-05 JiuKu/TaiYi 为 OA Bible 官方术语），共修复 **13 项问题**，涉及 **4 个文件、约 59 处修改**。

**排除项说明**：M-05（OA-NOTE-01 术语 JiuKu/TaiYi）经验证为 OA Bible 定义的官方 Trigger Terms，OA 层作为内部系统使用英文代号属于设计意图，无需修改。

---

## 权威源确认

| 维度 | 权威文档 | 用途 |
|------|---------|------|
| 时间线 | Canon Bible v2 | 所有游戏内日期 ≤ 2024-03-19（赵启最后活动日） |
| Trigger Terms / Gate Type / 主线权重 | IA Master Table v2 | 页面级属性以 IA 为唯一权威源 |
| OA 层 Trigger Terms | OA Bible v1 | OA 页面触发词以 OA Bible 为权威源 |
| 投影层级 / 触发词规则 | RTB Bible v1 | 三分法定义、触发词存储规范 |

---

## 执行阶段

### Phase A：致命缺陷修复（F-01）

#### F-01：CL-TEAM-ZH-01 → CL-TEAM-LD-01 ID 重命名

**文件**：`/workspace/zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

**问题**：IA 中 CL-TEAM-ZH-01 = 钟长明、CL-TEAM-LD-01 = 林德坤。文案误将林德坤专家页标为 CL-TEAM-ZH-01。

**操作**：全文替换 CL-TEAM-ZH-01（指林德坤处）为 CL-TEAM-LD-01，共 6 处：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 17 | `CL-TEAM-ZH-01 \| 专家介绍 · 林德坤` | `CL-TEAM-LD-01 \| 专家介绍 · 林德坤` |
| 110 | `下游 \| CL-TEAM-ZH-01` | `下游 \| CL-TEAM-LD-01` |
| 298 | `下游 \| CL-TEAM-ZH-01` | `下游 \| CL-TEAM-LD-01` |
| 386 | `横向 \| CL-TEAM-ZH-01` | `横向 \| CL-TEAM-LD-01` |
| 624 | `Record ID: \`CL-TEAM-ZH-01\`` | `Record ID: \`CL-TEAM-LD-01\`` |
| 824 | `上游 \| CL-TEAM-ZH-01` | `上游 \| CL-TEAM-LD-01` |

---

### Phase B：日期修正 + 触发词对齐 + 遗留清理（并行执行）

#### S-01：CL 子页面 21 处日期回移

**文件**：`/workspace/zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

**原则**：保持内部相对排序，统一回移至 2024-01 ~ 2024-03 中旬。

**CL-SRC-01（4 处）**：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 134 | `2024-09-14` | `2024-03-14` |
| 140 | `2024.08.29` | `2024.03-01` |
| 146 | `2024-08-28` | `2024-02-28` |
| 177 | `2024-09-02` | `2024-03-02` |

**CL-ART-01（1 处）**：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 226 | `2024 年 6 月 12 日` | `2024 年 1 月 12 日` |

**CL-ART-02（1 处）**：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 315 | `2024 年 7 月 3 日` | `2024 年 2 月 3 日` |

**CL-ART-03（5 处）**：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 403 | `2024 年 8 月 19 日` | `2024 年 2 月 19 日` |
| 409 | `2024 年 6 月` | `2024 年 1 月` |
| 458 | `2024-08-20` | `2024-02-20` |
| 461 | `2024-08-21` | `2024-02-21` |
| 464 | `2024-08-22` | `2024-02-22` |

**CL-ART-04（5 处）**：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 515 | `2024 年 9 月 5 日` | `2024 年 3 月 5 日` |
| 570 | `2024-09-06` | `2024-03-06` |
| 573 | `2024-09-07` | `2024-03-07` |
| 576 | `2024-09-08` | `2024-03-08` |
| 582 | `2024-09-09` | `2024-03-09` |

**CL-TEAM-LD-01（原 CL-TEAM-ZH-01）（1 处）**：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 692 | `2024 年 7 月` | `2024 年 2 月` |

**CL-FRAG-01（2 处）**：

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 739 | `2024-09-██` | `2024-03-██` |
| 757 | `2024-07-1█` | `2024-02-1█` |

---

#### S-02：OA-NOTE-01 5 处日期回移

**文件**：`/workspace/zhen_suo_phase_4_oa_copywriting_v1.md`

**原则**：赵启笔记日期应在 2024-02 中旬至 2024-03-14 之间（赵启最后活动 03-19 之前），保持递增顺序。

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 238 | `[24.09.18]` | `[24.02.18]` |
| 245 | `[24.09.25]` | `[24.02.25]` |
| 254 | `[24.10.03]` | `[24.03.03]` |
| 261 | `[24.10.11]` | `[24.03.10]` |
| 268 | `[24.10.17]` | `[24.03.14]` |

---

#### S-03：OA-IMG-01 1 处日期回移

**文件**：`/workspace/zhen_suo_phase_4_oa_copywriting_v1.md`

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 188 | `24.09.12` | `24.03.12` |

---

#### S-04：OA-HR-01 4 处日期回移 + 筛选矛盾

**文件**：`/workspace/zhen_suo_phase_4_oa_copywriting_v1.md`

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 510 | `2024-07-12 个人原因` | `2024-02-12 个人原因` |
| 511 | `2024-08-03 身体原因` | `2024-02-20 身体原因` |
| 513 | `2024-08-19 安宁路回流` | `2024-03-01 安宁路回流` |
| 534 | `2024年7月以来` | `2024年2月以来` |

**验证**：行 502 筛选范围 `2024-01 ~ 2024-03` 已正确，无需修改。

---

#### M-01：CL-ART-01/03 移除搜索触发词

**文件**：`/workspace/zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

**CL-ART-01（行 215 附近）**：
- 移除 `搜索\`DNR\`/\`睡眠\`/\`科普\`可到达`
- 替换为 `通过 CL-ART-INDEX-01 导航进入`

**CL-ART-03（行 392 附近）**：
- 移除 `搜索\`临床案例\`/\`疗效\`/\`成功率\`可到达`
- 替换为 `通过 CL-ART-INDEX-01 导航进入`

---

#### M-02：CL-ART-04 触发词替换

**文件**：`/workspace/zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

**行 504 附近**：
- 移除 `搜索\`副作用\`/\`争议\`/\`安全性\`可到达`
- 替换为 IA 权威值：搜索 `苦于失眠`/`文章结尾`/`乙`/`丙`/`丁`/`苦` 可到达

---

#### M-03：CL-SRC-01 触发词替换

**文件**：`/workspace/zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

**行 118 附近**：
- 移除 `搜索\`源码\`/\`注释\`/\`<!--\`可定位到异常注释块`
- 替换为 IA 权威值：搜索 `bbs_admin`/`last maintained`/`2024-03-19`/`build-tag` 可定位到异常注释块

---

#### M-04：CL-ART-02 门类型 + 触发词对齐

**文件**：`/workspace/zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

**触发词（行 304 附近）**：
- 移除 `搜索\`乙酰胆碱\`/\`睡眠调控\`/\`神经科学\`可到达`
- 替换为 IA 权威值：搜索 `乙酰胆碱`/`睡眠调节`/`受限内容(弱)` 可到达

**门类型（行 307 附近）**：
- `**投影层级**：公开投影` → `**投影层级**：软门（内容可见结构，但正文被系统分层遮罩压住）`

---

#### L-01：DSK 残留 5 处清理

**文件**：`/workspace/.uploads/cf6bc525-68ec-4b80-acfa-ef0a6cd8837e_zhen_suo_id_system_mapping_guide.md`

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 56 | `` `DSK-WX-LX-01` = 桌面层-微信-林晓对话-01 `` | `` `SR-WX-LX-01` = 搜索记录层-微信-林晓对话-01 `` |
| 64 | `DSK, CL, FR, OA, TM, SYS 等` | `SR, CL, FR, OA, TM, SYS 等` |
| 132 | `DSK-WX-01 → 微信 · 会话列表` | `SR-WX-LX-01 → 微信 · 会话列表` |
| 196 | `DSK-WX-001~099, DSK-MAIL-101~199` | `SR-WX-001~099, SR-MAIL-101~199` |
| 204 | `**DSK** \| ~15条...` | `**DSK** *(DEPRECATED)* \| ~15条...` |

**不修改**：行 18、73-83、261 已位于 DEPRECATED 标记章节内，属于有意保留的历史记录。

---

#### L-02：SR-NEWS-01 悬空引用替换

**文件**：`/workspace/zhen_suo_phase_4_oa_copywriting_v1.md`

| 行号 | 当前 | 替换为 |
|------|------|--------|
| 551 | `SR-NEWS-01（安宁路交通事故新闻报道）` | `CL-NEWS-CRASH-01（安宁路交通事故新闻报道）` |
| 569 | `SR-NEWS-01、OA-PROC-01` | `CL-NEWS-CRASH-01、OA-PROC-01` |

---

### Phase C：IA 注册 + 权重对齐

#### S-05：注册 CL-ABOUT-01 和 CL-FRAG-01

**文件**：`/workspace/.uploads/01422bb7-e9c8-4668-92f0-683259d31bf7_zhen_suo_information_architecture_master_table_v_2_batch_1.md`

**插入位置**：IA-28 (CL-HOME-FOOTER-01) 条目之后。

**CL-ABOUT-01 条目（IA-29）**：

```
Page ID:          CL-ABOUT-01
Visible Label:    关于安宁深眠
Act:              第二幕
Layer:            官网
Content Type:     站点子页面
Canon Function:   安宁深眠的外部合法门面核心页。以"伪善专业"为核心语气，表面是正规医疗机构的精致官网介绍，但细读之下存在微妙裂缝。
Player Function:  建立机构整体可信度，同时通过数字不协调、措辞异常、案例过度笼统等细节埋下第一层不安。
Must Learn:       DNR 疗法有效率 97.3%、1,200+ 患者、核心人物（钟长明/林德坤）、专利号无法核实、患者评价缺乏可验证细节
Trigger Terms:    关于我们、安宁深眠 简介、南郊医疗研究中心
Echo Terms:       无
Output Terms:     DNR 疗法、专家团队、南郊医疗研究中心、林德坤、钟长明
Prerequisite Action: CL-HOME-01 点击进入
Entry Paths:      官网首页底部"关于我们"链接；站内搜索
Gate Type:        无门
Gate Logic:       无
Cross Links:      CL-ART-01、CL-TEAM-LD-01、CL-TEAM-ZH-01
Redundant Path:   首页导航与站内搜索均可到达
Emotional Beat:   "这地方太像真的了。"
Mainline Weight:  主线必要
Estimated Read Time: 4 分钟
```

**CL-FRAG-01 条目（IA-30）**：

```
Page ID:          CL-FRAG-01
Visible Label:    官网碎片记录 VI · 优质耗材
Act:              第二幕
Layer:            官网/隐藏路径
Content Type:     碎片记录 / 隐藏页面
Canon Function:   林晓被物化为"耗材"的核心证据页。以极度破损的代码控制台界面呈现，揭示机构将人分类为使用材料的事实。
Player Function:  将 CL-SRC-01 中"记住林晓的名字"与 CL-ART-04 中"失踪"暗示拼合为最黑暗的结论——林晓就是编号 LX 的"耗材"。
Must Learn:       "耗材"是人、LX = 林晓、情感剥离程序、神经兼容性评分 97.2、"she knew too much"
Trigger Terms:    lx_soul_dump（URL 路径触发，非搜索词）
Echo Terms:       无
Output Terms:     耗材、B2、节点、情感剥离程序、林晓（LX）
Prerequisite Action: 从 CL-SRC-01 获得 hash_zq_init 后解密获得 URL
Entry Paths:      URL 栏手动输入 /api/v2/fragment/lx_soul_dump；碎片 I 解密后跳转
Gate Type:        硬门
Gate Logic:       需要前置线索解密获得 URL 路径
Cross Links:      CL-SRC-01、CL-ART-04、CL-ABOUT-01、CL-TEAM-LD-01
Redundant Path:   源码注释与碎片 VI 构成双向线索链
Emotional Beat:   "她不是患者。她是材料。"
Mainline Weight:  扩张
Estimated Read Time: 1 分钟
```

**同步更新**：在映射汇总表中追加 IA-29 和 IA-30 两行。

---

#### L-03：主线权重对齐（6 页）

**文件**：`/workspace/zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

以 IA Master Table 为权威源，统一文案中的主线权重标注：

| 页面 | 文案当前值 | IA 权威值 | 需修改位置 |
|------|-----------|-----------|-----------|
| CL-ART-01 | 主线半必要 | 支撑必要 | 行 13（目录表）、行 219（正文元信息） |
| CL-ART-02 | 支撑必要 | 主线半必要 | 行 14（目录表）、行 308（正文元信息） |
| CL-ART-03 | P1主线增强 | 支撑必要 | 行 15（目录表）、行 396（正文元信息） |
| CL-ART-04 | P1主线增强 | 主线必要 | 行 16（目录表）、行 508（正文元信息） |
| CL-SRC-01 | P2彩蛋 | 主线半必要 | 行 12（目录表）、行 122（正文元信息） |
| CL-FRAG-01 | P2彩蛋 | 扩张 | 行 18（目录表）、行 730（正文元信息） |

**注意**：CL-TEAM-LD-01（原 CL-TEAM-ZH-01）的主线权重在 IA 中为"支撑必要"，文案中为"主线半必要"。但文案中该 ID 原本指向林德坤，而 IA 中 CL-TEAM-LD-01 = 林德坤的权重也是"主线半必要"（IA-14），因此**已一致，无需修改**。

---

## 修改统计

| Phase | 编号 | 文件 | 修改点 |
|-------|------|------|--------|
| A | F-01 | cl_subpages_copywriting | 6 处 ID 替换 |
| B | S-01 | cl_subpages_copywriting | 21 处日期 |
| B | S-02 | oa_copywriting | 5 处日期 |
| B | S-03 | oa_copywriting | 1 处日期 |
| B | S-04 | oa_copywriting | 4 处日期 |
| B | M-01 | cl_subpages_copywriting | 2 处触发词 |
| B | M-02 | cl_subpages_copywriting | 1 处触发词 |
| B | M-03 | cl_subpages_copywriting | 1 处触发词 |
| B | M-04 | cl_subpages_copywriting | 1 处触发词 + 1 处门类型 |
| B | L-01 | id_system_mapping_guide | 5 处 DSK |
| B | L-02 | oa_copywriting | 2 处引用 |
| C | S-05 | IA Master Table | 2 个新条目 + 汇总表 |
| C | L-03 | cl_subpages_copywriting | 12 处权重 |
| **合计** | | **4 个文件** | **~62 处** |

---

## 验证步骤

1. **时间线验证**：修复完成后，全局搜索所有 `2024-0[4-9]`、`2024-1[0-2]`、`24.0[4-9]`、`24.1[0-2]` 模式，确认无遗漏的越界日期
2. **ID 一致性验证**：搜索 `CL-TEAM-ZH-01` 确认仅出现在 IA Master Table（指钟长明）和 CL 子页面文案的交叉引用中（指向上游钟长明页）
3. **Trigger Terms 验证**：逐页对比修复后的文案触发词与 IA Master Table，确认完全一致
4. **交叉引用验证**：搜索 `SR-NEWS-01` 确认零残留
5. **DSK 验证**：在 ID System Mapping Guide 中搜索 `DSK`，确认仅出现在 DEPRECATED 标记章节内
6. **IA 注册验证**：确认 CL-ABOUT-01 和 CL-FRAG-01 条目包含全部 20 个字段
