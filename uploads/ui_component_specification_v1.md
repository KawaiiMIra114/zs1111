# UI Component Specification v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **说明**: 从《页面设计圣经》中提取的核心 UI 组件原子规范，确保全站视觉一致性。

---

## 一、基础排版组件 (Typography Components)

| 组件名 | CSS Class | 样式特征 | 适用场景 |
|--------|-----------|----------|----------|
| **Mono-Body** | `.font-mono` | `Consolas, monospace`, 14px, #E0E0E0 | SR/OA/TM 层正文 |
| **Serif-Narrative** | `.font-serif` | `Georgia, serif`, 16px, #D0D0D0 | CL/FR/SA 层叙事文本 |
| **Glitch-Header** | `.text-glitch` | 带有 CSS 动画的文字错位效果 | 关键证据标题、系统报错 |

---

## 二、交互反馈组件 (Interaction Components)

### 2.1 搜索输入框 (Search Input)
- **常态**: 黑色背景，绿色边框 (#00FF41)，光标闪烁频率 1s。
- **聚焦态**: 边框亮度提升，底部出现扫描线动画。
- **受限态**: 输入框变为灰色，提示文字显示“投影边界溢出...”。

### 2.2 证据卡片 (Evidence Card)
- **结构**: 顶部为 Visible Label，中部为预览摘要，底部为元数据（时间/来源）。
- **悬停效果**: 卡片轻微上浮 (translateY(-2px))，右侧出现金色指示条。
- **点击反馈**: 瞬间缩小至 98% 后展开详情页。

---

## 三、层级专属组件 (Layer-Specific Components)

- **CL/SR 层**: 模拟浏览器窗口框架，包含伪造的地址栏和状态码。
- **FR 层**: 论坛帖子容器，支持嵌套回复的缩进线与头像占位符。
- **OA 层**: 终端面板，包含左上角的 `[SYS::MONITOR]` 标识和右下角的系统时间。
- **TM 层**: 全屏星图容器，节点采用 SVG 绘制，连线使用 Canvas 渲染以保证性能。

---

## 四、无障碍与兼容性 (A11y & Compatibility)

- **对比度**: 所有正文文本与背景的对比度不低于 4.5:1。
- **焦点管理**: 键盘 Tab 键跳转顺序必须符合 DOM 逻辑，焦点环颜色设为高亮黄 (#FFFF00)。
- **屏幕阅读器**: 所有装饰性图标必须设置 `aria-hidden="true"`，关键状态变更需触发 `aria-live` 播报。
