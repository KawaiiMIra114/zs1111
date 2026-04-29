# 推送《镇锁》文档到 GitHub 仓库计划

## 概述

将 `/workspace/` 中所有有效的《镇锁》项目文档推送到 GitHub 仓库 `https://github.com/[USERNAME]/zs1111`。

**用户信息**：
- 邮箱：[EMAIL]
- 用户名：[USERNAME]
- 仓库：[USERNAME]/zs1111

---

## 当前状态分析

| 项目 | 状态 |
|------|------|
| Git | ✅ 已安装 (v2.34.1) |
| gh CLI | ❌ 未安装，需先安装 |
| .git 目录 | ❌ /workspace/ 下不存在，需初始化 |
| 文档总数 | 14 个 .md + 2 个 .docx（根目录）+ 35 个 .md（.uploads/）+ 5 个 .md（.trae/documents/）= **56 个文件** |

---

## 执行步骤

### Step 1：安装 gh CLI

```bash
# 安装 GitHub CLI
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt install gh -y
gh --version
```

### Step 2：gh 认证

由于是远程沙箱环境，无法进行交互式浏览器登录。需要用户提供 GitHub Personal Access Token (PAT)。

**认证方式**：
```bash
echo "ghp_xxxxx" | gh auth login --with-token
gh auth setup-git
```

> ⚠️ 如果用户无法提供 PAT，备选方案：直接使用 `git remote add origin` + HTTPS URL 推送（需要用户名+token 作为密码）。

### Step 3：初始化 Git 仓库

```bash
cd /workspace
git init
git config user.email "[EMAIL]"
git config user.name "[USERNAME]"
```

### Step 4：创建 .gitignore

排除不需要推送的文件：
```
.trae/
```

> 注意：`.uploads/` 目录包含 35 个重要的 Bible/IA/设计文档，**必须推送**。
> `.trae/documents/` 包含审查计划和修复计划，属于工作过程文件，**排除**。

### Step 5：添加所有有效文档

```bash
cd /workspace
git add *.md *.docx .uploads/
```

这将添加：
- 根目录 14 个 .md 文件
- 根目录 2 个 .docx 文件
- .uploads/ 下 35 个 .md 文件
- **排除** .trae/ 目录（工作过程文件）

### Step 6：创建初始提交

```bash
git commit -m "docs: 初始化《镇锁》项目文档

包含 51 个文档文件：
- 14 个核心设计/文案 .md 文件
- 2 个审查计划 .docx 文件
- 35 个 Bible/IA/设计规范 .md 文件（.uploads/）
"
```

### Step 7：添加远程仓库并推送

**方案 A（使用 gh CLI，推荐）**：
```bash
gh repo create [USERNAME]/zs1111 --public --source=. --remote=origin --push
```

**方案 B（仓库已存在，直接推送）**：
```bash
git remote add origin https://github.com/[USERNAME]/zs1111.git
git branch -M main
git push -u origin main
```

---

## 假设与决策

1. **仓库已存在**：用户提供的 URL `https://github.com/[USERNAME]/zs1111` 暗示仓库已创建，使用方案 B
2. **排除 .trae/**：该目录为 SOLO 工作过程文件，不属于项目文档
3. **包含 .uploads/**：该目录包含大量核心 Bible 文档，必须推送
4. **认证方式**：需要用户提供 GitHub PAT 或确认仓库是否允许 HTTPS 推送

---

## 验证步骤

1. `git status` 确认 51 个文件已暂存
2. `git log --oneline` 确认提交成功
3. `git remote -v` 确认远程仓库配置正确
4. 推送后在浏览器访问 `https://github.com/[USERNAME]/zs1111` 确认文件已上传
