# 《镇锁》Meridian术语检查自动化工具规范

## 一、术语规范表（权威定义）

| 术语 | 全称/官方名称 | 使用场景 | 备注 |
|------|--------------|----------|------|
| **Meridian** | Meridian Life Sciences | 通用简称，正典及内部文档首选 | 指代整个组织性系统 |
| **Meridian Life Sciences** | Meridian Life Sciences | 正式场合、页脚、官方文件 | 组织的完整法定名称 |
| **Meridian Bioscience Capital** | Meridian Bioscience Capital | 对外资本品牌、投资语境、合法外壳 | 仅为合法世界中的"一张脸" |

### 使用规范说明
1. **Meridian**：作为通用简称，在 Canon Bible、Experience Bible 及内部技术文档中优先使用
2. **Meridian Life Sciences**：在需要体现正式性、法律文本、页脚标注时使用
3. **Meridian Bioscience Capital**：仅在涉及资本运作、投资关系、上市披露等场景使用，强调其"外壳"属性
4. **禁止混用**：同一文档中应保持术语一致性，避免在同一语境中交替使用不同名称

---

## 二、自动化检查规则

### 2.1 检查模式定义

```regex
# 正确用法检查
MERIDIAN_CORRECT = r"\bMeridian\b(?!\s+(Life Sciences|Bioscience Capital))"
MERIDIAN_FULL_CORRECT = r"\bMeridian Life Sciences\b"
MERIDIAN_CAPITAL_CORRECT = r"\bMeridian Bioscience Capital\b"

# 错误用法检查（大小写错误）
MERIDIAN_LOWERCASE = r"\bmeridian\b"
MERIDIAN_UPPERCASE = r"\bMERIDIAN\b"

# 混合使用检查（同一文档中检测）
MERIDIAN_MIXED_USAGE = ["Meridian", "Meridian Life Sciences", "Meridian Bioscience Capital"]
```

### 2.2 文档类型检查规则

| 文档类型 | 预期术语 | 检查规则 |
|----------|----------|----------|
| Canon Bible | Meridian | 检查是否使用"Meridian"作为通用简称 |
| Experience Bible | Meridian | 检查是否使用"Meridian"作为通用简称 |
| IA Master Table | Meridian | 检查是否使用"Meridian"作为通用简称 |
| Page Bible (官网页脚) | Meridian Life Sciences | 检查页脚是否使用全称 |
| Page Bible (其他) | Meridian | 检查是否使用"Meridian"作为通用简称 |
| Forum Bible | Meridian | 检查是否使用"Meridian"作为通用简称 |
| OA Bible | Meridian | 检查是否使用"Meridian"作为通用简称 |
| 新闻/资本相关页 | Meridian Bioscience Capital | 检查资本语境是否使用资本品牌名 |

### 2.3 禁止项检查

- [ ] 禁止小写形式：`meridian`
- [ ] 禁止全大写形式：`MERIDIAN`
- [ ] 禁止混合使用：同一语境中交替使用不同名称
- [ ] 禁止错误组合：`Meridian Sciences`、`Meridian Capital` 等未定义变体

---

## 三、检查脚本模板

### 3.1 Python检查脚本

```python
#!/usr/bin/env python3
"""
Meridian术语使用规范检查工具
Usage: python meridian_checker.py <file_path>
"""

import re
import sys
from pathlib import Path
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class CheckResult:
    line_num: int
    line_content: str
    issue_type: str
    suggestion: str

class MeridianChecker:
    # 规范术语定义
    VALID_TERMS = {
        "Meridian": "通用简称",
        "Meridian Life Sciences": "正式全称",
        "Meridian Bioscience Capital": "对外资本品牌"
    }
    
    # 错误模式
    ERROR_PATTERNS = {
        r"\bmeridian\b": "小写错误，应使用首字母大写的Meridian",
        r"\bMERIDIAN\b": "全大写错误，应使用首字母大写的Meridian",
        r"\bMeridian\s+Sciences?\b": "错误组合，应使用Meridian Life Sciences",
        r"\bMeridian\s+Capital\b(?!\s+Bioscience)": "错误组合，应使用Meridian Bioscience Capital",
    }
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.results: List[CheckResult] = []
        
    def check_file(self) -> List[CheckResult]:
        """检查文件中的术语使用"""
        if not self.file_path.exists():
            print(f"Error: File not found: {self.file_path}")
            return []
            
        content = self.file_path.read_text(encoding='utf-8')
        lines = content.split('\n')
        
        # 统计术语使用
        term_usage = {term: 0 for term in self.VALID_TERMS}
        
        for line_num, line in enumerate(lines, 1):
            # 检查错误模式
            for pattern, suggestion in self.ERROR_PATTERNS.items():
                if re.search(pattern, line, re.IGNORECASE):
                    self.results.append(CheckResult(
                        line_num=line_num,
                        line_content=line.strip(),
                        issue_type="ERROR",
                        suggestion=suggestion
                    ))
            
            # 统计规范术语使用
            for term in self.VALID_TERMS:
                if term in line:
                    term_usage[term] += 1
        
        # 检查混合使用（同一文档使用多种形式）
        used_terms = [term for term, count in term_usage.items() if count > 0]
        if len(used_terms) > 1:
            # 检查是否在同一语境中混用（简单启发式：都出现在前100行内）
            self.results.append(CheckResult(
                line_num=0,
                line_content=f"检测到多种术语形式: {', '.join(used_terms)}",
                issue_type="WARNING",
                suggestion="确保不同术语用于不同语境，避免在同一语境中交替使用"
            ))
        
        return self.results
    
    def print_report(self):
        """打印检查报告"""
        print(f"\n{'='*60}")
        print(f"Meridian术语检查报告: {self.file_path}")
        print(f"{'='*60}")
        
        if not self.results:
            print("✅ 未发现问题")
            return
            
        errors = [r for r in self.results if r.issue_type == "ERROR"]
        warnings = [r for r in self.results if r.issue_type == "WARNING"]
        
        if errors:
            print(f"\n❌ 错误 ({len(errors)}项):")
            for r in errors:
                print(f"  行{r.line_num}: {r.suggestion}")
                print(f"    内容: {r.line_content[:80]}...")
                
        if warnings:
            print(f"\n⚠️  警告 ({len(warnings)}项):")
            for r in warnings:
                print(f"  {r.suggestion}")
                
        print(f"\n{'='*60}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python meridian_checker.py <file_path>")
        sys.exit(1)
        
    checker = MeridianChecker(sys.argv[1])
    checker.check_file()
    checker.print_report()
```

### 3.2 命令行快速检查

```bash
# 检查单个文件
grep -n -i "meridian" docs/zhen_suo_*.md | grep -v "Meridian\|Meridian Life Sciences\|Meridian Bioscience Capital"

# 统计各文档中Meridian术语使用频次
echo "=== Canon Bible ==="
grep -o "Meridian\|Meridian Life Sciences\|Meridian Bioscience Capital" docs/zhen_suo_canon_bible_v_2.md | sort | uniq -c

echo "=== IA Master Table ==="
grep -o "Meridian\|Meridian Life Sciences\|Meridian Bioscience Capital" docs/zhen_suo_information_architecture_master_table_v_2_batch_1.md | sort | uniq -c

echo "=== Page Bible ==="
grep -o "Meridian\|Meridian Life Sciences\|Meridian Bioscience Capital" docs/zhen_suo_page_bible_v_2_batch_1.md | sort | uniq -c

echo "=== Forum Bible ==="
grep -o "Meridian\|Meridian Life Sciences\|Meridian Bioscience Capital" docs/zhen_suo_forum_bible_v_1_batch_2.md | sort | uniq -c

echo "=== OA Bible ==="
grep -o "Meridian\|Meridian Life Sciences\|Meridian Bioscience Capital" docs/zhen_suo_oa_bible_v_1.md | sort | uniq -c
```

---

## 四、CI/CD集成规范

### 4.1 GitHub Actions工作流

```yaml
name: Meridian Terminology Check

on:
  push:
    paths:
      - 'docs/*.md'
  pull_request:
    paths:
      - 'docs/*.md'

jobs:
  terminology-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Run Meridian terminology check
        run: |
          for file in docs/zhen_suo_*.md; do
            echo "Checking $file..."
            python scripts/meridian_checker.py "$file"
          done
      
      - name: Check for terminology table presence
        run: |
          # 检查关键文档是否包含术语规范表
          for file in docs/zhen_suo_canon_bible_v_2.md docs/zhen_suo_information_architecture_master_table_v_2_batch_1.md docs/zhen_suo_page_bible_v_2_batch_1.md docs/zhen_suo_forum_bible_v_1_batch_2.md docs/zhen_suo_oa_bible_v_1.md; do
            if ! grep -q "关键术语使用规范表" "$file"; then
              echo "❌ $file 缺少术语规范表"
              exit 1
            fi
          done
          echo "✅ 所有关键文档均包含术语规范表"
```

---

## 五、文档模板嵌入规范

### 5.1 标准文档头部模板

所有Bible类文档应在附录中包含：

```markdown
---

## 附录 X：关键术语使用规范表

| 术语 | 全称/官方名称 | 使用场景 | 备注 |
|------|--------------|----------|------|
| **Meridian** | Meridian Life Sciences | 通用简称，正典及内部文档首选 | 指代整个组织性系统 |
| **Meridian Life Sciences** | Meridian Life Sciences | 正式场合、页脚、官方文件 | 组织的完整法定名称 |
| **Meridian Bioscience Capital** | Meridian Bioscience Capital | 对外资本品牌、投资语境、合法外壳 | 仅为合法世界中的"一张脸" |

### 使用规范说明
1. **Meridian**：作为通用简称，在 Canon Bible、Experience Bible 及内部技术文档中优先使用
2. **Meridian Life Sciences**：在需要体现正式性、法律文本、页脚标注时使用
3. **Meridian Bioscience Capital**：仅在涉及资本运作、投资关系、上市披露等场景使用，强调其"外壳"属性
4. 禁止混用：同一文档中应保持术语一致性，避免在同一语境中交替使用不同名称

---
```

### 5.2 新文档创建检查清单

- [ ] 文档头部包含版本声明
- [ ] 文档包含术语规范表（附录形式）
- [ ] 文档中Meridian术语使用符合规范表定义
- [ ] 已通过自动化术语检查脚本

---

## 六、术语使用决策树

```
开始
  │
  ├─ 是否涉及资本运作/投资关系/上市披露？
  │   ├─ 是 → 使用 "Meridian Bioscience Capital"
  │   └─ 否 → 继续
  │
  ├─ 是否为正式场合/法律文本/页脚标注？
  │   ├─ 是 → 使用 "Meridian Life Sciences"
  │   └─ 否 → 继续
  │
  └─ 默认 → 使用 "Meridian"
```

---

*本规范为《镇锁》Meridian术语使用的自动化检查标准。*
*所有文档必须通过本规范定义的自动化检查后方可合并。*
