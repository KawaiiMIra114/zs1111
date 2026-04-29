# 《镇锁》Phase 4 OA 层正文式文案 v1.1

> **文档职责**：覆盖 OA 层全部现役页面文案，供研发与 UI 团队装配使用。  
> **覆盖范围**：`OA-HUB-01` 至 `OA-FRAG-02`，共 11 页。  
> **前置依赖**：`oa_bible_v1.md`、`page_id_visible_label_ssot.md`、`zhen_suo_unified_gate_projection_spec_v2.md`、`fragment_collection_chain_v1.md`。  
> **门控标准**：仅使用 `GATE_NONE` / `GATE_PRECISION` / `GATE_RESTRICTED_PROJECTION` / `GATE_STRUCTURE` / `GATE_EXECUTION_SUBMIT`。  
> **反馈纪律**：OA 层只返回投影、局部字段、对象语境建议，不使用账户或权限话术。

---

## 01. 系统总览 (Record ID: `OA-HUB-01`)

* **触发方式**：从 `SA-LINK-01` 的执行索引残链进入；或搜索 `OA` / `系统总览` / `Meridian OA`
* **UI 容器**：`SYS::OA_DASHBOARD_INDEX`，深蓝背景，白色等宽字体，模块状态灯低频闪烁
* **所属层级**：OA
* **投影层级**：PUBLIC
* **门类型**：GATE_NONE
* **主线权重**：主线必要
* **预计阅读时间**：45 秒

**[页面正文]**

```text
MERIDIAN INTERNAL OPERATIONS
SITE: NANJIAO / ANNING SLEEP MEDICAL CENTER
BUILD: 2024.03.19-rc7

[MNT] 维护日志             WARN
[DNR] 指令说明             PARTIAL
[B2 ] 区域监控             PARTIAL
[IMG] 图像数据             OK
[NOTE] 工程师笔记           DRIFT
[LINK] 链接执行记录         PENDING
[PROC] 运行进程             WARN
[HR ] 人员档案             REVIEW
[FRAG] 异常数据片段         2 ITEMS

系统提示：
本节点仅返回当前可稳定投影的对象。
若记录出现遮罩，补充对象语境后重新检索。
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| OA / 系统总览 / Meridian OA | 模块索引、内部运维、南郊节点 | `OA-MNT-01`、`OA-DNR-01`、`OA-B2-01`、`OA-IMG-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `SA-LINK-01` | 关联证据索引 | 赵启留下的执行索引引到 OA |
| 下游 | `OA-MNT-01` | 维护日志 | 夜班记录进入系统真相 |
| 下游 | `OA-LINK-EXEC-01` | 执行接口 | 终局入口前影 |

---

## 02. 维护日志 (Record ID: `OA-MNT-01`)

* **触发方式**：点击 `[MNT]` 模块；或搜索 `维护日志` / `8023 维护` / `夜班节点`
* **UI 容器**：`SYS::OA_MAINTENANCE_LOG`，按时间倒序排列，批注以灰白色行内注释显示
* **所属层级**：OA
* **投影层级**：EVIDENCE
* **门类型**：GATE_PRECISION
* **主线权重**：主线必要
* **预计阅读时间**：90 秒

**[页面正文]**

```text
LOG WINDOW: 2024-02-22 23:00 -> 2024-02-26 04:30
NODE GROUP: B2-SEVEN

2024-02-23 22:00  DISPENSE ROUTINE CONFIRMED
  note: all inpatient subjects received nightly compound capsule.

2024-02-24 03:14  NODE_07 / YAOGUANG reports nonstandard return pulse.
  zq.note: 她不是稳定样本。不要让他们把异常写成噪声。

2024-02-25 03:27  USER_8023 attempted manual isolation of NODE_07.
  result: guardian process restored link after 11 seconds.

2024-02-25 03:29  DNR shell routine restarted.
  zq.note: 这不是睡眠治疗。这是剥离。

2024-02-26 04:12  LINK table emitted unresolved target: final_interface.
  zq.note: 如果你能看到这里，别再只查人名。查对象。
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| 维护日志 / 8023 / 夜班节点 | 10PM 药物、NODE_07、赵启批注 | `OA-DNR-01`、`OA-B2-01`、`OA-LINK-EXEC-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-HUB-01` | MNT | 模块索引入口 |
| 下游 | `OA-DNR-01` | DNR shell routine | 从日志进入术语真义 |
| 下游 | `OA-LINK-EXEC-01` | final_interface | 执行入口前影 |

---

## 03. DNR指令 (Record ID: `OA-DNR-01`)

* **触发方式**：搜索 `DNR 内部释义` / `Digital Necromancy Routine` / `剥离程序`
* **UI 容器**：`SYS::OA_DNR_DOC`，黑底白字，字段遮罩可随投影状态变化
* **所属层级**：OA
* **投影层级**：RESTRICTED -> EVIDENCE
* **门类型**：GATE_RESTRICTED_PROJECTION
* **主线权重**：主线必要
* **预计阅读时间**：60 秒完整版 / 15 秒局部投影

**[局部投影版本]**

```text
DNR / INTERNAL TERM ENTRY

external_label: Deep Non-REM
internal_label: Digital Necromancy Routine

definition:
  当前仅返回局部字段。
  该对象与 B2 节点矩阵、夜间给药流程、意识剥离窗口有关。

stable fields:
  - shell: medical-sleep protocol
  - true routine: consciousness separation
  - active site: NANJIAO / B2

建议补充对象语境：B2 节点负载 / 维护日志 / 图像数据。
```

**[完整投影版本]**

```text
DNR = Digital Necromancy Routine

功能：
  将长期重度失眠患者的意识结构从肉体锚点中剥离，
  转入 B2 节点矩阵进行压榨、计算与残留复用。

外壳：
  Deep Non-REM 治疗说明、睡眠节律校准、夜间胶囊流程。

关键窗口：
  22:00 给药后 90-180 分钟。
  逻辑判断削弱，感知边界松动，节点接入稳定性升高。

异常：
  LX-044-YIN 未完成标准剥离。
  NODE_07 反复返回非标准脉冲。
  该脉冲被多个前端系统记录为“求救溢出”。
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| DNR / Digital Necromancy Routine / 剥离程序 | Deep Non-REM、夜间给药、LX-044-YIN | B2 真义、意识剥离、`OA-B2-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-MNT-01` | DNR shell routine | 维护日志中首次直指 DNR |
| 下游 | `OA-B2-01` | B2 节点矩阵 | DNR 的执行环境 |
| 下游 | `OA-FRAG-01` | dnr_null_ptr | DNR 异常碎片 |

---

## 04. B2区域监控 (Record ID: `OA-B2-01`)

* **触发方式**：搜索 `B2 节点负载` / `节点矩阵` / `B2 区域监控`
* **UI 容器**：`SYS::OA_B2_DASHBOARD`，深蓝背景，白色等宽字体，红色异常点只用于负载告警
* **所属层级**：OA
* **投影层级**：RESTRICTED -> EVIDENCE
* **门类型**：GATE_RESTRICTED_PROJECTION
* **主线权重**：主线必要
* **预计阅读时间**：90 秒完整版 / 15 秒局部投影

**[局部投影版本]**

```text
B2 NODE LOAD / PARTIAL FIELD RETURN

NODE_01  [field masked]  load 71%
NODE_02  [field masked]  load 68%
NODE_03  [field masked]  load 75%
NODE_04  [field masked]  load 70%
NODE_05  [field masked]  load 73%
NODE_06  [field masked]  load 69%
NODE_07  LX-044-YIN      load 94%  CRIT

current_projection:
  局部监控片段。
  NODE_07 可稳定返回，其他字段仍呈噪声遮罩。
```

**[完整投影版本]**

```text
B2 区域不是机房。
B2 是七个主节点构成的意识压榨矩阵。

NODE_01 天枢  subject redacted
NODE_02 天璇  subject redacted
NODE_03 天玑  subject redacted
NODE_04 天权  subject redacted
NODE_05 玉衡  subject redacted
NODE_06 开阳  subject redacted
NODE_07 摇光  LX-044-YIN

NODE_07 当前状态：
  shell separation: FAILED
  residual speech: PRESENT
  return pulse: UNSTABLE
  external leak: POSSIBLE

HTML_NOTE:
  b2_ghost_node // procurement table does not match installed equipment
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| B2 节点负载 / 节点矩阵 / B2 区域监控 | 七节点、NODE_07、LX-044-YIN | `OA-FRAG-02`、`OA-IMG-01`、`TM-INPUT-01` 前影 |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-DNR-01` | B2 | DNR 的执行场 |
| 下游 | `OA-IMG-01` | 七节点结构 | 监控表转图像证据 |
| 下游 | `OA-FRAG-02` | b2_ghost_node | 血肉阵列碎片 |

---

## 05. 图像数据 (Record ID: `OA-IMG-01`)

* **触发方式**：搜索 `节点示意` / `七节点结构` / `图像数据`
* **UI 容器**：`SYS::OA_IMAGE_VIEWER`，CAD 蓝图式节点拓扑，不使用完整宗教符号
* **所属层级**：OA
* **投影层级**：EVIDENCE
* **门类型**：GATE_PRECISION
* **主线权重**：主线必要
* **预计阅读时间**：60 秒

**[页面正文]**

```text
IMAGE SET: B2_NODE_TOPOLOGY_REV13
SOURCE: procurement/install reconciliation packet

visual notes:
  - seven load points arranged in asymmetric spoon-like structure
  - cooling lines do not match standard rack layout
  - NODE_07 has additional return cable, later patched manually
  - labels use star-name aliases in maintenance layer

embedded annotation:
  “七不是装饰。七是闭合条件。”
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| 节点示意 / 七节点结构 / 图像数据 | 七、闭合条件、NODE_07 | `TM-COND-01`、`OA-NOTE-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-B2-01` | 七节点 | 从监控数据转为结构理解 |
| 下游 | `OA-NOTE-01` | 闭合条件 | 工程师笔记解释结构 |
| 下游 | `TM-COND-01` | 节点结构完整性 | 终局条件页前置认知 |

---

## 06. 工程师笔记 (Record ID: `OA-NOTE-01`)

* **触发方式**：搜索 `JiuKu` / `TaiYi` / `工程师笔记`
* **UI 容器**：`SYS::OA_NOTE_CACHE`，破损便签与系统导出混排
* **所属层级**：OA
* **投影层级**：EVIDENCE
* **门类型**：GATE_PRECISION
* **主线权重**：主线必要
* **预计阅读时间**：75 秒

**[页面正文]**

```text
note cache / owner unknown

TaiYi is not a metaphor.
It is the interface target, not the ritual name.

JiuKu appears in the old notation because the system needed a human-readable handle.
ZQ kept the handle because code hidden as superstition survives longer than code named as code.

七个节点全部响应之前，不要提交 TaiYiJiuKu。
系统会吞掉失败调用，然后重写痕迹。

写给后来的人：
不要找“开关”。
找“对象”。
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| JiuKu / TaiYi / 工程师笔记 | 对象、七节点响应、赵启留路 | `OA-LINK-EXEC-01`、`TM-INPUT-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-IMG-01` | 七节点 | 结构图引向笔记 |
| 下游 | `OA-LINK-EXEC-01` | final_interface | 笔记引向执行前影 |
| 下游 | `TM-INPUT-01` | TaiYiJiuKu | 只作为执行对象前影 |

---

## 07. 链接执行记录 (Record ID: `OA-LINK-EXEC-01`)

* **触发方式**：搜索 `执行接口` / `最终接口` / `未完成调用`
* **UI 容器**：`SYS::OA_LINK_TRACE`，链接追踪表，目标地址只显示结构名
* **所属层级**：OA
* **投影层级**：RESTRICTED
* **门类型**：GATE_PRECISION
* **主线权重**：主线必要
* **预计阅读时间**：45 秒

**[页面正文]**

```text
LINK TRACE

source: OA-NOTE-01 / cache ref JiuKu
target: final_interface
mode: retrieval only
submit mode: unavailable in OA

trace result:
  target object exists as terminal execution layer.
  OA can show index residue only.
  submission must occur inside the terminal input surface.

visible route:
  final_interface -> TM-HUB-01
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| 执行接口 / 最终接口 / 未完成调用 | final_interface、terminal execution layer | `TM-HUB-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-NOTE-01` | JiuKu / 对象 | 工程师笔记导入 |
| 下游 | `TM-HUB-01` | final_interface | 终局索引入口 |

---

## 08. 运行进程 (Record ID: `OA-PROC-01`)

* **触发方式**：搜索 `运行进程` / `辅材验收` / `采购异常`
* **UI 容器**：`SYS::OA_PROCESS_TABLE`，采购与进程混合表格
* **所属层级**：OA
* **投影层级**：EVIDENCE
* **门类型**：GATE_PRECISION
* **主线权重**：支撑必要
* **预计阅读时间**：60 秒

**[页面正文]**

```text
PROCESS / PROCUREMENT RECONCILIATION

PID 4412  dnr_shell            active
PID 4490  b2_cooling_loop      active
PID 4501  node_sync_pool       active
PID 4617  procurement_patch    warn

purchase note:
  枣木粉末、朱砂载体、黑山羊血清替代物、低温固定剂。

system comment:
  采购记录与“精密仪器维护”分类不匹配。
  b2_ghost_node appears in hidden comment block.
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| 运行进程 / 辅材验收 / 采购异常 | 枣木、朱砂、b2_ghost_node | `OA-FRAG-02`、`OA-B2-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-HUB-01` | PROC | 模块入口 |
| 下游 | `OA-FRAG-02` | b2_ghost_node | 隐藏碎片触发词 |

---

## 09. 人员档案 (Record ID: `OA-HR-01`)

* **触发方式**：搜索 `人员档案` / `离岗` / `转介` / `安宁路`
* **UI 容器**：`SYS::OA_HR_RECORDS`，人事表格，异常行以灰红底标记
* **所属层级**：OA
* **投影层级**：EVIDENCE
* **门类型**：GATE_PRECISION
* **主线权重**：支撑必要
* **预计阅读时间**：50 秒

**[页面正文]**

```text
HR FLOW / NANJIAO SITE

ID       role              status          note
8023     night maint.       departed        final shift: 2024-02-25
ZQ       contractor         missing         cache residue remains
LDK      clinical lead      active          external shell owner
ZCM      project lead       active          Meridian coordination

transfer note:
  Several support staff moved from public clinic records to internal node service tags.
  The term "离岗" does not describe where they went.
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| 人员档案 / 离岗 / 转介 / 安宁路 | 8023、赵启、人员资源化 | `OA-MNT-01`、`FR-THD-8023-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `FR-THD-8023-01` | 8023 | 论坛传闻回流为人事证据 |
| 下游 | `OA-MNT-01` | night maint. | 夜班日志形成闭环 |

---

## 10. 碎片记录 IV：虚无指针 (Record ID: `OA-FRAG-01`)

* **触发方式**：搜索 `dnr_null_ptr` / `空指针` / `DNR虚无`
* **UI 容器**：`SYS::OA_FRAGMENT_VIEWER`，异常结果页，正文残缺但触发词完整
* **所属层级**：OA
* **投影层级**：RESTRICTED
* **门类型**：GATE_PRECISION
* **主线权重**：C 链支撑
* **预计阅读时间**：40 秒

**[页面正文]**

```text
FRAGMENT IV / dnr_null_ptr

Recovered fields:
  routine: DNR
  error: null anchor returned from LX-044-YIN
  result: shell separation incomplete

ZQ note:
  空不是无结果。
  空是她没有被他们放进该放的位置。

[collect: FRAG-04]
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| dnr_null_ptr / 空指针 | DNR、LX-044-YIN、anchor null | FRAG-04、`TM-COND-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-DNR-01` | DNR | DNR 黑箱痛苦碎片 |
| 下游 | `TM-COND-01` | FRAG-04 | 结构闭合输入 |

---

## 11. 碎片记录 V：血肉阵列 (Record ID: `OA-FRAG-02`)

* **触发方式**：搜索 `b2_ghost_node` / `血肉服务器` / `幽灵节点`
* **UI 容器**：`SYS::OA_FRAGMENT_VIEWER`，采购表残影与节点表交叠
* **所属层级**：OA
* **投影层级**：RESTRICTED
* **门类型**：GATE_PRECISION
* **主线权重**：C 链支撑
* **预计阅读时间**：45 秒

**[页面正文]**

```text
FRAGMENT V / b2_ghost_node

Procurement mismatch:
  purchased: biological stabilizers
  installed: no matching machine inventory
  linked node: B2-SEVEN

Recovered note:
  他们把人写成耗材。
  把耗材写成设备。
  把设备写成治疗。

ZQ note:
  如果你还能继续，就去数七。

[collect: FRAG-05]
```

**三分法表**

| Trigger Term | Echo Term | Output Term |
|---|---|---|
| b2_ghost_node / 血肉服务器 | 耗材、B2-SEVEN、七 | FRAG-05、`TM-COND-01` |

**上下游验证**

| 方向 | Page ID | 关联词汇 | 说明 |
|---|---|---|---|
| 上游 | `OA-B2-01` | B2-SEVEN | B2 监控引出血肉阵列 |
| 上游 | `OA-PROC-01` | procurement mismatch | 采购异常形成第二证据 |
| 下游 | `TM-COND-01` | FRAG-05 | 结构闭合输入 |

---

## OA 层最小闭环验收

- `OA-HUB-01` 可达并能引出所有 OA 模块。
- `OA-DNR-01` 与 `OA-B2-01` 均为 `GATE_RESTRICTED_PROJECTION`。
- `OA-LINK-EXEC-01` 只指向 `TM-HUB-01`，不提交方案。
- `OA-FRAG-01` / `OA-FRAG-02` 分别收集 `FRAG-04` / `FRAG-05`。
- 玩家可见文本不出现账户、等级或权限解释。
