# 《镇锁》Shadow Archive & Evidence Packet Design Guide v1
## 影子档案与证据包设计指南 v1

> **文档职责**
> 本文档是文案与前端 UI 的"拼装说明书"。
> 根据《RTB Bible》的强制要求，影子档案（Shadow Archive）**绝对不能**做成系统级的全量冷备，必须做成赵启（或其他内部人员）在系统清洗前，匆忙截取并拼凑的"证据包（Evidence Packet）"。
> 本指南规定了证据包的视觉特征、文本结构及写作红线。

---

## 一、 证据包的核心美学与叙事原则

1. **截断感大于完整感**：文本必须有掐头去尾的痕迹，证明抓取动作极其仓促。
2. **差异对照是唯一目的**：不要展示原帖的全部内容，只展示"被系统修改/抹除的关键字段"。
3. **夹带私货（注解）**：证据包之所以是证据，是因为收集者在上面留下了批注、标记或提取高亮。
4. **技术粗糙感**：排版不应该是完美的 UI，而应该是纯文本、JSON 片段、带时间戳的日志生硬地黏合在一起。

---

## 二、 证据包模板库（强制使用）

**所有影子档案记录必须基于以下标准模板生成，禁止自定义结构。**

### 模板 A：用户状态差异节选模板（Template-USER-STATUS）

**适用场景**：SA-ARCH-GH-01 等用户状态变更证据包

```
===================================
>>> CAPTURE_ID: CAP_[YYYYMMDD]_[RANDOM_SUFFIX]
>>> TARGET: USER_[user_id]
>>> COLLECTOR: 8023
>>> INTEGRITY: PARTIAL|CORRUPTED|INCOMPLETE
>>> WARN: Data block partially corrupted during forced extraction.
===================================

[capture_timestamp] API_CALL: [api_endpoint]
[capture_timestamp] OLD_VALUE: {status: "[old_status]", loc: "[old_location]"}
[capture_timestamp] NEW_VALUE: {status: "[new_status]", loc: "[new_location]"}

...[数据段缺失：后续监控数据]...
...[数据段缺失：操作人签名]...

>>> COLLECTOR_NOTE:
"[批注内容，≤50字，产出Trigger Term]"

>>> HIGHLIGHT_TERMS: [term1], [term2]
```

**必填字段映射**：
| 模板占位符 | 数据结构字段 | 说明 |
|-----------|-------------|------|
| `CAPTURE_ID` | `capture_id` | 抓取标识符 |
| `TARGET` | `public_version_ref` | 对应公开层对象 |
| `COLLECTOR` | `collector_id` | 收集者标识 |
| `INTEGRITY` | `integrity_status` | 完整性状态 |
| `capture_timestamp` | `capture_timestamp` | 抓取时间（分钟级） |
| `COLLECTOR_NOTE` | `collector_notes` | 收集者批注数组 |
| `HIGHLIGHT_TERMS` | `highlight_terms` | 高亮词/Trigger Terms |

---

### 模板 B：帖子处理差异节选模板（Template-THREAD-FOLDED）

**适用场景**：SA-ARCH-SUP-01 等被折叠/删除帖子证据包

```
[Cache Snippet Recovered - thread_id: [thread_id]]
[Status: FORCE_FOLDED by System_Automod]
[Capture Source: [source_path_fragment]]

...[前文缺失]...

User_Post_Content_Extract:
"...[被处理的关键内容片段]..."

[capture_timestamp] ACTION: THREAD_DELETED|FORCE_FOLDED
[capture_timestamp] REASON: [处理理由残语]

...[后续回复缺失]...

>>> END OF EXTRACT <<<
>>> COLLECTOR: 8023
>>> NOTE: "[批注内容]"
```

**必填字段映射**：
| 模板占位符 | 数据结构字段 | 说明 |
|-----------|-------------|------|
| `thread_id` | `public_version_ref` | 对应公开层帖子 |
| `source_path_fragment` | `capture_source` | 来源路径残语 |
| `capture_timestamp` | `capture_timestamp` | 处理时间 |
| `NOTE` | `collector_notes` | 收集者批注 |

---

### 模板 C：维护日志残留模板（Template-MAINTENANCE-RESIDUE）

**适用场景**：SA-ARCH-8023-01 等维护相关证据包

```
===================================
>>> LOG_FRAGMENT_EXTRACT
>>> SOURCE: [system_component]
>>> TIME_RANGE: [start]-[end]
>>> COLLECTOR: 8023
>>> STATUS: INCOMPLETE
===================================

...[日志头缺失]...

[HH:MM] [LOG_LEVEL] [COMPONENT] [message_fragment]
[HH:MM] [LOG_LEVEL] [COMPONENT] [message_fragment_with_keyword]

...[日志尾缺失]...

>>> ANNOTATION:
"[赵启批注，指向下一层对象]"

>>> EXTRACTED_TERMS: [term1], [term2]
```

---

### 模板 D：内部模块引用模板（Template-INTERNAL-REF）

**适用场景**：SA-LINK-01 等桥接记录

```
>>> MODULE_REF_EXTRACT
>>> SOURCE: [fragmentary_path]
>>> COLLECTOR: 8023
>>> INTEGRITY: PARTIAL

[module_name] / [sub_component]
[fragmentary_config_line]

...[配置上下文缺失]...

>>> NOTE:
"[简短批注，≤30字]"
```

---

## 三、 证据包的"三段式"标准结构

所有 `SA-ARCH`（影子档案证据包）和 `AD-TICKET`（处理单）类型的记录，都**必须**采用以下三段式结构进行拼装：

### [Block A] 抓取元数据 (Capture Metadata)
展示这条证据包是何时、用什么手段被谁截留下来的。
* **特征**：包含乱码、抓取时间、异常状态码。
* **强制字段**：`capture_id`, `capture_timestamp`, `collector_id`, `integrity_status`

### [Block B] 核心差异节选 (Diff Extract)
只放出最关键的冲突信息（公开层 vs 真实情况）。
* **特征**：使用 `[系统覆写前]`、`[原字段]` 等明显对比标签，无关内容用 `...[数据段缺失]...` 替代。
* **强制字段**：`diff_extract`, `missing_segments`, `public_version_ref`

### [Block C] 留路者的残注 (Collector's Note)
赵启或系统的边缘批注，通常负责产出下一个 **Trigger Term**。
* **特征**：语气急促，通常是手写体感觉的纯文本，或者隐藏在日志底部的 debug 注释。
* **强制字段**：`collector_notes`, `highlight_terms`

---

## 四、 差异节选记录与证据包的技术边界

### 4.1 概念定义

| 概念 | 定义 | 技术特征 |
|------|------|---------|
| **差异节选记录 (SA-ARCH)** | 影子档案中的单条记录，是证据包的实例化呈现 | 基于模板生成，包含三段式结构 |
| **证据包 (Evidence Packet)** | 赵启整理的证据集合的抽象概念 | 可包含多条差异节选记录 |
| **证据包模板** | 生成差异节选记录的强制结构规范 | 四种标准模板，禁止自定义 |

### 4.2 技术边界划分

```
证据包（抽象概念）
    └── 包含多条差异节选记录（SA-ARCH类型）
            └── 每条记录必须基于标准模板生成
                    └── 模板定义了强制字段结构
```

**关键边界规则**：

1. **所有影子档案必须基于模板生成**
   - 禁止自定义字段结构
   - 禁止添加模板外的额外区块
   - 禁止删除模板要求的必填字段

2. **差异节选记录是证据包的实例**
   - 单条SA-ARCH记录 = 一个证据包片段
   - 多条相关SA-ARCH记录 = 一个完整证据包
   - 证据包通过`public_version_ref`字段与公开层记录建立对照

3. **模板版本控制**
   - 模板版本号格式：`Template-[TYPE]-v[MAJOR].[MINOR]`
   - 当前版本：v1.0
   - 任何模板变更必须经过RTB Bible审查

### 4.3 与RTB Bible的强制对齐

| RTB Bible要求 | 技术实现 |
|--------------|---------|
| 影子档案 ≠ raw backup | `integrity_status`禁止为`COMPLETE`/`FULL` |
| 最小必要泄露 | 时间戳精确到分钟级（§8.1） |
| 差异对照 | `diff_extract`数组必须包含前后对比 |
| Trigger产出 | `highlight_terms`必须包含至少1个Trigger Term |

---

## 五、 写作模板与落地示例

### 示例 1：用户状态的差异节选记录（`SA-ARCH-GH-01`）
> **反面教材（错误）**：直接显示一个完整的 gh_0314_lx 用户后台资料页，里面写着"当前状态：已重度昏迷（DNR转移中）"。—— *这太像上帝视角了，而且不安全。*

> **正面教材（正确落地，使用Template-USER-STATUS）**：
> 
> `===================================`
> `>>> CAPTURE_ID: CAP_20240314_7a9f`
> `>>> TARGET: USER_gh_0314_lx`
> `>>> COLLECTOR: 8023`
> `>>> INTEGRITY: PARTIAL`
> `>>> WARN: Data block partially corrupted during forced extraction.`
> `===================================`
> 
> `[14:02] API_CALL: update_patient_status`
> `[14:02] OLD_VALUE: {status: "观察中", loc: "常规病房"}`
> `[14:02] NEW_VALUE: {status: "已出院", loc: "null"}`
> 
> `...[数据段缺失：后续心率监控数据]...`
> `...[数据段缺失：操作人签名]...`
> 
> `>>> COLLECTOR_NOTE:`
> `"别信公开档案。14:02根本没有办理出院，去查B2节点负载同时段日志。"`
> 
> `>>> HIGHLIGHT_TERMS: B2节点负载`
> 
> *(产出 Trigger Term：`B2节点负载`)*

### 示例 2：被删帖子的差异节选记录（`SA-ARCH-SUP-01`）
> **反面教材（错误）**：把家属发过的 500 字长文一字不落全部贴出来。

> **正面教材（正确落地，使用Template-THREAD-FOLDED）**：
> 
> `[Cache Snippet Recovered - thread_id: 9942]`
> `[Status: FORCE_FOLDED by System_Automod]`
> `[Capture Source: /forum/threads/9942]`
> 
> `...[前文缺失]...`
> 
> `User_Post_Content_Extract:`
> `"...我真的没办法了。昨天去护士站问，她们说根本没有这个人。可我明明看见那个总在机房念经的8023把她的随身物品收走了！监控也是坏的，这到底..."`
> 
> `[11:45] ACTION: THREAD_DELETED`
> `[11:45] REASON: 触发敏感词阈值 / 内部设施位置暴露`
> 
> `...[后续回复缺失]...`
> 
> `>>> END OF EXTRACT <<<`
> `>>> COLLECTOR: 8023`
> `>>> NOTE: "机房位置确认，8023在场。搜fswltz维护日志。"`
> 
> *(产出 Trigger/Echo Term：`8023`, `机房`, `fswltz`)*

---

## 六、 避坑红线 (Red Lines)

1. **绝对不要提供"恢复原文"按钮**。这会让系统退化成简单的网盘工具。
2. **绝对不要把时间戳写到秒级**，除非秒级的时间差就是推理的核心（比如上述示例中同一分钟内的状态伪造）。否则，模糊到"日"或"小时"即可。
3. **千万不要让赵启的话变得太多**。赵启的批注必须是惜字如金的"指路标"，而不是"解释器"。他只给方向（搜什么词），不直接给结论。
4. **绝对禁止脱离模板生成影子档案**。所有SA-ARCH记录必须使用四种标准模板之一。
5. **绝对禁止暗示可恢复性**。不得使用`restore`、`recover`、`original`等词汇。
6. **完整性状态绝对禁止为`COMPLETE`或`FULL`**。只允许`PARTIAL`、`CORRUPTED`、`INCOMPLETE`。

---

## 七、 模板使用检查清单

在创建任何影子档案记录前，确认以下检查项：

- [ ] 已选择正确的模板类型（USER-STATUS / THREAD-FOLDED / MAINTENANCE-RESIDUE / INTERNAL-REF）
- [ ] 所有模板必填字段已填充
- [ ] `integrity_status`不为`COMPLETE`或`FULL`
- [ ] 时间戳精确到分钟级（除非秒级差是推理核心）
- [ ] 包含至少一处`...[数据段缺失]...`标记
- [ ] 包含至少一条收集者批注（≤50字）
- [ ] 产出至少1个有效的Trigger Term
- [ ] 已通过《Admin Shadow Archive Bible》规定的5个技术审查节点

---

*本文档是影子档案与证据包设计的强制规范。*
*任何影子档案记录的生成都必须基于本模板库，禁止自定义结构。*
