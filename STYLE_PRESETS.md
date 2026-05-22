# 企业级PPT风格预设

四种品牌合规风格，共享白底+品牌绿+LOGO基础，仅在圆角/装饰/留白/动画做差异化。

**视口CSS**：必须包含 [viewport-base.css](viewport-base.css)。以下Canvas CSS覆盖viewport-base.css中的冲突规则。

---

## 共享品牌基础色（所有风格共用）

```css
:root {
    /* 页面底色 — 纯白 */
    --bg-primary:          #ffffff;
    --bg-secondary:        #f7faf8;       /* 近白底色块 */
    --bg-tertiary:         #fbfcfb;       /* 更浅底嵌套 */

    /* 品牌主色 — 企业绿 */
    --brand-green:         #00A758;
    --brand-green-dark:    #007a3e;       /* Hover/标题/强调 */
    --brand-green-soft:    #e6f5ed;       /* 浅绿底/callout背景 */
    --brand-green-ultra:   rgba(0,167,88,0.06);  /* 微光高亮底 */
    --sidebar-bg:          #e6f5ed;              /* 浅绿色侧边栏背景，与 brand-green-soft 同值 */

    /* 辅助色 — 企业蓝（双色交替用，严禁渐变） */
    --accent-navy:         #024097;       /* 辅助蓝主色 */
    --accent-navy-dark:    #02306f;       /* 按压/深底色 */
    --accent-navy-soft:    #e8edf6;       /* 浅蓝底/callout背景 */
    --accent-navy-ultra:   rgba(2,64,151,0.06);  /* 微光高亮底 */
    --divider-cool:        #dde3ec;       /* 蓝系分割线（配合navy表面使用） */

    /* 辅助色 — 深灰/黑 */
    --text-primary:        #0f1a13;       /* 正文/标题 */
    --text-secondary:      #5a6b60;       /* 副标题/说明 */
    --text-tertiary:       #8a9b90;       /* 注释/标签 */
    --divider:             #e5ebe7;       /* 分割线 */

    /* 字体 */
    --font-display:        "Noto Sans SC", "Manrope", sans-serif;
    --font-body:           "Noto Sans SC", "Manrope", sans-serif;
}
```

---

## 风格1：严肃风

**感觉**：专业、权威、极简、制度感

**适合**：制度宣导、合规报告、年度审计、正式通报

```css
:root {
    /* 继承共享品牌基础色 */
    --style-variant:       "formal";

    /* 圆角 — 直角到底 */
    --corner-radius:       0px;
    --corner-radius-sm:    0px;
    --corner-radius-lg:    0px;

    /* 装饰 — 极简但有填充 */
    --accent-bar-height:   1px;
    --accent-bar-style:    solid;              /* 1px绿色细线 */
    --card-border:         none;
    --card-bg:             var(--brand-green-soft);  /* 浅绿底填充，避免页面太空旷 */
    --callout-style:       border-left;        /* 绿色左边框 */
    --callout-bg:          var(--brand-green-soft);  /* 浅绿底callout */

    /* 留白 — 紧凑 */
    --content-density:     compact;
    --slide-padding:       clamp(1.5rem, 4cqw, 4rem);
    --content-gap:         clamp(0.6rem, 1.5cqw, 1.5rem);
    --section-gap:         clamp(1.5rem, 3cqw, 3rem);

    /* 自适应字号（页面标题冻结，非标题+2.5级） */
    --title-size:          clamp(2.1rem, 2.5cqw, 4.2rem);
    --content-title-size:  clamp(2.2rem, 2.6cqw, 4.5rem);  /* 内容页标题 冻结 */
    --h2-size:             clamp(2.0rem, 2.55cqw, 4.0rem);
    --h3-size:             clamp(1.75rem, 2.15cqw, 3.4rem);
    --subtitle-size:       clamp(1.6rem, 2.0cqw, 3.2rem);
    --body-size:           clamp(1.4rem, 1.75cqw, 2.8rem);
    --body-l1:             clamp(1.1rem, 1.40cqw, 2.2rem);    /* 注释/次要文字 */
    --body-desc:           clamp(1.2rem, 1.65cqw, 2.4rem);    /* 模块描述/解释专用 */
    --body-l2:             clamp(1.1rem, 1.35cqw, 2.0rem);
    --small-size:          clamp(1.1rem, 1.45cqw, 2.2rem);
    --stat-size:           clamp(2.5rem, 2.85cqw, 5.5rem);

    /* 行距 — 中文紧凑排版（compact密度下 viewport-base.css 会进一步收紧 body 到 1.55） */
    --line-height-title:   1.5;
    --line-height-body:    1.9;
    --line-height-tight:   1.8;

    /* 动画 — 极简 */
    --anim-duration:       0.3s;
    --anim-easing:         ease-out;
    --anim-translate:      0px;               /* 无位移，仅淡入 */
}
```

**签名元素**：
- 1px品牌绿细线作为标题下accent bar
- 无任何圆角，所有元素直角
- 卡片无边框但有浅绿底色填充（#e6f5ed），不纯靠间距区分
- callout用绿色左边框 + 浅绿底，提供视觉填充
- 控制留白，信息密度高但不拥挤，避免页面太空旷

---

## 风格2：商业办公风（默认）

**感觉**：干练、高效、专业、标准商务

**适合**：工作汇报、季度总结、项目进度、客户路演

```css
:root {
    --style-variant:       "business";

    /* 圆角 — 微圆角 */
    --corner-radius:       2px;
    --corner-radius-sm:    1px;
    --corner-radius-lg:    4px;

    /* 装饰 — accent bar */
    --accent-bar-height:   3px;
    --accent-bar-style:    solid;
    --card-border:         1px solid var(--divider);
    --card-bg:             var(--bg-secondary);
    --callout-style:       border-left;
    --callout-bg:          var(--bg-secondary);

    /* 留白 — 标准 */
    --content-density:     normal;
    --slide-padding:       clamp(1.8rem, 5cqw, 5rem);
    --content-gap:         clamp(0.8rem, 2cqw, 1.75rem);
    --section-gap:         clamp(2rem, 4cqw, 4rem);

    /* 自适应字号（页面标题冻结，非标题+2.5级） */
    --title-size:          clamp(2.1rem, 2.5cqw, 4.2rem);
    --content-title-size:  clamp(2.2rem, 2.6cqw, 4.5rem);  /* 内容页标题 冻结 */
    --h2-size:             clamp(2.0rem, 2.55cqw, 4.0rem);
    --h3-size:             clamp(1.75rem, 2.15cqw, 3.4rem);
    --subtitle-size:       clamp(1.6rem, 2.0cqw, 3.2rem);
    --body-size:           clamp(1.4rem, 1.75cqw, 2.8rem);
    --body-l1:             clamp(1.1rem, 1.40cqw, 2.2rem);    /* 注释/次要文字 */
    --body-desc:           clamp(1.2rem, 1.65cqw, 2.4rem);    /* 模块描述/解释专用 */
    --body-l2:             clamp(1.1rem, 1.35cqw, 2.0rem);
    --small-size:          clamp(1.1rem, 1.45cqw, 2.2rem);
    --stat-size:           clamp(2.5rem, 2.85cqw, 5.5rem);

    /* 行距 — 中文标准排版 */
    --line-height-title:   1.5;
    --line-height-body:    1.9;
    --line-height-tight:   1.8;

    /* 动画 — 标准fade-up */
    --anim-duration:       0.45s;
    --anim-easing:         cubic-bezier(0.16, 1, 0.3, 1);
    --anim-translate:      14px;
}
```

**签名元素**：
- 纯绿单线accent rule：短粗绿条（4cqw），无灰尾
  ```html
  <div class="brand-rule" aria-hidden="true"></div>
  ```
  ```css
  .brand-rule {
    display: inline-flex; align-items: center; gap: clamp(3px, 0.4cqw, 6px);
  }
  .brand-rule::before {
    content: ''; display: block;
    width: clamp(36px, 4cqw, 60px); height: 3px;
    background: var(--brand-green); border-radius: var(--corner-radius-sm);
  }
  .brand-rule::after {
    content: ''; display: block;
    width: clamp(14px, 1.6cqw, 24px); height: 3px;
    background: var(--text-secondary); border-radius: var(--corner-radius-sm); opacity: 0.4;
  }
  /* 深色背景变体：灰尾改为白色 */
  .brand-rule.on-dark::after {
    background: #ffffff; opacity: 0.5;
  }
  ```
- 卡片：浅灰底 + 微线边框
- callout：浅灰底 + 绿色左边框
- KPI数字在品牌绿和深灰间交替

---

## 风格3：温柔风

**感觉**：亲和、清晰、舒适、易懂

**适合**：培训课件、知识分享、新人引导、文化宣导

```css
:root {
    --style-variant:       "gentle";

    /* 圆角 — 柔圆角 */
    --corner-radius:       8px;
    --corner-radius-sm:    6px;
    --corner-radius-lg:    12px;

    /* 装饰 — 浅绿背景块 */
    --accent-bar-height:   3px;
    --accent-bar-style:    solid;
    --card-border:         none;
    --card-bg:             var(--brand-green-soft);
    --callout-style:       border-left;
    --callout-bg:          var(--brand-green-soft);

    /* 留白 — 宽松 */
    --content-density:     relaxed;
    --slide-padding:       clamp(2rem, 5cqw, 5rem);
    --content-gap:         clamp(1rem, 2.5cqw, 2rem);
    --section-gap:         clamp(2rem, 4cqw, 4rem);

    /* 自适应字号（页面标题冻结，非标题+2.5级） */
    --title-size:          clamp(2.1rem, 2.5cqw, 4.2rem);
    --content-title-size:  clamp(2.2rem, 2.6cqw, 4.5rem);  /* 内容页标题 冻结 */
    --h2-size:             clamp(2.0rem, 2.55cqw, 4.0rem);
    --h3-size:             clamp(1.75rem, 2.15cqw, 3.4rem);
    --subtitle-size:       clamp(1.6rem, 2.0cqw, 3.0rem);
    --body-size:           clamp(1.5rem, 1.85cqw, 3.0rem);
    --body-l1:             clamp(1.2rem, 1.50cqw, 2.4rem);    /* 注释/次要文字 */
    --body-desc:           clamp(1.3rem, 1.75cqw, 2.5rem);    /* 模块描述/解释专用 */
    --body-l2:             clamp(1.2rem, 1.55cqw, 2.2rem);
    --small-size:          clamp(1.2rem, 1.60cqw, 2.4rem);
    --stat-size:           clamp(2.5rem, 2.85cqw, 5.5rem);

    /* 行距 — 中文宽松排版 */
    --line-height-title:   1.6;
    --line-height-body:    2.05;
    --line-height-tight:   1.9;

    /* 动画 — 柔和 */
    --anim-duration:       0.6s;
    --anim-easing:         cubic-bezier(0.25, 0.46, 0.45, 0.94);
    --anim-translate:      20px;
}
```

**签名元素**：
- 浅绿背景块作为卡片底色
- 绿色左边框callout（callout-bg: var(--brand-green-soft)）
- 宽松留白，内容不拥挤
- 步骤/列表项前使用浅绿圆角tag编号
- 图片带8px圆角

---

## 风格4：活泼风

**感觉**：开放、创意、活力、轻松

**适合**：团建活动、创新提案、年会回顾、头脑风暴

```css
:root {
    --style-variant:       "lively";

    /* 圆角 — 弹圆角 */
    --corner-radius:       12px;
    --corner-radius-sm:    8px;
    --corner-radius-lg:    16px;

    /* 装饰 — 绿色tag/条纹 */
    --accent-bar-height:   4px;
    --accent-bar-style:    solid;
    --card-border:         none;
    --card-bg:             #ffffff;
    --callout-style:       tag;               /* tag标签式callout */
    --callout-bg:          var(--brand-green-soft);

    /* 留白 — 弹性 */
    --content-density:     flexible;
    --slide-padding:       clamp(1.8rem, 5cqw, 5rem);
    --content-gap:         clamp(0.8rem, 2cqw, 1.75rem);
    --section-gap:         clamp(2rem, 4cqw, 4rem);

    /* 自适应字号（页面标题冻结，非标题+2.5级） */
    --title-size:          clamp(2.1rem, 2.5cqw, 4.2rem);
    --content-title-size:  clamp(2.2rem, 2.6cqw, 4.5rem);  /* 内容页标题 冻结 */
    --h2-size:             clamp(2.0rem, 2.55cqw, 4.0rem);
    --h3-size:             clamp(1.75rem, 2.15cqw, 3.4rem);
    --subtitle-size:       clamp(1.6rem, 2.0cqw, 3.2rem);
    --body-size:           clamp(1.4rem, 1.75cqw, 2.8rem);
    --body-l1:             clamp(1.1rem, 1.40cqw, 2.2rem);    /* 注释/次要文字 */
    --body-desc:           clamp(1.2rem, 1.65cqw, 2.4rem);    /* 模块描述/解释专用 */
    --body-l2:             clamp(1.1rem, 1.35cqw, 2.0rem);
    --small-size:          clamp(1.1rem, 1.45cqw, 2.2rem);
    --stat-size:           clamp(2.5rem, 2.85cqw, 5.5rem);

    /* 行距 — 中文标准排版 */
    --line-height-title:   1.5;
    --line-height-body:    1.9;
    --line-height-tight:   1.8;

    /* 动画 — 弹入 */
    --anim-duration:       0.5s;
    --anim-easing:         cubic-bezier(0.34, 1.56, 0.64, 1);  /* spring-like */
    --anim-translate:      14px;
}
```

**签名元素**：
- 绿色tag标签（圆角12px药丸形状）标注分类/编号
  ```html
  <span class="tag" style="display:inline-block;padding:0.2em 0.8em;background:var(--brand-green);color:#fff;border-radius:var(--corner-radius);font-size:var(--small-size);font-weight:600;">标签</span>
  ```
- KPI卡片带绿色圆角tag
- 步骤编号用绿色圆形/圆角方块
- 图片带12px圆角
- accent bar可使用渐变绿色（绿→浅绿）

---

## 中文大标题字号分档（所有风格通用）

中文方块字视觉面积比英文大，不能直接套英文hero字号。生成前按以下规则降级：

**封面页标题字号规范**（最高优先级，NON-NEGOTIABLE）：

| 页面类型 | 标题字号 | 说明 |
|---------|---------|------|
| **封面页标题** | `var(--hero-size)` 6.4cqw | 最大字号，视觉焦点，使用 `.h-hero` 类 |

**规则**：
1. 封面页标题**必须**使用 `var(--hero-size)`（6.4cqw），对应 CSS 类 `.h-hero`
2. **严禁**在封面页使用 `var(--content-title-size)`（2.6cqw）或更小的内容页字号

**章节分隔页 vs 结尾页标题字号**（NON-NEGOTIABLE）：

| 页面类型 | 标题字号 | 说明 |
|---------|---------|------|
| 章节分隔页标题 | `var(--section-title-size)` 5.2cqw | **比封面页小2号** |
| 结尾页标题 | `var(--section-title-size)` 5.2cqw | 与章节分隔页同级 |

**内容页中文大标题分档**（仅适用于内容页）：

**注意**：所有内容页标题使用 `--content-title-size`（2.6cqw，冻结不变），以下分档仅在特殊情况下参考：

| 标题形态 | 推荐字号 | 说明 |
|---------|---------|------|
| 1行，≤8个中文字符 | `2.6cqw`（--content-title-size） | 内容页大标题（默认，冻结） |
| 2行，每行≤8个中文字符 | `2.3cqw` | 内容页长标题 |
| 2行，任一行9-12个中文字符 | `2.0cqw` | 内容页超长标题 |
| 3行或更长 | 优先改写标题；不得已用 `1.7cqw` | 内容页多行标题 |

**规则**：
1. 封面页使用 `var(--hero-size)` (6.4cqw)，严禁在内容页/章节分隔页使用
2. 章节分隔页/结尾页标题必须使用 `var(--section-title-size)`（5.2cqw），严禁使用 5.8cqw 或更高级别
3. 内容页分档表**仅适用于内容页**，封面页必须用 `var(--hero-size)`（6.4cqw）
4. 中文标题优先改短，其次降字号；不要让标题挤占下方图文区域

**图片与文字字号协调规则**（NON-NEGOTIABLE）：

| 场景 | 规则 | 示例 |
|------|------|------|
| 图片 + 说明文字 | 说明文字字号 ≥ 图片标题字号 - 1级 | 图片标题用 body-size(2.4cqw)，说明文字最小 body-l1(2.0cqw) |
| 图片 + 段落文字 | 段落文字字号 ≥ 图片相关文字 - 1级 | 图片旁边正文用 body-size(2.4cqw)，其他文字最小 body-l1(2.0cqw) |
| 多图排版 | 所有文字字号不得小于最小图片说明 - 1级 | 最小图片说明用 body-l1(2.0cqw)，全页文字最小 body-l2(1.8cqw) |

**规则**：
1. 图片相关文字（标题/说明/标注）是视觉锚点，其他文字不得与其产生过大字号落差
2. 字号层级差值最大为 1 级（如 body-size → body-l1 可以，body-size → small-size 不行）
3. 确保图文混排时的视觉平衡，避免文字“配不上”图片
4. 如果页面无图片，此规则不适用

---

## 内容密度→字号映射

不同办公用途对应不同的内容密度，影响字号和间距的推荐值：

| 用途 | 密度 | 标题字号倾向 | 正文字号倾向 | 行距倾向 | 留白倾向 |
|------|------|------------|------------|---------|---------|
| 汇报/总结 | 紧凑 | 偏大 | 偏小 | 紧凑 | 较少 |
| 培训/课件 | 标准 | 标准 | 标准 | 标准 | 标准 |
| 宣讲/路演 | 宽松 | 偏大 | 偏大 | 宽松 | 充足 |
| 制度宣导 | 紧凑 | 标准 | 偏小 | 紧凑 | 较少 |

**自适应规则**：AI应根据每页实际内容量，在上述推荐范围内智能调节，做到层级分明、不拥挤、不空洞。

---

## 必需的Canvas CSS（所有风格共用，覆盖viewport-base.css）

16:9信箱画布。幻灯片不会自动适配浏览器——锁定16:9，确保HTML→PPTX导出不变形。

```css
/* 16:9信箱画布 */
html, body {
  height: 100%; margin: 0; overflow: hidden;
  background: #ffffff;                /* 信箱区域 — 白色 */
  font-family: var(--font-body);
  color: var(--text-primary);
}
body { display: flex; align-items: center; justify-content: center; }

/* .deck-shell: 16:9定位锚 — nav-dots和overlay必须在其中 */
.deck-shell {
  position: relative;
  width:  min(100vw, calc(100vh * 16 / 9));
  height: min(100vh, calc(100vw * 9 / 16));
  container-type: size;               /* 启用cqw/cqh */
  container-name: deck;
}

/* .deck: 可滚动的幻灯片画布 */
.deck {
  width: 100%;
  height: 100%;
  overflow-y: auto;
  overflow-x: hidden;
  scroll-snap-type: y mandatory;
  scroll-behavior: smooth;
  background: var(--bg-primary);
  box-shadow: 0 0 0 1px rgba(0,0,0,0.08);
}

/* .slide 尺寸定义见 viewport-base.css — 以下仅覆盖布局细节 */
.slide {
  overflow: hidden;
  display: grid;
  grid-template-rows: auto 1fr auto;  /* header / body / footer */
  row-gap: var(--header-body-gap);
  padding: var(--slide-padding);
  padding-bottom: var(--footer-height);    /* 与 viewport-base.css 一致，仅为 logo+页码预留空间 */
  position: relative;
  background: var(--bg-primary);
  scroll-snap-align: start;
}

/* 标题永远在顶部 — 禁止垂直居中 */
.slide-header {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: clamp(0.5rem, 1cqw, 1rem);
}
.slide-body {
  display: flex;
  flex-direction: column;
  justify-content: flex-start;        /* 自上而下，禁止居中 */
  gap: var(--content-gap);
  min-height: 0;                      /* 必须：防止grid 1fr行溢出 */
}

/* 覆盖viewport-base.css — 所有内部尺寸使用cqw/cqh */
.card, .container, .content-box {
  max-width: min(90cqw, 1000px);
  max-height: min(80cqh, 700px);
}
img, .image-container {
  max-width: 100%;
  max-height: min(50cqh, 400px);
}

/* NAV DOTS — position:absolute在.deck-shell内，绝不用position:fixed */
.nav-dots {
  position: absolute;
  right: clamp(6px, 1.2cqw, 14px);
  top: 50%; transform: translateY(-50%);
  display: flex; flex-direction: column;
  gap: clamp(5px, 0.9cqh, 9px);
  z-index: 999;
  pointer-events: auto;
}
```

**必需的HTML结构 — nav-dots和progress bar在.deck-shell内，不在`<body>`：**

```html
<body>
  <div class="deck-shell">          <!-- 16:9大小锚点 + container-type -->
    <div class="deck" id="deck">   <!-- 可滚动画布 -->
      <section class="slide">...</section>
      <!-- 更多幻灯片 -->
    </div>
    <nav class="nav-dots" id="navDots" aria-label="幻灯片导航"></nav>
  </div>
</body>
```

**幻灯片内部始终使用 `cqw`/`cqh` 代替 `vw`/`vh`。** 当浏览器宽于16:9时，`1vw > 1cqw`，任何vw尺寸的元素会溢出画布。

---

## 必需的字体加载

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700;800&family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">
```

---

## 四风格速查对比

| 元素 | 严肃风 | 商业办公风 | 温柔风 | 活泼风 |
|------|--------|-----------|--------|--------|
| 圆角 | 0px | 2px | 8px | 12px |
| accent bar | 1px绿线 | 3px纯绿单线 | 3px绿条 | 4px渐变绿条 |
| 卡片 | 浅绿底无边框 | 浅灰底+微线边框 | 浅绿底+无框 | 白底+绿色tag |
| callout | 浅绿底+绿左边框 | 浅灰底+绿左边框 | 浅绿底+绿左边框 | 绿色tag标签式 |
| 留白 | 紧凑 | 标准 | 宽松 | 弹性 |
| 动画 | 0.3s淡入 | 0.45s fade-up | 0.6s柔和fade-up | 0.5s弹入scale |
| 列表编号 | 绿色数字 | 绿色数字 | 浅绿圆角tag | 绿色圆角tag |
| 图片 | 直角无边框 | 2px圆角 | 8px圆角 | 12px圆角 |

---

## 禁用模式（DO NOT USE）

**颜色**：深色背景、紫色/红色/橙色主色、渐变背景、高饱和杂色
**字体**：Inter、Roboto、Arial、系统字体、艺术字、手写体、衬线字体
**布局**：全居中堆砌、千篇一律卡片网格、无层级平铺
**装饰**：玻璃拟态、真实插画、重度阴影、花哨渐变

---

## CSS注意事项

### 否定CSS函数

**错误 — 浏览器静默忽略：**
```css
right: -clamp(28px, 3.5cqw, 44px);   /* 浏览器忽略 */
margin-left: -min(10cqw, 100px);      /* 浏览器忽略 */
```

**正确 — 用 `calc()` 包裹：**
```css
right: calc(-1 * clamp(28px, 3.5cqw, 44px));  /* 有效 */
margin-left: calc(-1 * min(10cqw, 100px));     /* 有效 */
```
