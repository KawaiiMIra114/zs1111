# 《镇锁》文档自动校验规范 v1

> 状态：ACTIVE  
> 用途：给 active registry / SSOT / production sheet / gate spec / manifests 提供最小可执行 lint 规则。

---

## 1. 校验目标

自动校验至少覆盖以下问题：

- registry 声称文件不存在
- 冻结 legacy 文件仍被标成现役入口
- 同一逻辑对象出现多个互相冲突的现役规范
- production sheet 引用了 SSOT 中不存在的 Page ID
- 文档声称已生成某 json/csv/manifest，但物理文件不存在
- 终局失败反馈仍出现“投影不足/未形成稳定投影”旧口径
- `FIX_APPLIED` 与 `CLOSED` 被混用
- 七碎片完整后仍被写作“结构接近闭合”或“静默节点未响应”
- TM玩家可见正文暴露 `x/7` 或“已响应节点：数字”式进度
- 搜索兼容规范泄露 `hidden_results_count`、`total_count` 或默认 `results[]`
- Batch 1 Page Bible 可见标签偏离 `page_id_visible_label_ssot.md`

---

## 2. 基础规则

### LINT-001 文件存在性
- registry / report / spec 中显式声明“已生成并落盘”的文件，必须物理存在

### LINT-002 冻结导向
- `legacy / frozen` 文档顶部必须给出替代入口

### LINT-003 单一现役 gate spec
- 仅允许 `zhen_suo_unified_gate_projection_spec_v2.md` 被标记为 gate 现役规范
- 旧 gate/spec/patch/supplement 只能标记 frozen reference

### LINT-004 SSOT 引用完整性
- production sheet 中出现的 Page ID，必须能在 `page_id_visible_label_ssot.md` 中找到

### LINT-005 缺陷状态机
- 若某缺陷标记为 `CLOSED`，必须同时存在 `VERIFIED` 证据或验证说明

### LINT-006 终局失败语义
- TM / API / gate spec 中不得把 C 路失败写成“投影不足”“未形成稳定投影”“level required”

### LINT-010 七碎片闭合态
- 七碎片完整、`fragment_count == 7` 或 `isChainComplete == true` 后只能显示“结构闭合 / 七个节点均可响应”
- 禁止在完成态附近出现“结构接近闭合”“仍有一个静默节点未响应”

### LINT-011 TM去进度化
- TM玩家可见正文不得出现 `x/7`、`已响应节点：数字` 或等价计数式进度
- 禁用示例、禁止用语列表和内部规则说明可豁免

### LINT-012 搜索响应边界
- 默认搜索响应必须是单一 canonical record
- 禁止默认返回 `results[]`、`total_count`、`hidden_results_count`
- 仅 RTB Bible 显式批准的 result cluster 可使用列表结构

### LINT-013 SSOT标签一致性
- Page Bible 中的 Page ID 与 Visible Label 必须与 `page_id_visible_label_ssot.md` 完全一致

---

## 3. 产出物

lint 至少输出：

- `PASS` / `FAIL`
- 错误总数
- 每条错误对应文件、规则编号、摘要

---

## 4. 执行入口

推荐脚本：`scripts/zhen_suo_doc_lint.py`

运行方式：

`python3 scripts/zhen_suo_doc_lint.py`

---

## 5. 验收清单

- 机器可自动发现 manifests 缺失
- 机器可发现旧 gate 规范未冻结
- 机器可发现 production sheet 与 SSOT 的 Page ID 断裂
- 机器可发现 defect 状态误用
