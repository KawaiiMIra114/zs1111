# Performance Degradation Plan v1.0

> **文档版本**: v1.0  
> **创建日期**: 2026-04-10  
> **说明**: 本文档定义《镇锁》ARG 项目在不同性能环境下的资源加载策略、动效降级方案及离线可用性规范。

---

## 一、性能分级标准 (Performance Tiers)

| 等级 | 设备特征 | 目标帧率 | 视觉表现 |
|------|----------|----------|----------|
| **Tier 1 (High)** | 最新旗舰手机/PC, GPU强劲 | 60 FPS | 完整道教动效（罡气流动、星辰爆发） |
| **Tier 2 (Mid)** | 3年内主流设备 | 30 FPS | 简化粒子效果，保留核心转场 |
| **Tier 3 (Low)** | 老旧设备/低端安卓机 | 静态展示 | 禁用所有 WebGL/Canvas 动效，仅保留 CSS 过渡 |

**检测机制**:
- 前端在首次加载时执行 `navigator.hardwareConcurrency` 和简单的 Canvas 渲染测试。
- 根据测试结果将用户归类到对应 Tier，并将配置存入 `localStorage`。

---

## 二、资源加载策略 (Resource Loading)

### 2.1 懒加载 (Lazy Loading)
- **图片资源**: 所有非首屏可见的图片（如 SA 层的证据包截图、OA 层的监控图表）均采用 `loading="lazy"`。
- **字体文件**: TM 层的篆书字体文件（通常较大）应在检测到用户进入 TM 层后才开始预加载。

### 2.2 预加载 (Preloading)
- **关键路径**: Phase 1 的 CL/SR 层核心文案和样式表必须通过 `<link rel="preload">` 优先加载。
- **终局资源**: 不得在早期按碎片数静默预加载带有 `TM`、`ending`、`TaiYiJiuKu`、`A/B/C` 等可读名称的资源包。需要预加载时只能使用不含剧情语义的 opaque chunk 名，并在进入 `TM-HUB-01` 后再加载结局专属媒体。

### 2.3 缓存策略 (Caching)
- **Service Worker**: 实施“Cache First”策略。所有静态资源（HTML/CSS/JS/Images）一旦缓存，优先从本地读取。
- **API 缓存**: `GET /api/state/{user_id}` 的结果缓存 5 分钟，减少服务器压力。

---

## 三、动效降级方案 (Animation Degradation)

### 3.1 TM 层星空背景
- **Tier 1**: 使用 Three.js 渲染动态 3D 星空，支持鼠标交互视差。
- **Tier 2**: 使用 CSS Keyframes 实现 2D 星星闪烁。
- **Tier 3**: 使用一张压缩后的静态 JPG 背景图。

### 3.2 页面碎裂动效 (Violent Presentation)
- **Tier 1**: 基于 Canvas 的物理引擎模拟页面破碎飞溅。
- **Tier 2/3**: 使用 CSS `clip-path` 配合透明度渐变模拟“消失”效果。

### 3.3 罡气流动边框
- **Tier 1**: SVG 滤镜实现的流体光效。
- **Tier 2/3**: 简单的 CSS `border-color` 周期性变化。

---

## 四、离线可用性 (Offline Availability)

### 4.1 核心剧情离线化
- **目标**: 确保玩家在地铁、电梯等无网环境下仍能阅读已解锁的剧情页面。
- **实现**: Service Worker 拦截所有 Page ID 对应的 HTML 请求，并写入 IndexedDB。

### 4.2 离线状态提示
- 当检测到网络断开时，在页面顶部显示一条细微的道教风格提示条：“当前处于离线投影模式，部分检索功能受限”。
- **禁止行为**: 不得弹出原生的“网络连接中断”浏览器警告，以免破坏沉浸感。

### 4.3 离线操作队列
- 玩家在离线状态下触发的碎片收集动作，应暂存于本地队列。
- 网络恢复后，自动按顺序同步至后端数据库。

---

## 五、监控与报警 (Monitoring & Alerting)

- **性能指标**: 监控 LCP (Largest Contentful Paint) 和 FID (First Input Delay)。
- **报警阈值**: 
  - 若 Tier 1 设备的 LCP > 2.5s，触发 P1 级报警。
  - 若 API 错误率 > 1%，触发 P0 级报警。
