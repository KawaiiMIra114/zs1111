# 《镇锁》Page ID 与 Visible Label 变更审查流程

> **文档版本**: v1.0  
> **最后更新**: 2026-03-29  
> **状态**: 生效中  

---

## 一、流程目标

确保所有涉及 Page ID 和 Visible Label 的变更：
1. 经过充分审查
2. 同步更新所有相关文档
3. 保持跨文档一致性
4. 可追溯、可回滚

---

## 二、变更类型定义

| 变更类型 | 定义 | 审查级别 |
|----------|------|----------|
| **新增** | 添加新的 Page ID 和 Visible Label 映射 | 需要审查 |
| **修改** | 修改现有的 Visible Label | 需要审查 |
| **废弃** | 标记某 Page ID 为废弃（不删除） | 需要审查 |
| **重命名** | 修改 Page ID（应尽量避免） | 需要审查 |

---

## 三、变更审查流程

### 3.1 变更申请阶段

**申请人**填写变更申请：

```markdown
## 变更申请表

- **申请日期**: YYYY-MM-DD
- **申请人**: [姓名]
- **变更类型**: [新增/修改/废弃/重命名]
- **涉及 Page ID**: [Page ID]
- **当前 Visible Label**: [当前值]
- **提议 Visible Label**: [新值]
- **变更理由**: [详细说明]
- **影响范围**: [列出所有受影响的文档]
- **紧急程度**: [P0/P1/P2]
```

### 3.2 技术审查阶段

**审查人**（建议为架构负责人）检查：

- [ ] 变更是否符合命名规范
- [ ] 是否会导致命名冲突
- [ ] 是否影响现有交叉引用
- [ ] 是否需要在代码中同步修改

### 3.3 文档同步阶段

**文档维护人**更新以下文档：

1. **SSOT 文档** (`page_id_visible_label_ssot.md`)
   - 更新映射表
   - 记录变更历史

2. **IA Master Table**
   - 更新对应条目的 Visible Label
   - 更新映射汇总表

3. **Page Bible**
   - 更新对应页面的 Visible Label
   - 更新页面层级汇总表

4. **其他相关文档**
   - 检查并更新所有引用该 Page ID 的文档

### 3.4 一致性验证阶段

使用自动化脚本或人工检查：

```bash
# 建议的验证检查项
1. 检查所有文档中的 Page ID 是否存在于 SSOT
2. 检查所有 Visible Label 是否与 SSOT 一致
3. 检查是否有重复的 Page ID
4. 检查是否有重复的 Visible Label（同一层级内）
```

### 3.5 审批与合并阶段

- [ ] 技术审查通过
- [ ] 文档同步完成
- [ ] 一致性验证通过
- [ ] 最终审批人签字

---

## 四、自动化工具建议

### 4.1 一致性检查脚本

建议开发以下脚本：

```python
# check_consistency.py 示例逻辑

def check_ssot_consistency():
    """检查 SSOT 文档的完整性"""
    pass

def check_ia_master_table():
    """检查 IA Master Table 与 SSOT 的一致性"""
    pass

def check_page_bible():
    """检查 Page Bible 与 SSOT 的一致性"""
    pass

def check_forum_bible():
    """检查 Forum Bible 与 SSOT 的一致性"""
    pass

def generate_report():
    """生成一致性检查报告"""
    pass
```

### 4.2 变更同步脚本

```python
# sync_changes.py 示例逻辑

def propagate_to_ia_master_table(page_id, new_label):
    """将变更同步到 IA Master Table"""
    pass

def propagate_to_page_bible(page_id, new_label):
    """将变更同步到 Page Bible"""
    pass

def propagate_to_forum_bible(page_id, new_label):
    """将变更同步到 Forum Bible"""
    pass
```

---

## 五、责任分工

| 角色 | 职责 |
|------|------|
| **变更申请人** | 提出变更需求，说明理由 |
| **技术审查人** | 审查技术合理性，检查命名规范 |
| **文档维护人** | 同步更新所有相关文档 |
| **QA/验证人** | 执行一致性验证，确认变更完成 |
| **最终审批人** | 批准变更合并到主分支 |

---

## 六、变更历史记录

所有变更必须在 SSOT 文档的"变更历史"章节记录：

```markdown
| 版本 | 日期 | 变更内容 | 变更人 | 审查人 |
|------|------|----------|--------|--------|
| v1.1 | 2026-03-30 | 修改 CL-ARCH-RSP-LX-01 的 Visible Label | [姓名] | [姓名] |
| v1.1 | 2026-03-31 | DSK 层重构：10 个 DSK 页面废弃，新增 6 个 SR 页面 | SOLO | H-005 |
```

---

## 七、紧急情况处理

对于 P0 级紧急变更：

1. 可以先修改 SSOT 和关键文档
2. 24 小时内补齐其他文档的同步
3. 48 小时内完成完整审查流程
4. 记录为"紧急变更"，说明原因

---

## 八、附录

### 8.1 常见问题

**Q: 发现文档不一致但没有变更申请怎么办？**
A: 视为紧急修复，按 P0 流程处理，事后补记录。

**Q: 是否可以批量修改多个 Visible Label？**
A: 可以，但每个修改都需要独立说明理由。

**Q: 废弃的 Page ID 是否可以复用？**
A: 不建议。废弃的 Page ID 应永久保留，避免历史引用混乱。

### 8.2 相关文档链接

- [Page ID 与 Visible Label SSOT](page_id_visible_label_ssot.md) (本文档)
- [IA Master Table v2 Batch 1](zhen_suo_information_architecture_master_table_v_2_batch_1.md)
- [Page Bible v2 Batch 1](zhen_suo_page_bible_v_2_batch_1.md)
- [Page Bible v2 Batch 2 Forum](zhen_suo_page_bible_v_2_batch_2_forum_full.md)
