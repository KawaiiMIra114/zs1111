# Maintenance Log Format v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **说明**: 规范《镇锁》ARG 项目的日常维护记录，确保技术迭代与叙事调整的可追溯性。

---

## 一、日志结构 (Log Structure)

每条维护记录必须包含以下元数据：
- **[TIMESTAMP]**: ISO 8601 格式的时间戳（如 `2026-04-10T14:30:00+08:00`）。
- **[OPERATOR]**: 执行人代号（如 `DEV-01`, `NARRATIVE-LEAD`）。
- **[SCOPE]**: 影响范围（如 `CL-LAYER`, `DATABASE`, `GLOBAL-CSS`）。
- **[TYPE]**: 变更类型（`FIX`, `FEAT`, `REFACTOR`, `CONTENT-UPDATE`）。

---

## 二、标准模板 (Standard Template)

```markdown
### [TIMESTAMP] - [TYPE] - [Brief Summary]

**Context:**
简要描述触发此次维护的原因（如：玩家反馈某处文案歧义、发现性能瓶颈）。

**Changes:**
1. 修改了 [文件名/模块名] 中的 [具体内容]。
2. 更新了 [数据库表/配置项] 的 [字段值]。

**Impact:**
- 正面影响：提升了加载速度 / 修复了逻辑漏洞。
- 潜在风险：可能导致旧版客户端缓存失效。

**Verification:**
已通过 [测试用例编号] 验证，确认功能正常。
```

---

## 三、分类示例 (Categorized Examples)

### 3.1 叙事内容更新 (Content Update)
> **[2026-04-10] - CONTENT-UPDATE - CL-LAYER**
> **Context:** 修正诊所页面关于“幻痛”的描述，使其更符合医学常识。
> **Changes:** 替换 `phase_1_cl_copywriting.md` 第 45 行的术语。
> **Impact:** 增强了现实伪装层的可信度。

### 3.2 技术故障修复 (Bug Fix)
> **[2026-04-11] - FIX - OA-LAYER**
> **Context:** 玩家在弱网环境下点击“同步”按钮会导致页面假死。
> **Changes:** 在 `api_endpoint_definitions_v1.md` 定义的接口中增加了 5s 超时中断逻辑。
> **Impact:** 提升了移动端操作的鲁棒性。

### 3.3 架构重构 (Refactor)
> **[2026-04-12] - REFACTOR - GLOBAL**
> **Context:** 统一全站的颜色变量命名规范。
> **Changes:** 将 `--dark-blue` 重命名为 `--oa-primary-bg`。
> **Impact:** 降低了后续 UI 迭代的维护成本。

---

## 四、归档与审计 (Archiving & Audit)

- **存储位置**：所有日志统一存放在 `/docs/maintenance_logs/` 目录下，按月份分文件存储。
- **定期审查**：每月最后一个周五由项目负责人审查当月日志，标记需要长期关注的技术债。
- **版本关联**：重要的维护记录必须在 Git Commit Message 中引用对应的 Issue ID。
