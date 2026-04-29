# 《镇锁》文档完善计划

## 摘要

基于对全部 39 份设计文档的全面审计和交叉验证，当前设计骨架已完整且健康（思维链 88/100），但内容生产层仅覆盖约 35%。本计划覆盖三个维度：**补充约 59 页缺失文案**（完整正文式）、**细化 3 项设计规则缺口**、**整合 Page Design Bible v1**。计划分 8 个阶段，严格按依赖关系排序，每阶段可独立交付和验证。

---

## 当前状态分析

### 已有文案覆盖（~27 页）

| 阶段 | 已有文案页面 |
|------|-------------|
| Phase 1 | INTRO-01, CL-HOME-01, CL 部分子页（~8 页） |
| Phase 2 | FR-THD-GH-01, FR-THD-8023-01, FR-SUP-01, AD-EDGE-01（4 页） |
| Phase 3 | SA-README-01, SA-ARCH-GH-01, OA-B2-01, OA-DNR-01（4 页） |
| Phase 4 | TM-INPUT-01, TM-AFTER-A/B/C-01（4 页） |
| Phase 5 | 全部七碎片（7 页） |

### 缺失文案（~59 页）

| 层级 | 缺失页面数 | 关键页面 |
|------|-----------|---------|
| SR 层 | 6 | SR-WX-LX-01, SR-CLM-01, SR-WX-CLINIC-01, SR-PHT-03, SR-PHT-06, SR-MAIL-02 |
| CL 层 | ~10 | CL-ABOUT-01, CL-SRC-01, CL-ART-01~04, CL-TEAM-ZH-01, CL-FRAG-01 等 |
| FR 层 | 11 | FR-HUB-01, FR-ANN-01, FR-THD-EXP-01, FR-USR-GH-01, FR-THD-FAM-01 等 |
| AD 层 | 4 | AD-LOG-01, AD-TICKET-GH-01, AD-TICKET-THD-01, AD-LOG-02 |
| SA 层 | 6 | SA-ROOT-01, SA-ARCH-8023-01, SA-ARCH-SUP-01, SA-LINK-01, SA-FRAG-01/02 |
| OA 层 | 9 | OA-HUB-01, OA-MNT-01, OA-IMG-01, OA-NOTE-01, OA-LINK-EXEC-01 等 |
| TM 层 | 6 | TM-HUB-01, TM-COND-01, TM-EXEC-01, TM-A/B/C-01 |
| SYS 模板 | 8 | 搜索框占位符、查询不足反馈、受限投影反馈等 |

### 设计规则缺口

1. **精度门/阶段门判定逻辑**：RTB Bible 有框架但缺可执行判定规则
2. **SR 层搜索结果排序规则**：多 SR 记录被同一词命中时的排序逻辑未定义
3. **Page Design Bible v1 整合**：4448 行独立文件未与各层 Page Bible 建立引用关系

---

## 提案变更

### 第零阶段：设计规则细化（前置工程）

不写文案，补齐 3 项设计规则缺口。

#### 任务 0.1：精度门/阶段门判定逻辑

- **新建文件**：`zhen_suo_gate_logic_specification_v1.md`
- **内容**：为每种 Gate Type（无门/软门/硬门）编写判定规则卡，包含判定依据、通过条件、失败反馈文案模板、3-5 个具体页面示例
- **覆盖场景**：裸词 vs 组合词区分标准、精度门阈值定义（至少几个限定词、限定词语义类型）、阶段门判定（词驱动 vs 进度驱动）

#### 任务 0.2：SR 层搜索结果排序规则

- **新建文件**：`zhen_suo_sr_sorting_rules_v1.md`
- **内容**：多 SR 记录被同一词命中时的排序维度（时间相关性、叙事阶段权重、匹配精度、Mainline Weight）、搜索结果摘要生成规则、结果簇 vs 单记录命中的判定

#### 任务 0.3：Page Design Bible 整合方案

- **策略**：保持 Page Design Bible v1 独立，各层 Page Bible 添加引用声明而非复制内容
- **具体操作**：见第六阶段

---

### 第一阶段：SR 层 6 页文案

**依赖**：第零阶段
**被依赖**：第二阶段（CL/FR 层回流验证）

SR 层是玩家最先接触的搜索结果，文案质量直接影响第一印象。

| 顺序 | Page ID | Visible Label | 主线权重 | 必须产出的 Output Terms |
|------|---------|---------------|---------|------------------------|
| 01 | SR-WX-LX-01 | 搜索记录 · 微信对话 · 林晓 | 主线必要 | `林晓`、`安宁深眠`、`门诊` |
| 02 | SR-CLM-01 | 搜索记录 · 门诊单扫描件 | 主线必要 | `LX-044-YIN`、`DNR`、`林德坤` |
| 03 | SR-MAIL-02 | 搜索记录 · 邮件 · 诊疗进度更新 | 主线必要 | `tranquil-sleep`、`复诊`、`探视` |
| 04 | SR-WX-CLINIC-01 | 搜索记录 · 微信对话 · 诊所前台 | 支撑必要 | `康复关键期`、`信号不好` |
| 05 | SR-PHT-03 | 搜索记录 · 新闻 · 南郊交通事故 | 支撑必要 | `安宁路`、`车祸`、`南郊` |
| 06 | SR-PHT-06 | 搜索记录 · 邮件 · 初诊确认 | 支撑必要 | `初诊`、`林德坤` |

**注意**：SR-CLM-01 在 Phase 1 文案稿中已有完整正文，本阶段提取到独立文件并补充 SR 层 UI 容器描述和三分法表。

- **新建文件**：`zhen_suo_phase_1_sr_copywriting_v1.md`

---

### 第二阶段：CL 层子页 + FR 层核心缺页

**依赖**：第一阶段
**被依赖**：第三阶段（AD/SA 层回流验证）

#### 2A：CL 层子页（~10 页）

| 顺序 | Page ID | Visible Label | 主线权重 |
|------|---------|---------------|---------|
| 01 | CL-ABOUT-01 | 关于安宁深眠 | 主线必要 |
| 02 | CL-SRC-01 | 源码注释残影 | 彩蛋/主线强化 |
| 03 | CL-ART-01 | 文章 01/04 · 科普基线 | P1 主线增强 |
| 04 | CL-ART-02 | 文章 02/04 · 乙酰胆碱与睡眠 | P1 主线增强 |
| 05 | CL-ART-03 | 文章 03/04 · 铺垫裂缝 | P1 主线增强 |
| 06 | CL-ART-04 | 文章 04/04 · 裂缝文章 | P1 主线增强 |
| 07 | CL-TEAM-ZH-01 | 专家介绍 · 林德坤 | 主线半必要 |
| 08 | CL-FRAG-01 | 官网碎片记录 | P2 彩蛋 |

- **新建文件**：`zhen_suo_phase_1_cl_subpages_copywriting_v1.md`

#### 2B：FR 层缺页（11 页）

| 顺序 | Page ID | Visible Label | 主线权重 |
|------|---------|---------------|---------|
| 01 | FR-HUB-01 | 患者互助社区 · 首页 | 主线必要 |
| 02 | FR-ANN-01 | 社区公告 | 主线半必要 |
| 03 | FR-THD-EXP-01 | 经验分享帖 | 支撑必要 |
| 04 | FR-USR-GH-01 | 用户记录 · gh_0314_lx | 主线半必要 |
| 05 | FR-THD-FAM-01 | 家属求助帖 | 主线半必要 |
| 06 | FR-FAM-INDEX-01 | 家属互助版块索引 | 支撑必要 |
| 07 | FR-SRH-8023-01 | 搜索结果 · 8023 | 主线半必要 |
| 08 | FR-THD-FSWLTZ-01 | 福生无量天尊相关帖 | 支撑必要 |
| 09 | FR-SRH-FSWLTZ-01 | 搜索结果 · fswltz | 支撑必要 |
| 10 | FR-SUP-QUOTE-01 | 已处理引用残影 | P1 主线增强 |
| 11 | FR-FRAG-01 | 论坛碎片记录 | P2 彩蛋 |

- **新建文件**：`zhen_suo_phase_2_fr_full_copywriting_v1.md`

---

### 第三阶段：AD 层 + SA 层缺页

**依赖**：第二阶段
**被依赖**：第四阶段（OA 层回流验证）

#### 3A：AD 层（4 页）

| 顺序 | Page ID | Visible Label | 主线权重 |
|------|---------|---------------|---------|
| 01 | AD-LOG-01 | 管理操作日志 | 主线半必要 |
| 02 | AD-TICKET-GH-01 | 处理工单 · gh_0314_lx | P1 主线增强 |
| 03 | AD-TICKET-THD-01 | 处理工单 · 帖子处理 | P1 主线增强 |
| 04 | AD-LOG-02 | 17分钟固定响应异常日志 | P1 主线增强 |

#### 3B：SA 层（6 页）

| 顺序 | Page ID | Visible Label | 主线权重 |
|------|---------|---------------|---------|
| 01 | SA-ROOT-01 | 影子档案根目录 | 主线必要 |
| 02 | SA-ARCH-8023-01 | 差异节选 · 8023 | 主线半必要 |
| 03 | SA-ARCH-SUP-01 | 差异节选 · 已处理帖 | P1 主线增强 |
| 04 | SA-LINK-01 | 深层桥接页 | 主线必要 |
| 05 | SA-FRAG-01 | 碎片记录 I | P2（Phase 5 已有，确认一致性） |
| 06 | SA-FRAG-02 | 碎片记录 III | P2（Phase 5 已有，确认一致性） |

- **新建文件**：`zhen_suo_phase_3_ad_sa_copywriting_v1.md`

---

### 第四阶段：OA 层缺页

**依赖**：第三阶段（SA-LINK-01 桥接完成）
**被依赖**：第五阶段（TM 层回流验证）

| 顺序 | Page ID | Visible Label | 主线权重 |
|------|---------|---------------|---------|
| 01 | OA-HUB-01 | OA 系统首页 | 主线必要 |
| 02 | OA-MNT-01 | 维护日志 | 支撑必要 |
| 03 | OA-IMG-01 | B2 区域图像 | 支撑必要 |
| 04 | OA-NOTE-01 | 内部便签/备忘 | 支撑必要 |
| 05 | OA-LINK-EXEC-01 | 执行接口前影 | 主线必要 |
| 06 | OA-PROC-01 | 标准操作流程 | 支撑必要 |
| 07 | OA-HR-01 | 人事记录 · 异常离岗 | P1 主线增强 |
| 08 | OA-FRAG-01 | 碎片记录 IV | P2（Phase 5 已有，确认一致性） |
| 09 | OA-FRAG-02 | 碎片记录 V | P2（Phase 5 已有，确认一致性） |

- **新建文件**：`zhen_suo_phase_4_oa_copywriting_v1.md`

---

### 第五阶段：TM 层缺页 + SYS 模板反馈文案

**依赖**：第四阶段

#### 5A：TM 层（6 页）

| 顺序 | Page ID | Visible Label | 主线权重 |
|------|---------|---------------|---------|
| 01 | TM-HUB-01 | 终局层入口 | 主线必要 |
| 02 | TM-COND-01 | 七碎片条件检查 | 主线必要 |
| 03 | TM-EXEC-01 | 三方案边界说明 | 主线必要 |
| 04 | TM-A-01 | 方案 A 执行页 | 主线必要 |
| 05 | TM-B-01 | 方案 B 执行页 | 主线必要 |
| 06 | TM-C-01 | 方案 C 执行页 | 主线必要 |

- **新建文件**：`zhen_suo_phase_4_tm_copywriting_v1.md`

#### 5B：SYS 模板反馈文案

- **新建文件**：`zhen_suo_sys_feedback_templates_v1.md`
- **内容**：8 个系统组件的标准反馈文案模板，包括查询不足结果（3-5 个变体）、受限投影记录、异常命中、碎片触发失败

---

### 第六阶段：Page Design Bible v1 整合

**依赖**：第一至第五阶段全部完成

**策略**：保持 Page Design Bible v1 独立，各层 Page Bible 添加引用声明。

**操作**：
1. 各层 Page Bible UI/UX 章节顶部添加统一引用声明
2. 消除各层 Page Bible 中与 Page Design Bible 重复的内容（布局结构图、配色方案等），替换为引用指针
3. Page Design Bible v1 添加反向引用索引
4. Content Production Master Sheet 新增 `PDB Template Ref` 列

**修改文件**：
- `7d7e1ba0-264e-4d30-8cd3-26a1199aa14f_ccb96ce4-f6fc-4a84-96c7-54afddab78c5_zhen_suo_page_bible_v_2_batch_1.md`
- `89788c63-e7cf-4c83-877f-655568a70009_3d9e65c9-15a2-4c1a-aa3d-49d174df8598_zhen_suo_page_bible_v_2_batch_2_forum_full.md`
- `22f5d17c-7cde-4aac-8ec1-9b5d9a38693d_c9464715-fa07-46bb-aed5-64379c750f8f_zhen_suo_admin_shadow_archive_ia_page_bible_v_1.md`
- `649c206a-7487-42ba-8511-05be6f73b966_zhen_suo_page_design_bible_v1.md`
- Content Production Master Sheet

---

### 第七阶段：全链路思维链验证 + 生产总表同步

**依赖**：第一至第六阶段全部完成

**验证内容**：
1. **五幕主线闭环**：逐段验证 INTRO-01 → TM-AFTER-A/B/C-01 的完整路径
2. **Trigger/Echo/Output Terms 链条**：检查死链和孤页
3. **Unified Patch 五问自检**：对每页文案执行 QA 自检
4. **Canon Bible 正典合规**：逐条检查八条红线
5. **七碎片链端到端可达性**（版本 C）
6. **三结局分歧可达性**（A/B/C）

**产出**：
- **新建文件**：`zhen_suo_full_chain_validation_report_v1.md`
- **修改文件**：Content Production Master Sheet（同步完成状态）

---

### 第八阶段：Phase 6 补厚与抛光

**依赖**：第七阶段验证通过

- 补全 P2 页面（SA-FRAG-07、CL-FRAG-01 等）
- 验证冗余链（Redundant Path）
- 全体系风格统一 pass（赵启口吻、系统口吻、角色口吻）
- 体验节奏校正（对照 Experience Bible v2）

- **新建文件**：`zhen_suo_phase_6_polish_copywriting_v1.md`

---

## 孤立 Page ID 分类（16 个）

以下 16 个 Page ID 存在于 IA Master Table 中，但未被任何文案文件引用。经分类如下：

### 索引/导航页 · UI 自动生成（无需正文）

| Page ID | 页面名称 | 分类说明 |
|---------|---------|---------|
| CL-ACAD-01 | 学术页面 | 后续批次·索引/导航页，UI自动生成 |
| CL-ARCH-01 | 档案页面 | 后续批次·索引/导航页，UI自动生成 |
| CL-ARCH-RSP-NAME-01 | 档案回复页·名称 | 后续批次·索引/导航页，UI自动生成 |
| CL-ARCH-RSP-PHX-01 | 档案回复页·Phoenix | 后续批次·索引/导航页，UI自动生成 |
| CL-HOME-FOOTER-01 | 官网页脚 | 后续批次·索引/导航页，UI自动生成 |
| CL-NEWS-INDEX-01 | 新闻索引页 | 后续批次·索引/导航页，UI自动生成 |
| CL-REV-INDEX-01 | 评论索引页 | 后续批次·索引/导航页，UI自动生成 |
| CL-TEAM-INDEX-01 | 团队索引页 | 后续批次·索引/导航页，UI自动生成 |

### 待补充正文页

| Page ID | 页面名称 | 分类说明 |
|---------|---------|---------|
| CL-TEAM-ZH-01 | 专家介绍·林德坤 | 后续批次·待补充正文（已列于第二阶段表格，需补写） |
| FR-ADMIN-LOGIN-01 | 论坛管理员登录 | 后续批次·功能页（FR层后台登录界面，非叙事核心） |
| SR-PB-01 | 搜索记录·PB | 后续批次·SR层补充 |
| TM-CORE-01 | 终局核心页 | TM-HUB-01已覆盖核心功能 |

### 结构页 · 无需正文

| Page ID | 页面名称 | 分类说明 |
|---------|---------|---------|
| IA-FB-01 | 信息架构·反馈结构 | 结构页·无需正文 |
| IA-INTRO-01 | 信息架构·引导结构 | 结构页·无需正文 |
| IA-SR-01 | 信息架构·搜索结构 | 结构页·无需正文 |
| MX-HOME-01 | 混合层首页 | 后续批次·MX层未启动 |

**结论**：以上 16 个 ID 无需立即处理。索引/导航页由 UI 自动生成；结构页不属于文案范围；其余列入后续批次规划。

---

## 假设与决策

1. **Canon Bible 为最高正典**：所有文案不得与其矛盾，时间线以 01-03/01-09/01-10 为准
2. **RTB Bible 为最高法典**：所有检索规则以其为准
3. **完整正文式文案**：每页包含触发方式、UI 容器描述、完整可装配正文、三分法表
4. **Page Design Bible 保持独立**：采用引用而非合并策略
5. **SR-CLM-01 已有文案不重写**：仅提取并补充 SR 层 UI 元素
6. **Phase 5 七碎片已有文案不重写**：仅确认与上游 Output Terms 的一致性
7. **核心圣经不修改**：Canon/Experience/RTB/Unified Patch/各层 Bible 仅引用不修改

---

## 验证步骤

### 每阶段交付标准

| 检查项 | 通过条件 |
|--------|---------|
| UI 容器标注 | 每页有明确标注且与 Page Design Bible 模板一致 |
| Output Terms 高亮 | 每页至少 1 个 Output Term 加粗 |
| 触发方式标注 | Trigger Terms 与 IA Master Table 一致 |
| 三分法表 | Trigger/Echo/Output Terms 三类均有明确值 |
| 上游可达 | 每页至少有 1 个合法上游 |
| 下游可达 | 每页至少有 1 个合法下游 |
| 语气一致性 | CL=伪善专业，FR=网民日常，AD=冰冷官僚，SA=急促残缺，OA=工程术语，TM=终结压力 |
| Canon 合规 | 不违反八条红线 |

### 全局验证标准

| 检查项 | 通过条件 |
|--------|---------|
| 主线闭环 | INTRO-01 到 TM-AFTER-A/B/C-01 完整路径无断裂 |
| 七碎片链 | 版本 C 端到端可达 |
| 三结局可达 | A/B/C 触发词、前置条件、执行反馈均完整 |
| 体验节奏 | 与 Experience Bible v2 对齐 |
| 术语一致 | Meridian Terminology Checker 通过 |

---

## 新建文件清单

| 文件名 | 阶段 |
|--------|------|
| `zhen_suo_gate_logic_specification_v1.md` | 第零阶段 |
| `zhen_suo_sr_sorting_rules_v1.md` | 第零阶段 |
| `zhen_suo_phase_1_sr_copywriting_v1.md` | 第一阶段 |
| `zhen_suo_phase_1_cl_subpages_copywriting_v1.md` | 第二阶段 |
| `zhen_suo_phase_2_fr_full_copywriting_v1.md` | 第二阶段 |
| `zhen_suo_phase_3_ad_sa_copywriting_v1.md` | 第三阶段 |
| `zhen_suo_phase_4_oa_copywriting_v1.md` | 第四阶段 |
| `zhen_suo_phase_4_tm_copywriting_v1.md` | 第五阶段 |
| `zhen_suo_sys_feedback_templates_v1.md` | 第五阶段 |
| `zhen_suo_full_chain_validation_report_v1.md` | 第七阶段 |
| `zhen_suo_phase_6_polish_copywriting_v1.md` | 第八阶段 |

## 修改文件清单

| 文件名 | 阶段 | 修改内容 |
|--------|------|---------|
| Page Bible v2 Batch 1 | 第六阶段 | 添加 PDB 引用声明 |
| Page Bible v2 Batch 2 Forum Full | 第六阶段 | 添加 PDB 引用声明 |
| Admin+SA IA+Page Bible | 第六阶段 | 添加 PDB 引用声明 |
| Page Design Bible v1 | 第六阶段 | 添加反向引用索引 |
| Content Production Master Sheet | 第七阶段 | 同步完成状态和关键词 |
