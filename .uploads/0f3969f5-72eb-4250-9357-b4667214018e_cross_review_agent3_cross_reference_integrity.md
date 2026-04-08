# 第四轮交叉审查 — Agent 3：交叉引用完整性审查报告

> 审查日期：2026-04-02
> 审查范围：IA Master Table v2 (Batch 1 + Batch 2)、6 份文案文件、Page Bible v2 (Batch 1 + Batch 2)、ID System Mapping Guide v2

---

## 一、IA Master Table 完整页面 ID 列表

### Batch 1（30 个页面 ID）

| # | Page ID | Visible Label |
|---|---------|---------------|
| 1 | INTRO-01 | 游戏引导 · 引言 |
| 2 | SR-WX-LX-01 | 搜索记录 · 微信对话 · 林晓 |
| 3 | SR-WX-CLINIC-01 | 搜索记录 · 微信对话 · 诊所前台 |
| 4 | SR-MAIL-02 | 搜索记录 · 邮件 · 诊疗进度更新 |
| 5 | SR-PHT-03 | 搜索记录 · 照片 · 诊所宣传页 |
| 6 | SR-PHT-06 | 搜索记录 · 照片 · 最后一条消息 |
| 7 | SR-CLM-01 | 搜索记录 · 门诊单扫描件 |
| 8 | CL-HOME-01 | 官网 · 首页 |
| 9 | CL-TEAM-INDEX-01 | 专家团队 · 索引页 |
| 10 | CL-TEAM-ZH-01 | 专家团队 · 钟长明 |
| 11 | CL-TEAM-LD-01 | 专家团队 · 林德坤 |
| 12 | CL-REV-INDEX-01 | 患者评价 · 列表页 |
| 13 | CL-REV-17 | 评价 17/24 · gh_0314_lx |
| 14 | CL-NEWS-INDEX-01 | 新闻动态 · 列表页 |
| 15 | CL-NEWS-CRASH-01 | 新闻 04/07 · 安宁路交通事故 |
| 16 | CL-ART-INDEX-01 | 专家专栏 · 列表页 |
| 17 | CL-ART-01 | 文章 01/04 · 深度睡眠的科学 |
| 18 | CL-ART-02 | 文章 02/04 · 乙酰胆碱与睡眠调节 |
| 19 | CL-ART-03 | 文章 03/04 · DNR 疗法临床疗效报告 |
| 20 | CL-ART-04 | 文章 04/04 · 苦于失眠的你 |
| 21 | CL-ARCH-01 | 档案查询 · 输入页 |
| 22 | CL-ARCH-RSP-NAME-01 | 查询结果 · 林晓 |
| 23 | CL-ARCH-RSP-LX-01 | 查询结果 · LX-044-YIN |
| 24 | CL-ARCH-RSP-PHX-01 | 查询结果 · PHX-ALPHA |
| 25 | CL-FAQ-09 | 常见问题 09/09 · 患者交流渠道 |
| 26 | CL-SRC-01 | 页面源码 · 维护注释 |
| 27 | CL-HOME-FOOTER-01 | 首页页脚 · Meridian Life Sciences |
| 28 | CL-ABOUT-01 | 关于安宁深眠 |
| 29 | CL-FRAG-01 | 官网碎片记录 VI · 优质耗材 |

### Batch 2（15 个页面 ID）

| # | Page ID | Visible Label |
|---|---------|---------------|
| 30 | FR-HUB-01 | 患者互助社区 · 首页 |
| 31 | FR-ANN-01 | 社区公告 · 发帖与隐私说明 |
| 32 | FR-THD-EXP-01 | 主题帖 · 第一次做 DNR 疗程 |
| 33 | FR-THD-GH-01 | 主题帖 · gh_0314_lx：预约上了，下周去 |
| 34 | FR-USR-GH-01 | 用户记录 · gh_0314_lx |
| 35 | FR-THD-FAM-01 | 家属互助 · 联系不上住院家人 |
| 36 | FR-SUP-01 | 已处理内容摘要 · 关键词：失踪 |
| 37 | FR-THD-8023-01 | 主题帖 · 8023 今天又在机房念经了？ |
| 38 | FR-SRH-8023-01 | 搜索结果簇 · 8023 |
| 39 | FR-THD-FSWLTZ-01 | 主题帖 · 福生无量天尊 |
| 40 | FR-SRH-FSWLTZ-01 | 搜索结果簇 · 福生无量天尊 |
| 41 | FR-FAM-INDEX-01 | 家属互助 · 索引页 |
| 42 | FR-SUP-QUOTE-01 | 引用残影 · [原帖已处理] |
| 43 | FR-EDGE-ADMIN-01 | 边界记录 · 联系管理员 |
| 44 | FR-FRAG-01 | 异常命中 · 碎片记录 02 / 维护残句 |

**IA 完整列表合计：44 个页面 ID**

---

## 二、文案文件页面 ID 覆盖检查

### 2.1 各文案文件包含的页面 ID

| 文案文件 | 包含的页面 ID |
|----------|--------------|
| phase_1_cl_subpages_copywriting_v1.md | CL-ABOUT-01, CL-SRC-01, CL-ART-01, CL-ART-02, CL-ART-03, CL-ART-04, CL-TEAM-LD-01, CL-FRAG-01 |
| phase_1_sr_copywriting_v1.md | SR-WX-LX-01, SR-WX-CLINIC-01, SR-MAIL-02, SR-PHT-03, SR-PHT-06, SR-CLM-01 |
| phase_2_fr_full_copywriting_v1.md | FR-HUB-01, FR-ANN-01, FR-THD-EXP-01, FR-USR-GH-01, FR-THD-FAM-01, FR-FAM-INDEX-01, FR-THD-FSWLTZ-01, FR-SRH-FSWLTZ-01, FR-SUP-QUOTE-01, FR-FRAG-01 |
| phase_3_ad_sa_copywriting_v1.md | AD-LOG-01, AD-TICKET-GH-01, AD-TICKET-THD-01, AD-LOG-02, SA-ROOT-01, SA-ARCH-8023-01, SA-ARCH-SUP-01, SA-LINK-01 |
| phase_4_oa_copywriting_v1.md | OA-HUB-01, OA-MNT-01, OA-IMG-01, OA-NOTE-01, OA-LINK-EXEC-01, OA-PROC-01, OA-HR-01 |
| phase_4_tm_copywriting_v1.md | TM-HUB-01, TM-COND-01, TM-EXEC-01, TM-A-01, TM-B-01, TM-C-01 |

### 2.2 有 IA 但无文案的页面

| # | Page ID | Visible Label | IA 批次 | 严重程度 |
|---|---------|---------------|---------|----------|
| 1 | INTRO-01 | 游戏引导 · 引言 | Batch 1 | **低** — Page Bible 中已包含完整正文内容（冻结稿），无需独立文案文件 |
| 2 | CL-HOME-01 | 官网 · 首页 | Batch 1 | **中等** — 作为游戏核心入口页，缺少独立文案文件 |
| 3 | CL-TEAM-INDEX-01 | 专家团队 · 索引页 | Batch 1 | **低** — 索引页，Page Bible 中有设计规范 |
| 4 | CL-TEAM-ZH-01 | 专家团队 · 钟长明 | Batch 1 | **中等** — 主要人物页，缺少独立文案 |
| 5 | CL-REV-INDEX-01 | 患者评价 · 列表页 | Batch 1 | **低** — 索引页 |
| 6 | CL-REV-17 | 评价 17/24 · gh_0314_lx | Batch 1 | **中等** — 主线必要页面，缺少独立文案 |
| 7 | CL-NEWS-INDEX-01 | 新闻动态 · 列表页 | Batch 1 | **低** — 索引页 |
| 8 | CL-NEWS-CRASH-01 | 新闻 04/07 · 安宁路交通事故 | Batch 1 | **中等** — 支撑必要页面，缺少独立文案 |
| 9 | CL-ART-INDEX-01 | 专家专栏 · 列表页 | Batch 1 | **低** — 索引页 |
| 10 | CL-ARCH-01 | 档案查询 · 输入页 | Batch 1 | **中等** — 主线必要页面，缺少独立文案 |
| 11 | CL-ARCH-RSP-NAME-01 | 查询结果 · 林晓 | Batch 1 | **中等** — 主线必要页面，缺少独立文案 |
| 12 | CL-ARCH-RSP-LX-01 | 查询结果 · LX-044-YIN | Batch 1 | **中等** — 主线必要页面，缺少独立文案 |
| 13 | CL-ARCH-RSP-PHX-01 | 查询结果 · PHX-ALPHA | Batch 1 | **中等** — 主线半必要页面，缺少独立文案 |
| 14 | CL-FAQ-09 | 常见问题 09/09 | Batch 1 | **中等** — 主线必要页面，缺少独立文案 |
| 15 | CL-HOME-FOOTER-01 | 首页页脚 · Meridian | Batch 1 | **低** — 扩张页面 |
| 16 | FR-THD-GH-01 | 主题帖 · gh_0314_lx | Batch 2 | **中等** — 主线必要页面，FR 文案中未包含独立正文（仅在上下游引用中出现） |
| 17 | FR-SUP-01 | 已处理内容摘要 · 失踪 | Batch 2 | **中等** — 主线必要页面，FR 文案中未包含独立正文 |
| 18 | FR-THD-8023-01 | 主题帖 · 8023 念经 | Batch 2 | **中等** — 主线必要页面，FR 文案中未包含独立正文 |
| 19 | FR-SRH-8023-01 | 搜索结果簇 · 8023 | Batch 2 | **低** — 搜索结果页 |
| 20 | FR-EDGE-ADMIN-01 | 边界记录 · 联系管理员 | Batch 2 | **中等** — 主线半必要页面，FR 文案中未包含独立正文 |

### 2.3 有文案但无 IA 的页面

| # | Page ID | Visible Label | 文案文件 | 严重程度 |
|---|---------|---------------|----------|----------|
| 1 | AD-LOG-01 | 管理操作日志 | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 2 | AD-TICKET-GH-01 | 处理工单 · gh_0314_lx | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 3 | AD-TICKET-THD-01 | 处理工单 · 帖子关闭 | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 4 | AD-LOG-02 | 17 分钟异常日志 | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 5 | SA-ROOT-01 | 影子档案根目录 | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 6 | SA-ARCH-8023-01 | 差异节选 · 8023 维护残留 | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 7 | SA-ARCH-SUP-01 | 差异节选 · 已处理原帖 | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 8 | SA-LINK-01 | 深层桥接页 | phase_3_ad_sa | **严重** — 无 IA 条目 |
| 9 | OA-HUB-01 | OA 系统首页 | phase_4_oa | **严重** — 无 IA 条目 |
| 10 | OA-MNT-01 | 维护日志 | phase_4_oa | **严重** — 无 IA 条目 |
| 11 | OA-IMG-01 | 图像档案 | phase_4_oa | **严重** — 无 IA 条目 |
| 12 | OA-NOTE-01 | 系统备注 | phase_4_oa | **严重** — 无 IA 条目 |
| 13 | OA-LINK-EXEC-01 | 执行接口前影 | phase_4_oa | **严重** — 无 IA 条目 |
| 14 | OA-PROC-01 | 采购审批 | phase_4_oa | **严重** — 无 IA 条目 |
| 15 | OA-HR-01 | 人事记录 | phase_4_oa | **严重** — 无 IA 条目 |
| 16 | TM-HUB-01 | 执行层索引 | phase_4_tm | **严重** — 无 IA 条目 |
| 17 | TM-COND-01 | 条件核对 | phase_4_tm | **严重** — 无 IA 条目 |
| 18 | TM-EXEC-01 | 执行说明 | phase_4_tm | **严重** — 无 IA 条目 |
| 19 | TM-A-01 | 方案 A · 烈火洗城 | phase_4_tm | **严重** — 无 IA 条目 |
| 20 | TM-B-01 | 方案 B · 上行替代 | phase_4_tm | **严重** — 无 IA 条目 |
| 21 | TM-C-01 | 方案 C · 七星破阵 | phase_4_tm | **严重** — 无 IA 条目 |

> **说明**：以上 AD/SA/OA/TM 层页面 ID 均有完整文案但无对应 IA Master Table 条目。这是因为 IA Master Table v2 目前仅发布了 Batch 1（CL+SR）和 Batch 2（FR），尚未发布 Batch 3（AD+SA）、Batch 4（OA）、Batch 5（TM）。这属于**已知的批次缺失**，不是文档错误，但需记录为待办事项。

---

## 三、Page Bible 页面列表一致性

### 3.1 Page Bible Batch 1 包含的页面 ID（27 个）

INTRO-01, SR-WX-LX-01, SR-WX-CLINIC-01, SR-MAIL-02, SR-PHT-03, SR-PHT-06, SR-CLM-01, CL-HOME-01, CL-TEAM-INDEX-01, CL-TEAM-ZH-01, CL-TEAM-LD-01, CL-REV-INDEX-01, CL-REV-17, CL-NEWS-INDEX-01, CL-NEWS-CRASH-01, CL-ART-INDEX-01, CL-ART-01, CL-ART-02, CL-ART-03, CL-ART-04, CL-ARCH-01, CL-ARCH-RSP-NAME-01, CL-ARCH-RSP-LX-01, CL-ARCH-RSP-PHX-01, CL-FAQ-09, CL-SRC-01, CL-HOME-FOOTER-01

### 3.2 Page Bible Batch 2 包含的页面 ID（15 个）

FR-HUB-01, FR-ANN-01, FR-THD-EXP-01, FR-THD-GH-01, FR-USR-GH-01, FR-THD-FAM-01, FR-SUP-01, FR-THD-8023-01, FR-SRH-8023-01, FR-THD-FSWLTZ-01, FR-SRH-FSWLTZ-01, FR-FAM-INDEX-01, FR-SUP-QUOTE-01, FR-EDGE-ADMIN-01, FR-FRAG-01

### 3.3 Page Bible 与 IA 不一致

| # | 问题类型 | Page ID | 说明 | 严重程度 |
|---|----------|---------|------|----------|
| 1 | 有 IA 无 Page Bible | CL-ABOUT-01 | IA Batch 1 中存在，但 Page Bible Batch 1 中缺失 | **严重** |
| 2 | 有 IA 无 Page Bible | CL-FRAG-01 | IA Batch 1 中存在，但 Page Bible Batch 1 中缺失 | **中等** |

> **说明**：CL-ABOUT-01 和 CL-FRAG-01 在 IA Master Table Batch 1 的映射汇总表中有条目（IA-29 和 IA-30），但在 Page Bible v2 Batch 1 的页面层级汇总表中缺失。这两个页面在文案文件中有完整正文，说明它们已被生产但未被纳入 Page Bible。

---

## 四、ID Mapping Guide 覆盖检查

### 4.1 ID Mapping Guide 中的覆盖情况

ID System Mapping Guide v2 是一份**编号规范文档**，而非页面 ID 注册表。它定义了：
- 编号前缀总览（SR, CL, FR, AD, SA, OA, TM, SYS, MX, EXT）
- 编号结构规范
- 各层级子系统对照
- 跨层级追踪案例（仅示例性列出少量 Page ID）

### 4.2 覆盖缺口

| # | 问题类型 | 说明 | 严重程度 |
|---|----------|------|----------|
| 1 | 非完整注册表 | ID Mapping Guide 不包含所有 IA 页面 ID 的逐一映射条目，仅提供编号规范和少量示例 | **低** — 这是设计文档，非注册表 |
| 2 | OA 子系统不完整 | OA 子系统对照表仅列出 MOD 和 HR，缺少 MNT, IMG, NOTE, PROC, DNR, FRAG, LINK 等子系统代码 | **中等** |
| 3 | AD/SA 子系统缺失 | AD 和 SA 层的子系统代码未在对照表中列出 | **中等** |
| 4 | TM 子系统缺失 | TM 层的子系统代码未在对照表中列出 | **中等** |

---

## 五、文案内部交叉引用检查

### 5.1 所有文案文件中引用的页面 ID 汇总

从所有文案文件的上下游验证表和正文中提取的交叉引用：

**phase_1_cl_subpages_copywriting_v1.md 引用：**
- CL-ART-01, CL-ART-02, CL-ART-03, CL-ART-04, CL-ART-INDEX-01（仅作为导航来源提及）
- CL-TEAM-LD-01, CL-SRC-01, CL-ABOUT-01, CL-FRAG-01

**phase_1_sr_copywriting_v1.md 引用：**
- SR-WX-LX-01, SR-WX-CLINIC-01, SR-MAIL-02, SR-PHT-03, SR-PHT-06, SR-CLM-01

**phase_2_fr_full_copywriting_v1.md 引用：**
- FR-HUB-01, FR-ANN-01, FR-THD-EXP-01, FR-USR-GH-01, FR-THD-FAM-01, FR-FAM-INDEX-01
- FR-THD-FSWLTZ-01, FR-SRH-FSWLTZ-01, FR-SUP-QUOTE-01, FR-FRAG-01

**phase_3_ad_sa_copywriting_v1.md 引用：**
- FR-ANN-01, FR-FAM-INDEX-01, FR-USR-GH-01, FR-SUP-QUOTE-01, FR-THD-FAM-01
- FR-SRH-FSWLTZ-01, FR-FRAG-01
- SA-ROOT-01, SA-ARCH-8023-01, SA-ARCH-SUP-01, SA-LINK-01
- SA-README-01, SA-ARCH-GH-01（被引用但无文案）
- AD-LOG-01, AD-TICKET-GH-01, AD-TICKET-THD-01, AD-LOG-02
- OA-B2-01（被引用但无文案）

**phase_4_oa_copywriting_v1.md 引用：**
- OA-HUB-01, OA-MNT-01, OA-IMG-01, OA-NOTE-01, OA-LINK-EXEC-01, OA-PROC-01, OA-HR-01
- OA-DNR-01（被引用但无文案）
- OA-FRAG-01/02（被引用但无文案）
- CL-NEWS-CRASH-01

**phase_4_tm_copywriting_v1.md 引用：**
- TM-HUB-01, TM-COND-01, TM-EXEC-01, TM-A-01, TM-B-01, TM-C-01
- TM-INPUT-01（被引用但无文案）
- TM-AFTER-A-01, TM-AFTER-B-01, TM-AFTER-C-01（被引用但无文案）

### 5.2 被引用但不存在于任何 IA 或文案中的页面 ID

| # | 被引用的 Page ID | 引用来源 | 引用位置 | 严重程度 |
|---|-----------------|----------|----------|----------|
| 1 | SA-README-01 | phase_3_ad_sa | SA-ROOT-01 上下游验证 | **中等** — 被列为 SA-ROOT-01 的下游，但无任何文案或 IA 条目 |
| 2 | SA-ARCH-GH-01 | phase_3_ad_sa | AD-TICKET-GH-01 和 SA-ARCH-SUP-01 上下游验证 | **中等** — 被多次引用为下游，但无任何文案或 IA 条目 |
| 3 | OA-B2-01 | phase_3_ad_sa | SA-LINK-01 上下游验证 | **中等** — 被列为 SA-LINK-01 的下游，但无任何文案或 IA 条目 |
| 4 | OA-DNR-01 | phase_4_oa | OA-HUB-01, OA-IMG-01, OA-PROC-01 上下游验证 | **中等** — 被 OA-HUB-01 列为模块之一，被多处引用，但无文案 |
| 5 | OA-FRAG-01 | phase_4_oa | OA-HUB-01 上下游验证 | **低** — 被 OA-HUB-01 列为模块之一 |
| 6 | OA-FRAG-02 | phase_4_oa | OA-HUB-01 上下游验证 | **低** — 被 OA-HUB-01 列为模块之一 |
| 7 | TM-INPUT-01 | phase_4_tm | TM-HUB-01 上下游验证 | **中等** — 被列为 TM-HUB-01 的三个核心模块之一，但无文案 |
| 8 | TM-AFTER-A-01 | phase_4_tm | TM-A-01 上下游验证 | **中等** — 方案 A 执行后的余波页，被引用但无文案 |
| 9 | TM-AFTER-B-01 | phase_4_tm | TM-B-01 上下游验证 | **中等** — 方案 B 执行后的余波页，被引用但无文案 |
| 10 | TM-AFTER-C-01 | phase_4_tm | TM-C-01 上下游验证 | **中等** — 方案 C 执行后的余波页，被引用但无文案 |

### 5.3 特别检查：CL-NEWS-CRASH-01 引用

| 检查项 | 结果 |
|--------|------|
| CL-NEWS-CRASH-01 是否存在于 IA 列表 | 是（IA-18, Batch 1） |
| CL-NEWS-CRASH-01 在 OA-HR-01 文案中被引用 | 是（上游引用，行 551） |
| 引用是否正确 | 是 — "安宁路回流"与交通事故新闻形成呼应 |

> **CL-NEWS-CRASH-01 引用状态：正常，无问题。**

### 5.4 特别检查：SR-NEWS-CRASH-01（之前修复的引用）

在所有文案文件中搜索 `SR-NEWS-CRASH-01` 和 `SR-NEWS-01`：

| 检查项 | 结果 |
|--------|------|
| SR-NEWS-CRASH-01 是否出现在任何文案文件中 | **否** — 未找到 |
| SR-NEWS-01 是否出现在任何文案文件中 | **否** — 未找到 |
| CL-NEWS-CRASH-01 是否被正确使用 | **是** — 在 OA-HR-01 文案中正确引用 |

> **修复确认：之前从 SR-NEWS-CRASH-01/SR-NEWS-01 修复为 CL-NEWS-CRASH-01 的引用已正确生效。未发现残留的错误引用。**

---

## 六、问题汇总（按严重程度排列）

### 致命（0 个）

无。

### 严重（23 个）

均为 AD/SA/OA/TM 层页面有文案但缺少 IA Master Table 条目，属于已知的批次缺失（Batch 3/4/5 尚未发布）：

| 问题编号 | Page ID | 文件 | 当前值 | 应有值 | 修复建议 |
|----------|---------|------|--------|--------|----------|
| S-01 | AD-LOG-01 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 创建 IA Master Table Batch 3（AD+SA 层） |
| S-02 | AD-TICKET-GH-01 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 同上 |
| S-03 | AD-TICKET-THD-01 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 同上 |
| S-04 | AD-LOG-02 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 同上 |
| S-05 | SA-ROOT-01 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 同上 |
| S-06 | SA-ARCH-8023-01 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 同上 |
| S-07 | SA-ARCH-SUP-01 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 同上 |
| S-08 | SA-LINK-01 | phase_3_ad_sa | 有文案无 IA | 需 IA Batch 3 条目 | 同上 |
| S-09 | OA-HUB-01 | phase_4_oa | 有文案无 IA | 需 IA Batch 4 条目 | 创建 IA Master Table Batch 4（OA 层） |
| S-10 | OA-MNT-01 | phase_4_oa | 有文案无 IA | 需 IA Batch 4 条目 | 同上 |
| S-11 | OA-IMG-01 | phase_4_oa | 有文案无 IA | 需 IA Batch 4 条目 | 同上 |
| S-12 | OA-NOTE-01 | phase_4_oa | 有文案无 IA | 需 IA Batch 4 条目 | 同上 |
| S-13 | OA-LINK-EXEC-01 | phase_4_oa | 有文案无 IA | 需 IA Batch 4 条目 | 同上 |
| S-14 | OA-PROC-01 | phase_4_oa | 有文案无 IA | 需 IA Batch 4 条目 | 同上 |
| S-15 | OA-HR-01 | phase_4_oa | 有文案无 IA | 需 IA Batch 4 条目 | 同上 |
| S-16 | TM-HUB-01 | phase_4_tm | 有文案无 IA | 需 IA Batch 5 条目 | 创建 IA Master Table Batch 5（TM 层） |
| S-17 | TM-COND-01 | phase_4_tm | 有文案无 IA | 需 IA Batch 5 条目 | 同上 |
| S-18 | TM-EXEC-01 | phase_4_tm | 有文案无 IA | 需 IA Batch 5 条目 | 同上 |
| S-19 | TM-A-01 | phase_4_tm | 有文案无 IA | 需 IA Batch 5 条目 | 同上 |
| S-20 | TM-B-01 | phase_4_tm | 有文案无 IA | 需 IA Batch 5 条目 | 同上 |
| S-21 | TM-C-01 | phase_4_tm | 有文案无 IA | 需 IA Batch 5 条目 | 同上 |

### 中等（16 个）

| 问题编号 | Page ID | 文件 | 当前值 | 应有值 | 修复建议 |
|----------|---------|------|--------|--------|----------|
| M-01 | CL-ABOUT-01 | Page Bible Batch 1 | 缺失 | 应有 PB 条目 | 在 Page Bible Batch 1 中补充 CL-ABOUT-01 的页面规范条目 |
| M-02 | CL-FRAG-01 | Page Bible Batch 1 | 缺失 | 应有 PB 条目 | 在 Page Bible Batch 1 中补充 CL-FRAG-01 的页面规范条目 |
| M-03 | CL-HOME-01 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建 CL 首页文案（或确认 Page Bible 正文即为最终文案） |
| M-04 | CL-TEAM-ZH-01 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建钟长明人物页文案 |
| M-05 | CL-REV-17 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建评价 17/24 文案 |
| M-06 | CL-NEWS-CRASH-01 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建安宁路交通事故新闻文案 |
| M-07 | CL-ARCH-01 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建档案查询输入页文案 |
| M-08 | CL-ARCH-RSP-NAME-01 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建查询结果·林晓文案 |
| M-09 | CL-ARCH-RSP-LX-01 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建查询结果·LX-044-YIN 文案 |
| M-10 | CL-ARCH-RSP-PHX-01 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建查询结果·PHX-ALPHA 文案 |
| M-11 | CL-FAQ-09 | 文案文件 | 无独立文案 | 需独立文案文件 | 创建 FAQ 09/09 文案 |
| M-12 | FR-THD-GH-01 | phase_2_fr | 仅在引用中出现 | 需独立正文 | 在 FR 文案中补充 gh_0314_lx 主题帖正文 |
| M-13 | FR-SUP-01 | phase_2_fr | 仅在引用中出现 | 需独立正文 | 在 FR 文案中补充失踪搜索处理摘要正文 |
| M-14 | FR-THD-8023-01 | phase_2_fr | 仅在引用中出现 | 需独立正文 | 在 FR 文案中补充 8023 吐槽帖正文 |
| M-15 | FR-EDGE-ADMIN-01 | phase_2_fr | 仅在引用中出现 | 需独立正文 | 在 FR 文案中补充管理员边界页正文 |
| M-16 | OA 子系统代码 | ID Mapping Guide | 仅 MOD, HR | 需补充 MNT, IMG, NOTE, PROC, DNR, FRAG, LINK | 更新 ID Mapping Guide §3.4 |

### 低（8 个）

| 问题编号 | Page ID | 文件 | 当前值 | 应有值 | 修复建议 |
|----------|---------|------|--------|--------|----------|
| L-01 | SA-README-01 | phase_3_ad_sa | 被引用但无文案/IA | 需确认是否为独立页面 | 确认 SA-README-01 是否为独立页面；若是，需创建文案和 IA 条目 |
| L-02 | SA-ARCH-GH-01 | phase_3_ad_sa | 被引用但无文案/IA | 需确认是否为独立页面 | 确认 SA-ARCH-GH-01 是否为独立页面；若是，需创建文案和 IA 条目 |
| L-03 | OA-B2-01 | phase_3_ad_sa | 被引用但无文案/IA | 需确认是否为独立页面 | 确认 OA-B2-01 是否为独立页面；若是，需创建文案和 IA 条目 |
| L-04 | OA-DNR-01 | phase_4_oa | 被引用但无文案 | 需独立文案 | 创建 OA DNR 专区文案 |
| L-05 | OA-FRAG-01/02 | phase_4_oa | 被引用但无文案 | 需独立文案 | 创建 OA 碎片模块文案 |
| L-06 | TM-INPUT-01 | phase_4_tm | 被引用但无文案 | 需独立文案 | 创建 TM 输入接口文案 |
| L-07 | TM-AFTER-A-01 | phase_4_tm | 被引用但无文案 | 需独立文案 | 创建方案 A 余波页文案 |
| L-08 | TM-AFTER-B-01 | phase_4_tm | 被引用但无文案 | 需独立文案 | 创建方案 B 余波页文案 |
| L-09 | TM-AFTER-C-01 | phase_4_tm | 被引用但无文案 | 需独立文案 | 创建方案 C 余波页文案 |
| L-10 | INTRO-01 | 文案文件 | 无独立文案文件 | Page Bible 中已有完整正文 | 确认是否需要独立文案文件，或 Page Bible 正文即为最终稿 |
| L-11 | CL-TEAM-INDEX-01 | 文案文件 | 无独立文案文件 | Page Bible 中有设计规范 | 确认是否需要独立文案文件 |
| L-12 | CL-REV-INDEX-01 | 文案文件 | 无独立文案文件 | Page Bible 中有设计规范 | 确认是否需要独立文案文件 |
| L-13 | CL-NEWS-INDEX-01 | 文案文件 | 无独立文案文件 | Page Bible 中有设计规范 | 确认是否需要独立文案文件 |
| L-14 | CL-ART-INDEX-01 | 文案文件 | 无独立文案文件 | Page Bible 中有设计规范 | 确认是否需要独立文案文件 |
| L-15 | CL-HOME-FOOTER-01 | 文案文件 | 无独立文案文件 | 扩张页面 | 低优先级 |
| L-16 | FR-SRH-8023-01 | phase_2_fr | 仅在引用中出现 | 搜索结果页 | 低优先级 |

---

## 七、交叉引用完整性总结

### 7.1 关键发现

1. **批次缺失是最大结构性问题**：AD/SA/OA/TM 层共 21 个页面有完整文案但无 IA Master Table 条目。这是因为 IA Master Table v2 目前仅发布了 Batch 1 和 Batch 2。这不是文档错误，但构成了全作 ID 体系的覆盖缺口。

2. **Page Bible Batch 1 遗漏 2 个页面**：CL-ABOUT-01 和 CL-FRAG-01 在 IA 中有条目且有文案，但未纳入 Page Bible Batch 1 的页面层级汇总表。

3. **FR 文案中 4 个页面仅有引用无正文**：FR-THD-GH-01、FR-SUP-01、FR-THD-8023-01、FR-EDGE-ADMIN-01 在 FR 文案的上下游验证中被引用，但文件中未包含这些页面的独立正文。

4. **10 个"幽灵页面 ID"被引用但无任何文档支撑**：SA-README-01、SA-ARCH-GH-01、OA-B2-01、OA-DNR-01、OA-FRAG-01/02、TM-INPUT-01、TM-AFTER-A/B/C-01 在文案中被引用为下游页面，但目前无文案、无 IA、无 Page Bible 条目。

5. **之前修复的引用（CL-NEWS-CRASH-01）状态正常**：未发现 SR-NEWS-CRASH-01 或 SR-NEWS-01 的残留错误引用。

6. **ID Mapping Guide 子系统代码不完整**：OA 层仅列出 MOD 和 HR 子系统，缺少实际使用的 MNT、IMG、NOTE、PROC、DNR、FRAG、LINK 等。AD/SA/TM 层子系统代码完全缺失。

### 7.2 无问题确认

- 所有 IA Batch 1 + Batch 2 的 44 个页面 ID 格式规范，无编号冲突
- Page Bible Batch 1 的 27 个页面 ID 与 IA Batch 1 完全对齐（除 CL-ABOUT-01 和 CL-FRAG-01 缺失外）
- Page Bible Batch 2 的 15 个页面 ID 与 IA Batch 2 完全对齐
- 所有文案文件中引用的已存在页面 ID 均指向正确的目标
- CL-NEWS-CRASH-01 的修复引用已正确生效，无残留错误

---

*审查完毕。*
