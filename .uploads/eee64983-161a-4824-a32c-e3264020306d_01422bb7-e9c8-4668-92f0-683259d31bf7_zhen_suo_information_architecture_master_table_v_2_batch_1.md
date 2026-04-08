# 《镇锁》Information Architecture Master Table v2
## Batch 1：第一�?+ 第二幕主线页面冻结稿

> **RTB Bible 引用声明**：本文档所有关键词分类、搜索触发规则与结果类型定义，均遵循《Retrieval, Trigger & Boundary Bible v1》（RTB Bible）的规范。具体规则参�?RTB Bible v1 �?3-5 章�?
>
> 本文档是《镇锁》重构后的第一批信息架构总表�? 
> 它不是页面文案，不是剧情脚本，也不是程序实现说明�? 
> 它的职责是：把页面、对象、关键词、入口、门锁、回流关系、玩家获得的认知变化全部数据库化�? 
> 本批次只覆盖�?*第一幕《她最后留下了什么�?* �?**第二幕《这家诊所在藏什么�?* 的主线必要页面与少量关键支撑页�?

> **重构说明**（2026-03-31）：原 DSK（桌面层）已废弃，10 个 DSK 记录转为 6 个 SR（搜索记录）记录。游戏启动直接进入 CL-HOME-01，所有原入口层内容通过统一搜索框触发。详见 DSK 层重构计划。

---

# 〇、编号体系说�?

## 0.1 编号系统概述

本文档采用双层编号系统：
- **IA 条目编号**：本文档内部使用的顺序编号（IA-01, IA-02...），用于文档内部索引
- **Page ID**：跨文档统一使用的页面标识符（如 SR-WX-LX-01, CL-HOME-01），用于全作一致性引�?

## 0.2 Page ID 结构规范

Page ID 遵循 `[前缀]-[子系统]-[细分]-[序号]` 的结构：

| 前缀 | 全称 | 层级/系统 | 示例 |
|------|------|-----------|------|
| **DSK** | Desktop | 桌面层 (DEPRECATED) | DSK-WX-01 (已废弃) |
| **SR** | Search Record | 搜索记录层 | SR-WX-LX-01 (微信对话·林晓) |
| **CL** | Clinic | 官网�?| CL-HOME-01 (官网首页) |
| **FR** | Forum | 论坛�?| FR-HUB-01 (论坛首页) |
| **OA** | Office Automation | OA�?| OA-MOD-02 (后续批次) |
| **TM** | TaiSui/Meridian | 太岁/子午线层 | TM-CORE-01 (后续批次) |
| **SYS** | System | 系统�?| SYS-ERR-01 (异常�? |

**完整编号映射�?*参见 [《编号系统映射指南》v1](zhen_suo_id_system_mapping_guide.md)�?

## 0.3 Visible Label �?Page ID 的映射关�?

- **Page ID**：内部唯一编号，不直接暴露给玩家，用于跨文档引�?
- **Visible Label**：玩家侧拟真编号/标题，显示在游戏界面�?

**映射示例**�?
| Page ID | Visible Label | 说明 |
|---------|---------------|------|
| SR-WX-LX-01 | 微信 · 会话列表 | 内部编号 �?玩家可见标题 |
| CL-ART-02 | 文章 02/04 · 乙酰胆碱与睡眠调�?.. | 内部编号 �?带序号的拟真标题 |
| CL-ARCH-RSP-LX-01 | 查询结果 · LX-044-YIN | 查询响应页的玩家侧显�?|

## 0.4 跨层级追踪原�?

1. **ID 不变�?*：Page ID 一旦分配，全作保持一致，不因批次更新而变�?
2. **层级隔离**：不同层级使用不同前缀（SR/CL/FR/AD/SA/OA/TM 等），避免混�?
3. **引用一致�?*：Cross Links 字段中引用的 Page ID 必须存在于全作编号体系中

---

# 一、字段标准（本批次统一使用�?

> **RTB Bible 对应**：本章字段定义与《Retrieval, Trigger & Boundary Bible v1》第 3 �?关键词分类体�?完全对应�?

## 1.1 字段定义
- **Page ID**：内部唯一编号，不直接暴露给玩家。格式为 `[前缀]-[子系统]-[细分]-[序号]`，如 SR-WX-LX-01。详�?〇、编号体系说�?�?
- **Visible Label**：玩家侧拟真编号/标题。显示在游戏界面中，采用拟真命名风格�?
  - **命名格式**：`[系统名] · [具体描述]`，如"微信 · 会话列表"
  - **序列格式**：对于系列内容，使用`[类型] [序号]/[总数] · [描述]`，如"文章 02/04 · 乙酰胆碱与睡眠调�?.."
  - **查询结果格式**：`[操作] · [对象]`，如"查询结果 · 林晓"
  - **�?Page ID 的映�?*：Visible Label �?Page ID 的玩家可见表现形式，二者一一对应
- **Act**：所属幕次�?
- **Layer**：桌�?/ 官网 / 半公开结果�?等�?
- **Content Type**：页�?/ 对话 / 邮件 / 图片 / 查询结果 / 索引页�?
- **Canon Function**：它在世界里真实承担的作用�?
- **Player Function**：它对玩家推进的作用�?
- **Must Learn**：玩家必须从这一页带走的结论�?
- **Trigger Terms**（RTB Bible §3.1）：本记录可被哪些词直接或间接命中。触发词是玩家输入后可直接命中本记录的搜索关键词�?
- **Echo Terms**（RTB Bible §3.2）：本记录用于回响、互证或延迟点亮的词；如无则�?�?。回声词是本记录向其他记录提供的关联线索�?
- **Output Terms**（RTB Bible §3.3）：本记录读完后应推动玩家继续搜索、组合或追踪的新�?对象。输出词是玩家从本记录获得的新搜索线索�?
- **Prerequisite Action**：来到这里之前必须完成的动作；可为“无”�?
- **Entry Paths**：进入本页的合法路径，不一定只有一条�?
- **Gate Type**：无�?/ 软门 / 硬门�?
- **Gate Logic**：若存在门，其现实语义是什么�?
- **Cross Links**：最关键的对照页�?
- **Redundant Path**：备用发现路径，防止单点熄火�?
- **Emotional Beat**：情绪职责�?
- **Mainline Weight**：主线必�?/ 主线半必�?/ 支撑必要 / 扩张�?
- **Estimated Read Time**：建议阅读耗时�?

## 1.2 本批次设计红�?
1. 本批次不引入 Meridian 深层结构�? 
2. 本批次不要求玩家理解太岁、RH、节点矩阵等完整术语�? 
3. 本批次必须稳定产出：**林晓是活人、诊所可疑、LX-044-YIN、论坛存�?值得去�?*  
4. 本批次不得再把单一 hover、单一源码注释、单一热区做成唯一通路�? 
5. 所有页面必须符�?Canon Bible �?Experience Bible 的既定口径：**南郊�?/ 南郊区、林德坤、Project Delta Phase III、DNR 外壳真实存在�?*

## 1.3 �?Page Bible 字段映射关系

> 本映射表用于建立 IA Master Table �?Page Bible 之间的字段对应关系，确保两套文档体系的一致性�?

| IA Master Table 字段 | Page Bible 对应字段 | 映射说明 |
|---------------------|---------------------|----------|
| **Canon Function** | **页面职责** | 描述页面在世界中的真实作用与功能定位 |
| **Must Learn** | **必须可见的主锚点** | 玩家必须从页面带走的核心结论/关键信息 |
| **Trigger Terms** | *(隐含于搜索设�?* | 本页可被搜索命中的关键词，Page Bible 中通过搜索交互设计体现 |
| **Echo Terms** | *(隐含于回流设�?* | 用于与其他页面互证的词，Page Bible 中通过跨页对照实现 |
| **Output Terms** | *(隐含于页面产�?* | 推动玩家继续搜索的新词，Page Bible 中通过页面可见锚点呈现 |
| **Gate Type** | **Tier** | 页面访问限制体系，详见下�?Gate Type �?Tier 映射�?|

### Gate Type �?Tier 映射关系�?

| Gate Type (IA Master Table) | Tier (Page Bible) | 并存关系说明 |
|----------------------------|-------------------|--------------|
| 无门 | 浅层 | 无访问限制，首次访问即可获取全部可见信息 |
| 软门 | 中层 | 存在轻度访问限制，内容可见但可能需要特定条件或二次回看才能完全理解 |
| 硬门 | 深层 | 存在明确访问限制，需要前置条件或特定操作才能解锁 |
| *(特殊)* | 彩蛋�?| 非主线必要内容，IA Master Table 中标记为"扩张"级别的内�?|

> **体系并存说明**：IA Master Table �?**Gate Type** 侧重�?访问限制的技术实�?（无/�?硬），�?Page Bible �?**Tier** 侧重�?内容层级与玩家认知深�?（浅/�?�?彩蛋）。两套体系并行使用，共同描述页面的访问特性与内容深度�?

### 关键页面属性一致性对照（示例：CL-ARCH-RSP-PHX-01�?

| 属性维�?| IA Master Table �?| Page Bible �?| 一致性检�?|
|----------|-------------------|---------------|------------|
| Page ID | CL-ARCH-RSP-PHX-01 | CL-ARCH-RSP-PHX-01 | �?一�?|
| Visible Label | 查询结果 · PHX-ALPHA | 查询结果 · PHX-ALPHA | �?一�?|
| Gate Type | 软门 | - | 映射�?Tier |
| Tier | - | 中层 | 由软门映�?|
| Mainline Weight | 主线半必�?| - | 对应中层定位 |
| Content Type | 受限投影记录�?| 官网查询结果 | �?一�?|

---

# 二、第一幕《她最后留下了什么�?

---

## IA-INTRO-01

### 基本信息

| 字段 | 内容 |
|------|------|
| **Record ID** | INTRO-01 |
| **Visible Label** | 游戏引导 · 引言 |
| **Act** | 序章（第一幕之前） |
| **Layer** | 引导页 |
| **Content Type** | 叙事引导 / 纯文字 |
| **状态** | 冻结 |

### Canon Function

在玩家接触任何游戏内容之前，建立所有必要的叙事前提：
- 玩家身份（林浩）与情感对象（林晓，24岁）
- 失联事件核心事实（2024-01-10 入院，已失联约70天）
- 物理线索（门诊单 + 手写编号 LX-044-YIN）
- 调查动机（"查清妹妹到底遭遇了什么"）
- 交互能力解释（搜索系统存在异常，非玩家技术能力）

参照《大学生登山失踪事件》引导页设计。

### Player Function

1. 让玩家在 2-3 分钟内理解"我是谁、我在找谁、为什么找、怎么找"
2. 交互教学：阅读→找关键词→搜索→发现隐藏记录→重复
3. 冷启动引导：入门提示给出两个起点词（"林晓"和编号）
4. 提供进入 CL-HOME-01 的跳转入口

### Must Learn

- 我是林浩，我妹妹林晓失联了约70天
- 她去了安宁深眠睡眠诊疗机构
- 她入院前最后一条消息是"明天去了"
- 诊所只回复模板化的"康复关键期，暂不探视"
- 我发现了她的门诊单，上面有编号 LX-044-YIN
- 安宁深眠官网的搜索系统似乎有异常
- 游戏的推进方式：阅读→找关键词→搜索→发现隐藏记录

### Trigger Terms

无（引导页不通过搜索触发，是游戏启动的默认页面）

### Echo Terms

无

### Output Terms
- `林晓`（入门提示直接给出）
- `LX-044-YIN`（入门提示直接给出）
- `安宁深眠`（正文中出现）
- `康复关键期`（正文中出现）
- `tranquil-sleep`（URL 栏与页脚可见的域名）

### Prerequisite Action

无（游戏启动默认进入）

### Entry Paths

- 游戏启动默认进入

### Gate Type

无门

### Gate Logic

无

### Cross Links

- CL-HOME-01（跳转入口，引导页的唯一出口）

### Redundant Path

无（引导页是单入口、单出口的线性页面）

### Emotional Beat

从"平静阅读"到"不安积累"到"决心行动"。玩家在读到"明天去了"和"已送达未读"时应该感到不安，在读到"搜索系统异常"时应该感到好奇和决心。

### Mainline Weight

主线必要（不读引导页则无法理解游戏前提）

### Estimated Read Time

2-3 分钟（正文约 30 秒，玩法说明约 1 分钟，跳转决策约 30 秒）

---

## IA-SR-01
### Record ID
SR-WX-LX-01

### Visible Label
搜索记录 · 微信对话 · 林晓

### Act
第一幕

### Layer
搜索记录层

### Content Type
搜索记录 / 具体对话

### Canon Function
林晓与林浩真实通信残留。时间分布必须符合 Canon Bible：林晓最后一条有效回复在入院前夜，之后只剩林浩的已送达未读消息。

### Player Function
让林晓先成为"会说话的人"，再成为消失对象；这是全作情感抓手的第一锚点。玩家通过搜索"林晓"触发此记录。

### Must Learn
- 林晓最后一次回复是入院前夜
- 她当时仍在尽量安抚哥哥
- 林浩后续的消息都没有被读
- 失联不是一时失联而是沿着明确时间轴发生的

### Trigger Terms
`林晓`、`林晓 微信`、`哥哥`

### Echo Terms
无

### Output Terms
- `明天去了`（叙事锚点）
- `到了记得报平安`（叙事锚点）
- `已送达未读`（搜索钩子→SR-PHT-06）
- `1X月/3月9日`（叙事锚点）

### Prerequisite Action
无（通过搜索框直接触发）

### Entry Paths
- 搜索框输入"林晓"等触发词

### Gate Type
无门

### Gate Logic
无

### Cross Links
- SR-PHT-06（最后消息截图）
- SR-MAIL-02（诊所模板邮件）
- SR-CLM-01（门诊单）

### Redundant Path
SR-PHT-06 提供截图回流支持

### Emotional Beat
失联感真正落地。让"妹妹失联"先于"诊所可疑"成立。

### Mainline Weight
主线必要

### Estimated Read Time
2-3 分钟

---

## IA-SR-02
### Record ID
SR-WX-CLINIC-01

### Visible Label
搜索记录 · 微信对话 · 诊所前台

### Act
第一幕

### Layer
搜索记录层

### Content Type
搜索记录 / 具体对话

### Canon Function
诊所服务端模板式应答的生活痕迹。

### Player Function
给出第一层"官方冷感"。

### Must Learn
- 林浩曾主动联系诊所
- 诊所用"康复关键期，暂不探视"隔绝家属
- 冷静与模板感与焦虑形成反差

### Trigger Terms
`诊所前台`、`安宁深眠 联系`、`康复关键期`

### Echo Terms
无

### Output Terms
- `康复关键期`（搜索钩子→SR-WX-CLINIC-01 自强化）
- `暂不探视`（叙事锚点）
- `患者服务/官方渠道`（叙事锚点）

### Prerequisite Action
无（通过搜索框直接触发）

### Entry Paths
- 搜索框输入"诊所前台"等触发词

### Gate Type
软门

### Gate Logic
内容可见但需要特定触发词才能发现，属于"知道该搜什么才能找到"

### Cross Links
- SR-MAIL-02
- CL-HOME-01
- CL-ARCH-01

### Redundant Path
诊所官网邮件与门诊单形成语义回声

### Emotional Beat
把"不安"从亲情层转向机构层。

### Mainline Weight
支撑必要

### Estimated Read Time
1 分钟

---

## IA-SR-03
### Record ID
SR-MAIL-02

### Visible Label
搜索记录 · 邮件 · 诊疗进度更新

### Act
第一幕

### Layer
搜索记录层

### Content Type
搜索记录 / 具体邮件

### Canon Function
由诊所自动系统在深夜定时发出的安抚模板邮件。

### Player Function
作为游戏官网的第一自然跳转入口；同时给出"凌晨 02:47 发送的模板化安抚"这一异常质感。

### Must Learn
- 诊所确实在"主动汇报"
- 报告措辞非常干净非常无效
- 发送时间不对劲
- 邮件内网址值得点开

### Trigger Terms
`tranquil-sleep`、`诊疗进度更新`、`service@tranquil-sleep.com`

### Echo Terms
无

### Output Terms
- `www.tranquil-sleep.com`（搜索钩子→CL-HOME-01）
- `深度康复阶段`（叙事锚点）
- `患者服务中心`（叙事锚点）
- `南郊医疗研究中心`（弱搜索钩子→CL-HOME-01）

### Prerequisite Action
无（通过搜索框直接触发）

### Entry Paths
- 搜索框输入"tranquil-sleep"等触发词

### Gate Type
无门

### Gate Logic
无

### Cross Links
- CL-HOME-01
- SR-WX-CLINIC-01
- SR-CLM-01

### Redundant Path
门诊单也能将玩家带到官网，但邮件链接仍应是最自然主入口

### Emotional Beat
"这封邮件越正常越不对。"

### Mainline Weight
主线必要

### Estimated Read Time
1-2 分钟

---

## IA-SR-04
### Record ID
SR-PHT-03

### Visible Label
搜索记录 · 照片 · 诊所宣传页

### Act
第一幕

### Layer
搜索记录层

### Content Type
搜索记录 / 单张图片详情

### Canon Function
林晓主动将诊所视为"可能的希望"。

### Player Function
建立诊所与林晓之间的主动关系。

### Must Learn
- 林晓自己认真考虑过这家诊所
- 她对治疗抱有期待
- 诊所的宣传页在视觉上足够专业可信

### Trigger Terms
`诊所宣传`、`DNR`、`安宁深眠 宣传`

### Echo Terms
无

### Output Terms
- `安宁深眠`
- `我想试试`（叙事锚点）
- `DNR`（搜索钩子→FR-THD-EXP-01/CL）
- `诊所宣传关键词`（仅弱提示）

### Prerequisite Action
无（通过搜索框直接触发）

### Entry Paths
- 搜索框输入"诊所宣传"等触发词

### Gate Type
软门

### Gate Logic
需要玩家主动搜索特定词才能发现

### Cross Links
- CL-HOME-01
- SR-MAIL-02

### Redundant Path
官网首页会回响宣传物的视觉风格

### Emotional Beat
希望感。它越真实，后面坍塌才越痛。

### Mainline Weight
支撑必要

### Estimated Read Time
30-45 秒

---

## IA-SR-05
### Record ID
SR-PHT-06

### Visible Label
搜索记录 · 照片 · 最后一条消息

### Act
第一幕

### Layer
搜索记录层

### Content Type
搜索记录 / 单张图片详情

### Canon Function
林浩最后试图接她、等她、找她的视觉定格。

### Player Function
把"最后一次联系"固定成视觉锚点。

### Must Learn
- 最后消息带着行动意图
- 这条消息与未读状态说明失联已久
- 这是哥哥视角下最无法结束的一帧

### Trigger Terms
`最后消息`、`已送达未读`、`我来接你`

### Echo Terms
无

### Output Terms
- `我来接你/到了记得报平安`（叙事锚点）
- `已送达未读`（搜索钩子→SR-WX-LX-01 自强化）

### Prerequisite Action
无（通过搜索框直接触发）

### Entry Paths
- 搜索框输入"最后消息"等触发词

### Gate Type
软门

### Gate Logic
需要玩家主动搜索特定词才能发现

### Cross Links
- SR-WX-LX-01
- 结局 A/C 终局回响文本

### Redundant Path
微信正文与截图必须双向印证

### Emotional Beat
为全作埋下最重要的一句私人情绪回声。

### Mainline Weight
支撑必要

### Estimated Read Time
30-45 秒

---

## IA-SR-06
### Record ID
SR-CLM-01

### Visible Label
搜索记录 · 门诊单扫描件

### Act
第一幕

### Layer
搜索记录层

### Content Type
搜索记录 / 可翻面文档对象

### Canon Function
真实就诊单据，包含患者名、就诊信息、主治医师、档案编号。

### Player Function
提供第一幕最关键的主线推进器：LX-044-YIN。

### Must Learn
- 林晓确实入院
- 主治医师是林德坤
- 诊所不是传闻
- 背面编号值得被拿去查

### Trigger Terms
`门诊单`、`林晓 门诊`、`LX-044-YIN`

### Echo Terms
无

### Output Terms
- `LX-044-YIN`（搜索钩子→CL-ARCH-RSP-LX-01）
- `林德坤`（搜索钩子→CL-TEAM-LD-01）
- `就诊日期`（叙事锚点）
- `顽固性失眠症`（叙事锚点）

### Prerequisite Action
无（通过搜索框直接触发）

### Entry Paths
- 搜索框输入"门诊单"等触发词

### Gate Type
无门

### Gate Logic
无

### Cross Links
- CL-ARCH-01
- CL-TEAM-LD-01
- SR-MAIL-02

### Redundant Path
LX-044-YIN 本体以门诊单为最稳定主来源

### Emotional Beat
把调查从"担心"转成"有东西可查"。

### Mainline Weight
主线必要

### Estimated Read Time
1 分钟


---

# 三、第二幕《这家诊所在藏什么�?

---

## IA-11
### Record ID
CL-HOME-01

### Visible Label
官网 · 首页

### Act
第一幕

### Layer
官网

### Content Type
站点首页

### Canon Function
安宁深眠的外部合法门面。它必须足够专业可信，才能解释为什么林晓会来，为什么普通人会信�?

### Player Function
让玩家体验“表面太正常”；并开始布下措辞裂缝、数字裂缝、气质裂缝�?

### Must Learn
- 诊所在公开层面非常像真机构�? 
- 这种专业感不是廉价伪造�? 
- 正因为它足够真，细小裂缝才值得警惕�? 
- 官网还不是答案，但绝不是空壳
- 统一搜索框是游戏唯一核心交互入口

### Trigger Terms
- 安宁深眠  
- tranquil-sleep  
- 睡眠重建  
- 南郊医疗研究中心

### Echo Terms
�?

### Output Terms
- 关于我们  
- 专家团队  
- DNR 疗法  
- 患者评�? 
- 新闻动�? 
- 专家专栏  
- 档案查询  
- FAQ

### Prerequisite Action
无（游戏启动默认进入）

### Entry Paths
- 游戏启动默认进入
- SR-MAIL-02 链接  
- 后续地址栏访�?

### Gate Type
无门

### Gate Logic
�?

### Cross Links
第二幕全部页�?

### Redundant Path
任何子页面都应可返回首页，首页作为“官方总索引”必须始终稳定存在�?

### Emotional Beat
“这地方太像真的了。�?

### Mainline Weight
主线必要

### Estimated Read Time
2-3 分钟

---

## IA-12
### Record ID
CL-TEAM-INDEX-01

### Visible Label
专家团队 · 索引�?

### Act
第二�?

### Layer
官网

### Content Type
索引�?

### Canon Function
把钟长明与林德坤纳入可信医疗机构叙事，同时为后续的裂缝页（学术记录、专栏）提供入口�?

### Player Function
让玩家从“机构”过渡到“人”；并把“林德坤是谁”与“钟长明是谁”放入可继续查询的状态�?

### Must Learn
- 诊所有明确的人物面孔与学术背书�? 
- 林德坤不是随机名字，而是主治医生�? 
- 钟长明不是空壳院长�?

### Trigger Terms
- 钟长�? 
- 林德�?

### Echo Terms
�?

### Output Terms
- 学术成果  
- 专栏文章  
- 神经内科主任  
- 学术继承�?

### Prerequisite Action
�?CL-HOME-01 点击进入

### Entry Paths
官网导航

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- CL-TEAM-ZH-01  
- CL-TEAM-LD-01  
- SR-CLM-01

### Redundant Path
团队页中的人物名字也应在站内搜索 / 页面结构中有回声，避免只靠导航进入�?

### Emotional Beat
“这不是匿名黑站，这里的人都像真的。�?

### Mainline Weight
主线半必�?

### Estimated Read Time
1-2 分钟

---

## IA-13
### Record ID
CL-TEAM-ZH-01

### Visible Label
专家团队 · 钟长�?

### Act
第二�?

### Layer
官网

### Content Type
人物�?

### Canon Function
钟长明的公开学术人格。必须让玩家相信：他是真权威，而不是民科壳子�?

### Player Function
为后续“这么真的人为什么会做出这样的系统”埋下基础；同时通过学术成果入口埋入第一层裂缝�?

### Must Learn
- 钟长明确实有真学术地位�? 
- 他的权威性本身是真实构成的一部分�? 
- 真问题不是“他有没有本事”，而是“他拿本事做了什么”�?

### Trigger Terms
- 钟长�? 
- 学术成果  
- 睡眠神经科学

### Echo Terms
�?

### Output Terms
- 学术数据�? 
- 已撤稿记录（通过跳页产出�?

### Prerequisite Action
�?CL-TEAM-INDEX-01 进入

### Entry Paths
人物卡点�?

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- CL-ACAD-01（学术成果页，后续批次补写）

### Redundant Path
主页或新闻页中也可再次提到钟长明，形成公信力回响�?

### Emotional Beat
建立“真正危险的人往往不是假专家”的质感�?

### Mainline Weight
支撑必要

### Estimated Read Time
1-2 分钟

---

## IA-14
### Record ID
CL-TEAM-LD-01

### Visible Label
专家团队 · 林德�?

### Act
第二�?

### Layer
官网

### Content Type
人物�?

### Canon Function
林德坤的公开职业外壳与专栏入口页。它必须和门诊单信息严格一致�?

### Player Function
把门诊单上的医生名转成可继续追踪的人物；同时把玩家导向专栏区�?

### Must Learn
- 林德坤确实存在于这家机构的正式结构中�? 
- 门诊单与官网能对上�? 
- 专栏是一个值得进入的次级信息层�?

### Trigger Terms
- 林德�? 
- 专栏  
- 神经内科主任

### Echo Terms
�?

### Output Terms
- 专家专栏  
- 文章 01-04

### Prerequisite Action
�?CL-TEAM-INDEX-01 进入，或从门诊单对人名产生兴趣后主动寻找

### Entry Paths
- 团队页点�? 
- 站内导航  
- 站内搜索（后续若做）

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- SR-CLM-01  
- CL-ART-INDEX-01

### Redundant Path
专栏区首页必须能反向看见林德坤名字，形成互证�?

### Emotional Beat
“这个名字终于不是纸面上的一个签名了。�?

### Mainline Weight
主线半必�?

### Estimated Read Time
1-2 分钟

---

## IA-15
### Record ID
CL-REV-INDEX-01

### Visible Label
患者评�?· 列表�?

### Act
第二�?

### Layer
官网

### Content Type
列表�?

### Canon Function
20% 真康复者口�?+ 精心维护过的评价体系。它是真实与谎言混合后最有杀伤力的公共层�?

### Player Function
让玩家第一次系统性感受到：这里不是简单“有问题”，而是“有一整套口碑表面”�?

### Must Learn
- 评价整体看起来过于干净�? 
- 少数 ID、措辞、状态会显得格格不入�? 
- 这里藏着第一条被删除的公开层残影�?

### Trigger Terms
- 患者评�? 
- 康复  
- DNR 体验

### Echo Terms
�?

### Output Terms
- gh_0314_lx  
- 已完成疗�? 
- 已注销账号回复

### Prerequisite Action
�?CL-HOME-01 进入

### Entry Paths
官网导航

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- CL-REV-17  
- FR-USR-GH-01（后续批次）

### Redundant Path
档案查询与论坛层也会回响 gh_0314_lx，保证它不是单点发现�?

### Emotional Beat
“这里的正常反而有点吓人。�?

### Mainline Weight
主线必要

### Estimated Read Time
3-5 分钟

---

## IA-16
### Record ID
CL-REV-17

### Visible Label
评价 17/24 · gh_0314_lx

### Act
第二�?

### Layer
官网

### Content Type
列表中关键条�?/ 半展开详情

### Canon Function
林晓曾公开留下的痕迹之一。它既必须像普通评价，又必须在细看时显出不自然�?

### Player Function
给出“这�?ID 不像普通用�?ID”的第一击；并通过已注销回复建立“有人被处理过”�?

### Must Learn
- gh_0314_lx 不是普通随�?ID�? 
- 这条评价与“完整疗程”状态一起，会引人不安�? 
- 回复者账号已注销，说明这里发生过删除链�?

### Trigger Terms
- gh_0314_lx  
- 祝你早日康复（弱�?

### Echo Terms
�?

### Output Terms
- gh_0314_lx  
- 已注销账号  
- 祝你早日康复  
- 论坛用户影子（通过后续设计支持�?

### Prerequisite Action
打开评价列表并读到关键条�?

### Entry Paths
- CL-REV-INDEX-01  
- 站内锚点跳转（若后续支持�?

### Gate Type
无门（可做二段展开，但不能过度重）

### Gate Logic
若保留“展开”动作，它必须是自然阅读行为，而不是谜题机关�?

### Cross Links
- FR-USR-GH-01
- SR-WX-LX-01  
- SR-CLM-01

### Redundant Path
gh_0314_lx 必须在论坛层能再次被查到，确保玩家即使没在此处深挖，也会在后续认出它�?

### Emotional Beat
“她来过，而且有人在她消失前后对她说过话。�?

### Mainline Weight
主线必要

### Estimated Read Time
1-2 分钟

---

## IA-17
### Record ID
CL-NEWS-INDEX-01

### Visible Label
新闻动�?· 列表�?

### Act
第二�?

### Layer
官网

### Content Type
新闻列表

### Canon Function
机构正面公关外层。它必须以高度正常的媒体叙事强化合法感�?

### Player Function
给出“诊所在公开社会里被怎样包装”的证据，并为后续车祸新�?资本�?作者署名异常埋点�?

### Must Learn
- 诊所不只是一个小机构，而是被媒体、资本、地方结构看见的对象�? 
- 正面报道本身不是安全感，反而是后续反查的材料�?

### Trigger Terms
- 新闻  
- 安宁深眠  
- 资本路径  
- 荣誉认证

### Echo Terms
�?

### Output Terms
- 车祸新闻条目  
- 作者名  
- 上市 / 资本路径等词

### Prerequisite Action
�?CL-HOME-01 进入

### Entry Paths
官网导航

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- CL-NEWS-CRASH-01  
- 后续 EXT-ARCHIVE-*（外部快照，后续批次�?

### Redundant Path
车祸类线索后续必须在 OA/HR 中被重新点亮，避免新闻页单独悬空�?

### Emotional Beat
让“社会承认度”成为一种反向恐惧�?

### Mainline Weight
主线半必�?

### Estimated Read Time
2-3 分钟

---

## IA-18
### Record ID
CL-NEWS-CRASH-01

### Visible Label
新闻 04/07 · 高新区安宁路交通事�?

### Act
第二�?

### Layer
官网

### Content Type
具体新闻�?

### Canon Function
对外看是短新闻，对内看是“被洗白进本地资讯流里的异常死亡背景噪音”�?

### Player Function
在第二幕只承担“可疑但看不透”的作用；真正意义在第四�?OA/HR 回流时才被点亮�?

### Must Learn
- 安宁路附近曾有一起简短、冷漠、缺细节的事故报道�? 
- 这则新闻值得被记住，即使现在看不懂�? 
- 官网会把这种内容放在正常新闻流里，说明它没有显得格格不入�?

### Trigger Terms
- 安宁�? 
- 交通事�? 
- 南郊�? 
- 2022�?1�?

### Echo Terms
�?

### Output Terms
- 安宁�? 
- 2022-11  
- 一死一重伤（视统一口径而定�?

### Prerequisite Action
从新闻列表进�?

### Entry Paths
CL-NEWS-INDEX-01 点击

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- OA-MOD-02（HR�? 
- FR-THD-* 转介/失踪线（后续批次�?

### Redundant Path
后续 HR 页必须明确重新打亮这条新闻，否则它在第二幕只是噪音�?

### Emotional Beat
“我现在记下它，但我还不知道它怎么拼进去。�?

### Mainline Weight
支撑必要

### Estimated Read Time
1 分钟

---

## IA-19
### Record ID
CL-ART-INDEX-01

### Visible Label
专家专栏 · 列表�?

### Act
第二�?

### Layer
官网

### Content Type
文章索引�?

### Canon Function
林德坤对外的专业人格出口。四篇专栏必须整体看起来像真实睡眠科普，而不是谜题菜单�?

### Player Function
为后续“文章标题首字”“隐藏段落”“语气突变”建立进入路径，但在第二幕只先完成“这里有值得细读的东西”�?

### Must Learn
- 林德坤写过四篇文章�? 
- 文章数量有限，可遍历�? 
- 这里不是纯介绍页，而是能继续挖的区块�?

### Trigger Terms
- 专栏  
- 林德�? 
- 失眠科普

### Echo Terms
�?

### Output Terms
- 文章 01-04  
- 文章标题首字可被未来利用（第二幕只弱感知�?

### Prerequisite Action
�?CL-TEAM-LD-01 或导航进�?

### Entry Paths
- 人物页进�? 
- 官网导航进入

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- CL-ART-02  
- CL-ART-04  
- OA-MOD-05（后�?JiuKu 回流�?

### Redundant Path
林德坤人物页与导航都可进入，防止单一路径�?

### Emotional Beat
让玩家产生“这位医生应该会说更多”的期待�?

### Mainline Weight
主线半必�?

### Estimated Read Time
1 分钟

---

## IA-20
### Record ID
CL-ART-02

### Visible Label
文章 02/04 · 乙酰胆碱与睡眠调节的最新研究进�?

### Act
第二�?

### Layer
官网

### Content Type
具体文章�?

### Canon Function
一篇表层正常、深层埋入受限投影段落的专栏文章。它是林德坤良心裂缝的前期预埋点�?

### Player Function
让玩家第一次明确感知：这家官网不是所有内容都按同一公开规则呈现；有的地方被故意压住了�?

### Must Learn
- 这篇文章整体专业正常�? 
- 中间有一段被系统遮罩成受限投影�? 
- “系统里有被压住的信息”开始从论坛影子扩散到官网本体�?

### Trigger Terms
- 乙酰胆碱  
- 睡眠调节  
- 受限内容（弱�?

### Echo Terms
�?

### Output Terms
- 受限投影段落  
- RH / 适度痛苦输入等概念的极弱前影（若本稿后续保留�?

### Prerequisite Action
�?CL-ART-INDEX-01 进入

### Entry Paths
文章列表点击

### Gate Type
软门

### Gate Logic
内容可见结构，但正文被系统分层遮罩压住；这不是“不给玩家看”，而是“官网内部存在分级可见性”�?

### Cross Links
- OA 层真实资料（后续批次�? 
- 林德坤角色裂缝线

### Redundant Path
隐藏段落的存在感也应在其他文章或页面被微弱呼应，避免成为一次性奇观�?

### Emotional Beat
“连官网自己的文章都在对某些内容打码。�?

### Mainline Weight
主线半必�?

### Estimated Read Time
2-4 分钟

---

## IA-19a
### Record ID
CL-ART-01

### Visible Label
文章 01/04 · 深度睡眠的科学：认识 DNR 疗法

### Act
第二�?

### Layer
官网

### Content Type
具体文章�?

### Canon Function
专栏系列首篇，建立官�?专家科普"的可信度基线�?

### Player Function
让玩家认为这只是普通医疗科普文章，为后�?CL-ART-02/04 的裂缝建立对照锚点�?

### Must Learn
- 官网有正经科普内�?
- 专栏系列存在

### Trigger Terms
- 通过 CL-ART-INDEX-01 导航进入

### Echo Terms
�?

### Output Terms
- 专栏系列存在
- 继续浏览其他文章

### Prerequisite Action
进入官网专栏索引

### Entry Paths
- CL-ART-INDEX-01

### Gate Type
�?

### Gate Logic
�?

### Result Type
正常公开投影

### Cross Links
- CL-ART-02
- CL-ART-04

### Redundant Path
导航与专栏索引均可进入�?

### Emotional Beat
平静、可�?

### Mainline Weight
支撑必要

### Estimated Read Time
2-3 分钟

> **状态：已完成。** 完整正文见 phase_1_cl_subpages_copywriting_v1.md。

---

## IA-19b
### Record ID
CL-ART-03

### Visible Label
文章 03/04 · DNR 疗法临床疗效报告

### Act
第二�?

### Layer
官网

### Content Type
具体文章�?

### Canon Function
专栏系列第三篇，�?CL-ART-02 共同构建科普可信度，�?CL-ART-04 的语气裂缝做铺垫�?

### Player Function
维持"正常科普"节奏，使 CL-ART-04 的转折更具冲击力�?

### Must Learn
- 专栏还在继续
- 官网科普内容看起来正�?

### Trigger Terms
- 通过 CL-ART-INDEX-01 导航进入

### Echo Terms
�?

### Output Terms
- 继续浏览其他文章

### Prerequisite Action
进入官网专栏索引

### Entry Paths
- CL-ART-INDEX-01

### Gate Type
�?

### Gate Logic
�?

### Result Type
正常公开投影

### Cross Links
- CL-ART-02
- CL-ART-04

### Redundant Path
导航与专栏索引均可进入�?

### Emotional Beat
平静、可�?

### Mainline Weight
支撑必要

### Estimated Read Time
2-3 分钟

> **状态：已完成。** 完整正文见 phase_1_cl_subpages_copywriting_v1.md。

---

## IA-21
### Record ID
CL-ART-04

### Visible Label
文章 04/04 · 苦于失眠的你，可能从未真正休息过

### Act
第二�?

### Layer
官网

### Content Type
具体文章�?

### Canon Function
四篇专栏中最晚露出裂缝的一篇。结尾语气转折、加粗字与未来口令语义都必须符合 Canon Bible 口径�?

### Player Function
在第二幕先完成“语气突然不对”的感知；完整的 TaiYi 语义在第四幕才被真正拼完�?

### Must Learn
- 文章前文正常，尾段突然像在对谁说话�? 
- 加粗字不是普通排版�? 
- 林德坤在用学术外壳包着某种求救或转向�?

### Trigger Terms
- 苦于失眠  
- 文章结尾  
- �?/ �?/ �?/ 苦（不要求第二幕立刻全懂�?

### Echo Terms
�?

### Output Terms
- 太乙救苦（半成形�? 
- “继续往下找”的语义  
- 林德坤裂缝感

### Prerequisite Action
�?CL-ART-INDEX-01 进入

### Entry Paths
文章列表点击

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- OA-MOD-05 / OA-MOD-06（后续批次）  
- CL-ART-02

### Redundant Path
系统备注、图像档案等后续必须把这一页重新点亮，否则加粗字会沦为作者谜语�?

### Emotional Beat
“有人在一篇科普文章的最后，突然不想再装下去了。�?

### Mainline Weight
主线必要（第二幕中为半理解，第四幕中完成回流�?

### Estimated Read Time
2-4 分钟

---

## IA-22
### Record ID
CL-ARCH-01

### Visible Label
档案查询 · 输入�?

### Act
第二�?

### Layer
官网

### Content Type
功能�?/ 搜索入口

### Canon Function
诊所对外提供的患者档案查询系统。它是全作最关键的“搜索驱动器”之一，必须像一台真实可查询系统，而不是谜题箱�?

### Player Function
把第一幕拿到的编号、名字、关键词转化成可执行调查动作�?

### Must Learn
- 这里接受输入，且输入是有区别的�? 
- 查“名字”和查“编号”会得到不同层级反馈�? 
- 这是玩家第一次明确感到：词语可以被拿去试、拿去搜、拿去撞系统�?

### Trigger Terms
输入驱动型页面，本页本身不被搜；它容纳后续查询词

### Echo Terms
�?

### Output Terms
- 林晓查询响应  
- LX-044-YIN 查询响应  
- PHX-ALPHA 查询响应  
- 物料类词响应  
- TaiYiJiuKu 终局前影

### Prerequisite Action
�?CL-HOME-01 或导航进�?

### Entry Paths
官网导航

### Gate Type
无门

### Gate Logic
�?

### Cross Links
- CL-ARCH-RSP-LX-01  
- CL-ARCH-RSP-NAME-01  
- CL-ARCH-RSP-PHX-01  
- CL-FAQ-09

### Redundant Path
编号查询是第一幕主抓手的最佳落点，必须保证路径极稳�?

### Emotional Beat
“我终于能把手里的东西拿去试了。�?

### Mainline Weight
主线必要

### Estimated Read Time
不定（交互型�?

---

## IA-23
### Record ID
CL-ARCH-RSP-NAME-01

### Visible Label
查询结果 · 林晓

### Act
第二�?

### Layer
官网 / 查询结果�?

### Content Type
搜索结果�?

### Canon Function
系统承认“有这个人”，但拒绝给出实质内容；这符合诊所对已入院特殊患者的对外遮罩逻辑�?

### Player Function
让玩家确认：名字有效，但系统在挡�?

### Must Learn
- 林晓不是真的“查无此人”�? 
- 系统用“档案迁移处理中”这种行政说法挡住了她�? 
- 我手里那个编号会更重要�?

### Trigger Terms
- 林晓

### Echo Terms
�?

### Output Terms
- 档案迁移处理�? 
- 联系服务热线（若保留�?

### Prerequisite Action
�?CL-ARCH-01 输入“林晓�?

### Entry Paths
查询结果跳转

### Gate Type
软门

### Gate Logic
系统承认记录存在，但以流程性理由拒绝展示详情�?

### Cross Links
- SR-MAIL-02  
- SR-CLM-01  
- CL-ARCH-RSP-LX-01

### Redundant Path
名字查得到但不给看，正是把玩家推向编号查询的软引导�?

### Emotional Beat
“她在系统里，但你碰不到她。�?

### Mainline Weight
主线必要

### Estimated Read Time
30 �?

---

## IA-24
### Record ID
CL-ARCH-RSP-LX-01

### Visible Label
查询结果 · LX-044-YIN

### Act
第二�?

### Layer
官网 / 查询结果�?

### Content Type
错误结果�?/ 异常�?

### Canon Function
林晓档案的特殊处理与异常结构在外层系统中的第一次可见崩口。错误页不是单纯报错，而是渲染层承受不了这个对象的部分外溢�?

### Player Function
这是第二幕最关键的“深层异常证据”之一。它告诉玩家：这个编号不是普通档案�?

### Must Learn
- LX-044-YIN 触发的不是普通查询结果�? 
- 系统内部有异常层�? 
- 这个对象的特殊性远超“普通患者记录被隐藏”�?

### Trigger Terms
- LX-044-YIN

### Echo Terms
�?

### Output Terms
- debug 注释  
- signal overflow / anchor node 等技术残语（最终版本以统一口径为准�? 
- render layer 异常

### Prerequisite Action
�?CL-ARCH-01 输入 LX-044-YIN

### Entry Paths
查询结果跳转

### Gate Type
软门

### Gate Logic
系统并非简单拒绝，而是对这个对象的处理溢出了表层渲染规则�?

### Cross Links
- CL-REV-17  
- 后续 OA / 节点概念�? 
- 林晓信号强度系统

### Redundant Path
论坛层与系统残影层必须后续再度证实这个编号异常，避免本页显得像纯猎奇错误页�?

### Emotional Beat
“这个编号碰到系统时，系统自己先抖了一下。�?

### Mainline Weight
主线必要

### Estimated Read Time
30-60 �?

---

## IA-25
### Record ID
CL-ARCH-RSP-PHX-01

### Visible Label
查询结果 · PHX-ALPHA

### Act
第二�?

### Layer
官网 / 查询结果�?

### Content Type
受限投影记录�?

### Canon Function
PHX-ALPHA 是诊所内部特殊处理序列标记，外层系统对这个词的处理更接近“踩到不该问的东西”�?

### Player Function
给玩家一个极重要的“可带走的新词”，用于后续论坛/OA/系统层回流�?

### Must Learn
- PHX-ALPHA 不是无效词，而是内部标签词（受限投影）�?
- 我刚刚不是随便乱试到了一个彩蛋，而是试到了系统不想让我问的标签�?
- **关键边界**：输�?PHX-ALPHA **能触发此�?*（系统识别到该内部标签），但此页**不确�?PHX-ALPHA 的完整对象存�?*——只返回受限投影/摘要信息，而非完整档案�?

> **语义澄清**�?
> - "PHX-ALPHA 能触发此�? = 输入词命中了内部对象�?Trigger Terms，系统识别到该标�?
> - "此页不确�?PHX-ALPHA 完整存在" = 返回的是受限投影记录，而非完整对象档案
> - 这与"查询不足"的区别：查询不足是输入词过于宽泛无法定位任何对象；受限投影是已定位对象但只能返回投影�?

### Trigger Terms
- PHX-ALPHA

### Echo Terms
�?

### Output Terms
- 受限投影记录
- 需补充语境提示
- PHX-ALPHA（强化为主线对象�?

### Prerequisite Action
玩家先在其他页看到此词，或通过扩张调查获得后再来输�?

### Entry Paths
查询结果跳转

### Gate Type
软门

### Gate Logic
外层系统识别该标签，但不允许解释，只留下"你碰到了内部标记"的痕迹�?

> **与查询不足的边界**�?
> - 此页�?Gate Type �?软门"，意味着玩家已用 PHX-ALPHA 命中了内部对象的 Trigger Terms
> - 若输入过于宽泛的词（�?项目"�?档案"），则返�?查询不足"，属于无�?软门之间的泛化反�?
> - "受限投影"的前提是输入已识别；"查询不足"的前提是输入无法识别具体对象

### Cross Links
- CL-ARCH-RSP-LX-01  
- 后续论坛 / OA 特殊处理�?

### Redundant Path
PHX-ALPHA 必须在别处至少再出现一次，不能只存在于输入框异响�?

### Emotional Beat
“我刚刚踩中了系统的内部词汇。�?

### Mainline Weight
主线半必�?

### Estimated Read Time
30 �?

---

## IA-26
### Record ID
CL-FAQ-09

### Visible Label
常见问题 09/09 · 有没有患者交流渠道？

### Act
第二�?

### Layer
官网

### Content Type
FAQ 条目�?/ 列表关键�?

### Canon Function
诊所半承认患者社区存在，但不主动将其作为显眼公开入口。这符合其“需要口碑、又不想完全失控”的结构�?

### Player Function
论坛入口的一个主路径，但不能再是唯一主路径�?

### Must Learn
- 诊所有患者互助社区�? 
- 这个社区不是站在首页中央的大按钮�? 
- 官方在提，但提得很克制，像不太想让你真去�?

### Trigger Terms
- 患者互助社�? 
- 交流渠道  
- 论坛

### Echo Terms
�?

### Output Terms
- forum.tranquil-sleep.com/bbs（或等价论坛域）

### Prerequisite Action
阅读 FAQ 页，停留到相关条�?

### Entry Paths
- 官网导航  
- 站内搜索（后续如支持�? 
- 从别处看到“患者社区”后主动回访 FAQ

### Gate Type
软门

### Gate Logic
官方不主动大张旗鼓展示，但确实留下痕迹。若保留 hover 显示 URL，它只能作为一种自然增强，而非唯一发现机制�?

### Cross Links
- FR-HUB-01（后续批次）  
- CL-SRC-01  
- CL-REV-17

### Redundant Path
论坛入口还必须至少由以下对象中的一项提供冗余：  
- 评价区用户影�? 
- 源码中的 bbs_admin  
- 档案查询或页面残影中的论坛语�?

### Emotional Beat
“官方嘴上说维护中，但像是故意让我知道这地方存在。�?

### Mainline Weight
主线必要

### Estimated Read Time
30-60 �?

---

## IA-27
### Record ID
CL-SRC-01

### Visible Label
页面源码 · 维护注释

### Act
第二�?

### Layer
官网 / 源码视图

### Content Type
辅助视图 / 技术残留页

### Canon Function
赵启在官网维护层留下的低可见度痕迹。它是真实技术维护残留，不是第四面墙提示�?

### Player Function
提供论坛管理员对象、维护日期与“有人在这里留过手”的证据，但不能再承担唯一主线入口职责�?

### Must Learn
- bbs_admin 是真实存在的管理对象�? 
- 2024-03-19 这个日期值得记（元数据时间，用于建立系统维护真实感）�? 
- 官网不是全封闭光滑表面，有维护者留下过痕迹�?

> **时间精度说明**：`2024-03-19` 属于元数据时间（Metadata Time），是页面维护日志日期，不受叙事时间精度规则限制。参�?RTB Bible v1 §8.1�?

### Trigger Terms
- bbs_admin  
- last maintained  
- 2024-03-19  
- build-tag（若统一口径保留�?

### Echo Terms
�?

### Output Terms
- bbs_admin  
- 维护日期  
- mnt / 维护语义  
- 赵启存在感（弱）

### Prerequisite Action
玩家主动点击“查看页面源码”类入口，或通过系统菜单呼出

### Entry Paths
- 页脚按钮  
- 浏览器右键菜单模�? 
- 开发者模式入口（若后续做拟真�?

### Gate Type
软门

### Gate Logic
这是低可见技术视图，不是系统禁区；但普通玩家也不一定会第一时间看它�?

### Cross Links
- FR-ADMIN-LOGIN-01（后续批次）  
- CL-FAQ-09  
- OA 维护语义�?

### Redundant Path
bbs_admin 必须还有别的出现或强化方式，避免源码页再次变成唯一解�?

### Emotional Beat
“这里有人在表层下面动过手，而且他不想把所有痕迹抹干净。�?

### Mainline Weight
主线半必�?

### Estimated Read Time
1 分钟

---

## IA-28
### Record ID
CL-HOME-FOOTER-01

### Visible Label
首页页脚 · Meridian Life Sciences

### Act
第二�?

### Layer
官网

### Content Type
页脚对象 / 边缘信息

### Canon Function
Meridian 在第一部中的最低可见度阴影。它只证明“这家诊所背后有更大的结构”，不承担本幕主推进�?

### Player Function
给敏感玩家一个“这家机构不只是本地诊所”的早期阴影；但不能把注意力从论坛主出口上吸走�?

### Must Learn
- 诊所背后可能有更大的资本 / 组织结构�? 
- 这个名字值得记住，但现在还不是主追对象�?

### Trigger Terms
- Meridian  
- Meridian Life Sciences

### Echo Terms
�?

### Output Terms
- Meridian

### Prerequisite Action
浏览到页�?

### Entry Paths
首页滚动到底

### Gate Type
软门

### Gate Logic
这是公开留名但不被强调的对象。它存在，但当前不应成为单幕最强引力�?

### Cross Links
- 后续 MX-HOME-01（后续批次）  
- 新闻资本�?

### Redundant Path
若玩家不记下 Meridian，不影响第二幕主线闭合�?

### Emotional Beat
“这地方背后可能不只是一家医院。�?

### Mainline Weight
扩张

### Estimated Read Time
10-20 �?

---

## IA-29
### Record ID
CL-ABOUT-01

### Visible Label
关于安宁深眠

### Act
第二幕

### Layer
官网

### Content Type
站点子页面

### Canon Function
安宁深眠的外部合法门面核心页。以"伪善专业"为核心语气，表面是正规医疗机构的精致官网介绍，但细读之下存在微妙裂缝。

### Player Function
建立机构整体可信度，同时通过数字不协调、措辞异常、案例过度笼统等细节埋下第一层不安。

### Must Learn
- DNR 疗法有效率 97.3%，已有超过 1,200 名患者接受治疗
- 首席科学家林德坤、主任钟长明构成核心专家团队
- 专利号格式有遮挡，患者评价缺乏可验证细节

### Trigger Terms
- 关于我们
- 安宁深眠 简介
- 南郊医疗研究中心

### Echo Terms
无

### Output Terms
- DNR 疗法
- 专家团队
- 南郊医疗研究中心
- 林德坤
- 钟长明

### Prerequisite Action
CL-HOME-01 点击进入

### Entry Paths
- 官网首页底部"关于我们"链接
- 站内搜索

### Gate Type
无门

### Gate Logic
无

### Cross Links
- CL-ART-01
- CL-TEAM-LD-01
- CL-TEAM-ZH-01

### Redundant Path
首页导航与站内搜索均可到达

### Emotional Beat
"这地方太像真的了。"

### Mainline Weight
主线必要

### Estimated Read Time
4 分钟

---

## IA-30
### Record ID
CL-FRAG-01

### Visible Label
官网碎片记录 VI · 优质耗材

### Act
第二幕

### Layer
官网/隐藏路径

### Content Type
碎片记录 / 隐藏页面

### Canon Function
林晓被物化为"耗材"的核心证据页。以极度破损的代码控制台界面呈现，揭示机构将人分类为使用材料的事实。

### Player Function
将 CL-SRC-01 中"记住林晓的名字"与 CL-ART-04 中"失踪"暗示拼合为最黑暗的结论——林晓就是编号 LX 的"耗材"。

### Must Learn
- "耗材"是人——诊所把人当作可消耗的材料
- 编号 LX 对应林晓
- "情感剥离程序"暗示在使用前需消除人的情感
- "she knew too much"——林晓发现了真相

### Trigger Terms
- lx_soul_dump（URL 路径触发，非搜索词）

### Echo Terms
无

### Output Terms
- 耗材
- B2
- 节点
- 情感剥离程序
- 林晓（LX）

### Prerequisite Action
从 CL-SRC-01 获得 hash_zq_init 后解密获得 URL

### Entry Paths
- URL 栏手动输入 /api/v2/fragment/lx_soul_dump
- 碎片 I（hash_zq_init）解密后跳转

### Gate Type
硬门

### Gate Logic
需要前置线索解密获得 URL 路径，或通过源码注释中的 hash_zq_init 标识符推断

### Cross Links
- CL-SRC-01（林晓、zq）
- CL-ART-04（失踪、个别案例）
- CL-ABOUT-01（1,200 名患者）
- CL-TEAM-LD-01（林德坤与林晓同姓）

### Redundant Path
源码注释与碎片 VI 构成双向线索链

### Emotional Beat
"她不是患者。她是材料。"

### Mainline Weight
扩张

### Estimated Read Time
1 分钟

---

# 四、Page ID 与 Visible Label 映射汇总表

> 本表建立 IA Master Table �?Page Bible 的对应关系，确保跨文档一致性�?

| IA 编号 | Page ID | Visible Label | Layer | Mainline Weight |
|---------|---------|---------------|-------|-----------------|
| IA-INTRO-01 | INTRO-01 | 游戏引导 · 引言 | 引导页 | 主线必要 |
| IA-SR-01 | SR-WX-LX-01 | 搜索记录 · 微信对话 · 林晓 | 搜索记录 | 主线必要 |
| IA-SR-02 | SR-WX-CLINIC-01 | 搜索记录 · 微信对话 · 诊所前台 | 搜索记录 | 支撑必要 |
| IA-SR-03 | SR-MAIL-02 | 搜索记录 · 邮件 · 诊疗进度更新 | 搜索记录 | 主线必要 |
| IA-SR-04 | SR-PHT-03 | 搜索记录 · 照片 · 诊所宣传页 | 搜索记录 | 支撑必要 |
| IA-SR-05 | SR-PHT-06 | 搜索记录 · 照片 · 最后一条消息 | 搜索记录 | 支撑必要 |
| IA-SR-06 | SR-CLM-01 | 搜索记录 · 门诊单扫描件 | 搜索记录 | 主线必要 |
| IA-11 | CL-HOME-01 | 官网 · 首页 | 官网 | 主线必要 |
| IA-12 | CL-TEAM-INDEX-01 | 专家团队 · 索引�?| 官网 | 主线半必�?|
| IA-13 | CL-TEAM-ZH-01 | 专家团队 · 钟长�?| 官网 | 支撑必要 |
| IA-14 | CL-TEAM-LD-01 | 专家团队 · 林德�?| 官网 | 主线半必�?|
| IA-15 | CL-REV-INDEX-01 | 患者评�?· 列表�?| 官网 | 主线必要 |
| IA-16 | CL-REV-17 | 评价 17/24 · gh_0314_lx | 官网 | 主线必要 |
| IA-17 | CL-NEWS-INDEX-01 | 新闻动�?· 列表�?| 官网 | 主线半必�?|
| IA-18 | CL-NEWS-CRASH-01 | 新闻 04/07 · 高新区安宁路交通事�?| 官网 | 支撑必要 |
| IA-19 | CL-ART-INDEX-01 | 专家专栏 · 列表�?| 官网 | 主线半必�?|
| IA-19a | CL-ART-01 | 文章 01/04 · 深度睡眠的科学：认识 DNR 疗法 | 官网 | 支撑必要 |
| IA-20 | CL-ART-02 | 文章 02/04 · 乙酰胆碱与睡眠调节的最新研究进�?| 官网 | 主线半必�?|
| IA-19b | CL-ART-03 | 文章 03/04 · DNR 疗法临床疗效报告 | 官网 | 支撑必要 |
| IA-21 | CL-ART-04 | 文章 04/04 · 苦于失眠的你，可能从未真正休息过 | 官网 | 主线必要 |
| IA-22 | CL-ARCH-01 | 档案查询 · 输入�?| 官网 | 主线必要 |
| IA-23 | CL-ARCH-RSP-NAME-01 | 查询结果 · 林晓 | 官网 | 主线必要 |
| IA-24 | CL-ARCH-RSP-LX-01 | 查询结果 · LX-044-YIN | 官网 | 主线必要 |
| IA-25 | CL-ARCH-RSP-PHX-01 | 查询结果 · PHX-ALPHA | 官网 | 主线半必�?|
| IA-26 | CL-FAQ-09 | 常见问题 09/09 · 有没有患者交流渠道？ | 官网 | 主线必要 |
| IA-27 | CL-SRC-01 | 页面源码 · 维护注释 | 官网 | 主线半必�?|
| IA-28 | CL-HOME-FOOTER-01 | 首页页脚 · Meridian Life Sciences | 官网 | 扩张 |
| IA-29 | CL-ABOUT-01 | 关于安宁深眠 | 官网 | 主线必要 |
| IA-30 | CL-FRAG-01 | 官网碎片记录 VI · 优质耗材 | 官网/隐藏路径 | 扩张 |

**�?Page Bible 对应关系**�?
- IA-SR-01 至 IA-SR-06 对应 SR-PB-01 至 SR-PB-06（原 IA-01 至 IA-10 已废弃）
- 详细设计规范参见 [Page Bible v2 Batch 1](zhen_suo_page_bible_v_2_batch_1.md)

---

# 五、本批次主线闭环检�?

## 5.1 第一幕最低稳定闭�?
玩家通过搜索框输入关键词，最终都必须稳定走到：
1. 林晓去了诊所  
2. 她失联了  
3. 我拿到了 **LX-044-YIN**  
4. 官网值得去查

## 5.2 第二幕最低稳定闭�?
玩家无论先看团队、评价、新闻、专栏、档案查询还�?FAQ，最终都必须稳定走到�?
1. 诊所外壳非常�? 
2. 内部有遮罩、删痕、受限提示词、异常渲�? 
3. **论坛存在且值得�?*  
4. 至少带走以下对象中的 2 个：
   - gh_0314_lx  
   - PHX-ALPHA  
   - bbs_admin  
   - 2024-03-19  
   - 林德�? 
   - 太乙救苦前影

## 5.3 本批次不允许出现的断�?
- 玩家知道论坛存在，但不知道为什么值得�? 
- 玩家知道有编号，但编号查出来只是普通错�? 
- 玩家读完很多官网内容，却没有任何新词可带�? 
- 玩家必须靠单一 hover 或单一源码页才能继�? 
- 玩家先看到太乙救苦，却完全不知道它以后还能做什�?

---

# 六、下一批次衔接说明

Batch 2 应接续覆盖：
- 论坛公开�? 
- 搜索结果�? 
- 折叠�? 
- gh_0314_lx 用户�? 
- 会员注册  
- 家属�? 
- 8023 / 福生无量天尊�? 
- 管理员层入口前影

Batch 2 的目标是把第二幕出口与第三幕主问题真正接上：
**“谁在试图留下证据？�?*

---

*本批次不是页面文案终稿，而是页面存在理由、连接逻辑、关键词流向、门锁结构的冻结稿�?  
*后续 Page Bible 必须从这里长出来，而不是绕开这里直接写散页�?

---

# 附录 A：关键术语使用规范表

| 术语 | 全称/官方名称 | 使用场景 | 备注 |
|------|--------------|----------|------|
| **Meridian** | Meridian Life Sciences | 通用简称，正典及内部文档首�?| 指代整个组织性系�?|
| **Meridian Life Sciences** | Meridian Life Sciences | 正式场合、页脚、官方文�?| 组织的完整法定名�?|
| **Meridian Bioscience Capital** | Meridian Bioscience Capital | 对外资本品牌、投资语境、合法外�?| 仅为合法世界中的"一张脸" |

### 使用规范说明
1. **Meridian**：作为通用简称，�?Canon Bible、Experience Bible 及内部技术文档中优先使用
2. **Meridian Life Sciences**：在需要体现正式性、法律文本、页脚标注时使用
3. **Meridian Bioscience Capital**：仅在涉及资本运作、投资关系、上市披露等场景使用，强调其"外壳"属�?
4. 禁止混用：同一文档中应保持术语一致性，避免在同一语境中交替使用不同名�?



