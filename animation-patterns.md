# 动效模式参考

四种品牌风格的动效规范，以及5种版式级动效recipe。

---

## 四风格动效配置

| 参数 | 严肃风 | 商业办公风 | 温柔风 | 活泼风 |
|------|--------|-----------|--------|--------|
| **时长** | 0.3s | 0.45s | 0.6s | 0.5s |
| **缓动** | ease-out | cubic-bezier(0.16,1,0.3,1) | cubic-bezier(0.25,0.46,0.45,0.94) | cubic-bezier(0.34,1.56,0.64,1) |
| **位移** | 0px（仅淡入） | 14px fade-up | 20px 柔和fade-up | scale(0.95→1) 弹入 |
| **stagger间隔** | 60ms | 75ms | 100ms | 80ms |
| **感觉** | 极简、克制 | 干练、专业 | 温和、舒适 | 活力、弹性 |

---

## 入场动画CSS

```css
/* ===========================================
   基础入场动画 — 所有风格共享 .reveal 类
   具体参数由 CSS 变量控制
   =========================================== */
.reveal {
    opacity: 0;
    transform: translateY(var(--anim-translate, 14px));
    transition:
        opacity var(--anim-duration, 0.45s) var(--anim-easing, cubic-bezier(0.16,1,0.3,1)),
        transform var(--anim-duration, 0.45s) var(--anim-easing, cubic-bezier(0.16,1,0.3,1));
}

.slide.visible .reveal {
    opacity: 1;
    transform: translateY(0);
}

/* 严肃风覆盖 — 仅淡入，无位移 */
[data-style="formal"] .reveal {
    transform: none;
}

/* 活泼风覆盖 — 弹入scale */
[data-style="lively"] .reveal {
    transform: scale(0.95);
}
[data-style="lively"] .slide.visible .reveal {
    transform: scale(1);
}
```

### Stagger 逐项入场

```css
.reveal:nth-child(1) { transition-delay: calc(var(--stagger, 75ms) * 0); }
.reveal:nth-child(2) { transition-delay: calc(var(--stagger, 75ms) * 1); }
.reveal:nth-child(3) { transition-delay: calc(var(--stagger, 75ms) * 2); }
.reveal:nth-child(4) { transition-delay: calc(var(--stagger, 75ms) * 3); }
.reveal:nth-child(5) { transition-delay: calc(var(--stagger, 75ms) * 4); }
.reveal:nth-child(6) { transition-delay: calc(var(--stagger, 75ms) * 5); }

> **注意**：`nth-child` 计数基于父容器的**所有子元素**（而非仅 `.reveal` 元素）。当 flex/grid 容器内有额外包装层 `<div>` 时，索引会错位。如需精确控制 stagger，使用内联 `style="transition-delay: calc(var(--stagger, 75ms) * N)"` 手动指定。
```

---

## 5种版式级动效Recipe

从guizang-ppt-skill吸收并简化的动效系统。通过 `data-animate` 属性在 `<section>` 上选择recipe。

### Recipe 1：cascade（默认）

**触发**：不写 `data-animate` 即为此值

**行为**：所有 `.reveal` 元素按DOM顺序逐个stagger淡入

**适合**：大部分内容页（KPI、列表、图文混排、表格）

```html
<section class="slide">
  <div class="slide-header">
    <h2 class="reveal">标题</h2>
  </div>
  <div class="slide-body">
    <p class="reveal">内容</p>
    <div class="kpi-card reveal">...</div>
  </div>
</section>
```

### Recipe 2：hero

**触发**：封面页/章节分隔页自动使用

**行为**：更慢节奏的stagger，仪式感强，间隔加倍

**适合**：封面页、章节分隔页、结尾页

```html
<section class="slide title-slide" data-animate="hero">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">标签</p>
    <h1 class="reveal" style="font-size:var(--title-size);color:var(--brand-green);">大标题</h1>
    <div class="brand-rule reveal" aria-hidden="true"></div>
    <p class="reveal">副标题</p>
  </div>
</section>
```

**CSS覆盖**：
```css
[data-animate="hero"] .reveal:nth-child(n) {
    transition-delay: calc(var(--stagger, 75ms) * 2 * var(--child-index, 1));
}
```

### Recipe 3：quote

**触发**：`data-animate="quote"`

**行为**：其他元素先出现，引用行逐句揭示，每句间隔较长

**适合**：大引用页、金句页、核心观点页

```html
<section class="slide" data-animate="quote">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">核心观点</p>
  </div>
  <div class="slide-body" style="align-content:center;">
    <blockquote style="font-size:var(--title-size);font-weight:700;line-height:1.2;">
      <span class="reveal" data-anim="line" style="display:block;">"没有交接，</span>
      <span class="reveal" data-anim="line" style="display:block;">所有人都在构建。"</span>
    </blockquote>
    <p class="reveal" style="font-size:var(--small-size);color:var(--text-tertiary);">— 出处</p>
  </div>
</section>
```

### Recipe 4：directional

**触发**：`data-animate="directional"`

**行为**：左列从左滑入 → 短暂停顿 → 右列从右滑入

**适合**：对比页、Before/After页

```html
<section class="slide" data-animate="directional">
  <div class="slide-header">
    <h2 class="reveal">对比标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:1fr 1fr;gap:var(--content-gap);">
    <div class="reveal" data-anim="left">
      <!-- 左列内容 -->
    </div>
    <div class="reveal" data-anim="right">
      <!-- 右列内容 -->
    </div>
  </div>
</section>
```

**CSS**：
```css
[data-animate="directional"] [data-anim="left"] {
    transform: translateX(calc(-1 * clamp(30px, 4cqw, 60px)));
}
[data-animate="directional"] [data-anim="right"] {
    transform: translateX(clamp(30px, 4cqw, 60px));
    transition-delay: 0.2s;
}
```

### Recipe 5：pipeline

**触发**：`data-animate="pipeline"`

**行为**：步骤默认低透明度（15%），按→/空格逐个点亮，全部点亮后才可翻页

**适合**：流程页、步骤讲解页

```html
<section class="slide" data-animate="pipeline">
  <div class="slide-header">
    <h2 class="reveal">流程标题</h2>
  </div>
  <div class="slide-body">
    <div style="display:flex;gap:var(--content-gap);">
      <div class="reveal" data-anim="step">
        <span class="tag">01</span>
        <p>步骤1</p>
      </div>
      <div class="reveal" data-anim="step">
        <span class="tag">02</span>
        <p>步骤2</p>
      </div>
      <div class="reveal" data-anim="step">
        <span class="tag">03</span>
        <p>步骤3</p>
      </div>
    </div>
  </div>
</section>
```

---

## Recipe选择决策树

1. **是封面/章节分隔/结尾页？** → `data-animate="hero"`（或不写，自动hero）
2. **是大引用金句页？** → `data-animate="quote"`
3. **是左右对比页？** → `data-animate="directional"`
4. **是流程步骤讲解？** → `data-animate="pipeline"`
5. **其他所有正文页** → 不写，默认cascade

---

## 给元素加 `.reveal` 的规则

**应该加**：
- 每一层有独立语义的块：章节标签、标题、副标题、正文段落、KPI卡片、callout、图片
- 多列结构里每一列

**不应该加**：
- 容器（`.stat-grid` / `.slide-body`）— 只加给叶子元素
- 每个 `<li>` — 一般在 `<ul>` 层加就够
- 不想要动画的过渡页 — 不加即可

---

## 效果→感觉映射

| 感觉 | 动画 | 视觉提示 |
|------|------|---------|
| **专业/克制** | 0.3s极简淡入，无位移 | 严肃风：直角、细线、无装饰 |
| **干练/高效** | 0.45s fade-up 14px | 商业办公风：accent bar、标准留白 |
| **温和/舒适** | 0.6s柔和fade-up 20px | 温柔风：圆角、浅绿底、宽松 |
| **活力/创意** | 0.5s弹入scale | 活泼风：大圆角、tag标签、弹性 |

---

## Troubleshooting

| 问题 | 修复 |
|------|------|
| 字体未加载 | 检查Google Fonts URL；确保CSS中字体名匹配 |
| 动画未触发 | 验证IntersectionObserver运行中；检查 `.visible` 类是否添加 |
| 滚动吸附失效 | 确保html有 `scroll-snap-type: y mandatory`；每页需要 `scroll-snap-align: start` |
| 移动端问题 | 768px断点禁用重度效果；测试触摸事件；减少动画数量 |
| 性能问题 | 谨慎使用 `will-change`；优先 `transform`/`opacity` 动画；节流滚动处理 |
| 严肃风仍有位移 | 检查 `[data-style="formal"]` 选择器是否生效 |
| 活泼风弹跳过度 | 调整 `cubic-bezier(0.34,1.56,0.64,1)` 第二个值（1.56→1.3减弱弹跳） |
