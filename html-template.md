# HTML Presentation Template

企业级PPT生成模板架构。所有演示遵循此结构，支持四种品牌风格与智能自适应排版。

## Base HTML Structure

```html
<!DOCTYPE html>
<html lang="zh-CN">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>演示文稿标题</title>

    <!-- 字体：Noto Sans SC + Manrope — 严禁系统字体 -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700;800&family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">

    <style>
      /* ===========================================
           CSS CUSTOM PROPERTIES (THEME)
           根据选择的风格覆盖这些变量
           =========================================== */
      :root {
        /* 品牌基础色 — 所有风格共享 */
        --bg-primary: #ffffff;
        --bg-secondary: #f7faf8;
        --brand-green: #00A758;
        --brand-green-dark: #007a3e;
        --brand-green-soft: #e6f5ed;
        --brand-green-ultra: rgba(0,167,88,0.06);
        --sidebar-bg: #e6f5ed;  /* 原 #c8ebd8 偏暗，调亮后视觉更干净 */
        --accent-navy: #024097;
        --accent-navy-soft: #e8edf6;
        --accent-navy-ultra: rgba(2,64,151,0.06);
        --text-primary: #0f1a13;
        --text-secondary: #5a6b60;
        --text-tertiary: #8a9b90;
        --divider: #e5ebe7;

        /* 字体 */
        --font-display: "Noto Sans SC", "Manrope", sans-serif;
        --font-body: "Noto Sans SC", "Manrope", sans-serif;

        /* 自适应字号（页面标题冻结，非标题+2.5级） — 使用clamp() + cqw */
        --title-size: clamp(2.1rem, 2.5cqw, 4.2rem);
        --content-title-size: clamp(2.2rem, 2.6cqw, 4.5rem);  /* 内容页标题 冻结 */
        --subtitle-size: clamp(1.6rem, 2.0cqw, 3.2rem);
        --body-size: clamp(1.4rem, 1.75cqw, 2.8rem);
        --small-size: clamp(1.1rem, 1.45cqw, 2.2rem);
        --stat-size: clamp(2.5rem, 2.85cqw, 5.5rem);

        /* 自适应间距 */
        --slide-padding: clamp(1.8rem, 5cqw, 5rem);
        --content-gap: clamp(0.8rem, 2cqw, 1.75rem);

        /* 四风格变量 — 根据选择覆盖 */
        --corner-radius: 2px;
        --corner-radius-sm: 1px;
        --corner-radius-lg: 4px;
        --accent-bar-height: 3px;
        --card-border: 1px solid var(--divider);
        --card-bg: var(--bg-secondary);
        --callout-bg: var(--bg-secondary);

        /* 动画 */
        --anim-duration: 0.45s;
        --anim-easing: cubic-bezier(0.16, 1, 0.3, 1);
        --anim-translate: 14px;
      }

      /* ===========================================
           BASE STYLES
           ⚠️ 以下通用重置不可省略
           省略会导致：16:9画布溢出（缺box-sizing）、
           标题间距异常（缺margin重置）
           =========================================== */
      * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }

      /* --- PASTE viewport-base.css CONTENTS HERE --- */

      /* --- PASTE STYLE_PRESETS.md Canvas CSS CONTENTS HERE --- */

      /* ===========================================
           BRAND COMPONENTS
           品牌通用组件样式
           =========================================== */

      /* Accent Bar — 标题下装饰线 */
      .brand-rule {
        display: inline-flex;
        align-items: center;
        gap: clamp(3px, 0.4cqw, 6px);
      }
      .brand-rule::before {
        content: '';
        display: block;
        width: clamp(36px, 4cqw, 60px);
        height: var(--accent-bar-height);
        background: var(--brand-green);
        border-radius: var(--corner-radius-sm);
      }
      .brand-rule::after {
        content: '';
        display: block;
        width: clamp(14px, 1.6cqw, 24px);
        height: var(--accent-bar-height);
        background: var(--text-secondary);
        border-radius: var(--corner-radius-sm);
        opacity: 0.4;
      }

      /* brand-rule 深色背景变体：当brand-rule位于深绿/深蓝底色块上时使用 */
      .brand-rule.on-dark::after {
        background: #ffffff;
        opacity: 0.5;
      }

      /* brand-dot — 横线装饰替代品（小方块标记） */
      .brand-dot {
        display: inline-block;
        width: clamp(6px, 0.6cqw, 10px);
        height: clamp(6px, 0.6cqw, 10px);
        background: var(--brand-green);
        border-radius: 1px;
        vertical-align: middle;
        margin-right: clamp(4px, 0.4cqw, 8px);
      }

      /* 线条布局浅色填充组件 */
      .line-fill-green {
        border-left: 2px solid var(--brand-green);
        background: var(--brand-green-ultra);
        border-radius: 0 var(--corner-radius) var(--corner-radius) 0;
        padding: clamp(0.5rem, 1cqw, 1rem);
      }
      .line-fill-navy {
        border-left: 2px solid var(--accent-navy);
        background: var(--accent-navy-ultra);
        border-radius: 0 var(--corner-radius) var(--corner-radius) 0;
        padding: clamp(0.5rem, 1cqw, 1rem);
      }
      .topline-fill-green {
        border-top: 2px solid var(--brand-green);
        background: var(--brand-green-ultra);
        border-radius: var(--corner-radius);
        padding: clamp(0.5rem, 1cqw, 1rem);
      }
      .topline-fill-navy {
        border-top: 2px solid var(--accent-navy);
        background: var(--accent-navy-ultra);
        border-radius: var(--corner-radius);
        padding: clamp(0.5rem, 1cqw, 1rem);
      }

      /* KPI Card */
      .kpi-card {
        background: var(--card-bg);
        border: var(--card-border);
        border-radius: var(--corner-radius);
        padding: clamp(1rem, 2cqw, 2rem);
      }
      .kpi-number {
        font-family: "Manrope", sans-serif;
        font-weight: 800;
        font-size: clamp(2rem, 4cqw, 3.5rem);
        color: var(--brand-green);
        line-height: 1.1;
      }
      .kpi-label {
        font-size: var(--small-size);
        color: var(--text-secondary);
        margin-top: clamp(0.3rem, 0.5cqw, 0.5rem);
      }
      .kpi-note {
        font-size: var(--small-size);
        color: var(--text-tertiary);
        margin-top: clamp(0.2rem, 0.3cqw, 0.3rem);
      }

      /* Callout */
      .callout {
        border-left: 3px solid var(--brand-green);
        background: var(--callout-bg);
        border-radius: 0 var(--corner-radius) var(--corner-radius) 0;
        padding: clamp(0.8rem, 1.5cqw, 1.5rem);
      }
      .callout-text {
        font-size: var(--body-size);
        line-height: var(--line-height-body, 1.8);
        color: var(--text-primary);
      }
      .callout-src {
        font-size: var(--small-size);
        color: var(--text-tertiary);
        margin-top: clamp(0.3rem, 0.5cqw, 0.5rem);
      }

      /* Tag — 活泼风/Pipeline 步骤标签 */
      .tag {
        display: inline-block;
        padding: 0.2em 0.8em;
        background: var(--brand-green);
        color: #ffffff;
        border-radius: var(--corner-radius);
        font-size: var(--small-size);
        font-weight: 600;
        overflow: hidden; /* 防字号增大时数字溢出 */
      }

      /* Pipeline 步骤编号圆圈 — 随字号自适应缩放（em相对单位+overflow兜底） */
      .step-circle {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 2.2em;
        min-height: 2.2em;
        border-radius: 50%;
        font-size: var(--body-size);
        font-weight: 600;
        overflow: hidden;
        flex-shrink: 0;
      }

      /* Stat Grid */
      .stat-grid {
        display: grid;
        gap: clamp(0.8rem, 1.5cqw, 1.5rem);
      }
      .stat-grid-2 { grid-template-columns: repeat(2, 1fr); }
      .stat-grid-3 { grid-template-columns: repeat(3, 1fr); }
      .stat-grid-4 { grid-template-columns: repeat(4, 1fr); }
      .stat-grid-6 { grid-template-columns: repeat(3, 1fr); }

      /* Table */
      .data-table {
        width: 100%;
        border-collapse: collapse;
        font-size: var(--body-size);
      }
      .data-table th {
        background: var(--brand-green);
        color: #ffffff;
        font-weight: 600;
        text-align: left;
        padding: clamp(0.5rem, 1cqw, 0.8rem);
      }
      .data-table td {
        border-bottom: 1px solid var(--divider);
        padding: clamp(0.4rem, 0.8cqw, 0.7rem);
      }
      .data-table tr:last-child td {
        border-bottom: none;
      }
      .val-positive { color: var(--brand-green); font-weight: 600; }
      .val-negative { color: #d32f2f; font-weight: 600; }

      /* ===========================================
           ANIMATIONS
           根据风格选择动画配置
           =========================================== */
      .reveal {
        opacity: 0;
        transform: translateY(var(--anim-translate));
        transition:
          opacity var(--anim-duration) var(--anim-easing),
          transform var(--anim-duration) var(--anim-easing);
      }

      .slide.visible .reveal {
        opacity: 1;
        transform: translateY(0);
      }

      /* 严肃风：仅淡入，无位移 */
      [data-style="formal"] .reveal {
        transform: none;
      }
      [data-style="formal"] .slide.visible .reveal {
        opacity: 1;
      }

      /* 活泼风：弹入scale */
      [data-style="lively"] .reveal {
        transform: scale(0.95);
      }
      [data-style="lively"] .slide.visible .reveal {
        transform: scale(1);
      }

      /* Stagger children for sequential reveal */
      .reveal:nth-child(1) { transition-delay: 0.1s; }
      .reveal:nth-child(2) { transition-delay: 0.2s; }
      .reveal:nth-child(3) { transition-delay: 0.3s; }
      .reveal:nth-child(4) { transition-delay: 0.4s; }
      .reveal:nth-child(5) { transition-delay: 0.5s; }
      .reveal:nth-child(6) { transition-delay: 0.6s; }

      /* ... style-specific overrides from STYLE_PRESETS.md ... */
    </style>
  </head>
  <body>
    <div class="deck-shell">
      <div class="deck" id="deck">
        <!-- 封面页 -->
        <section class="slide title-slide" data-density="normal" style="overflow:hidden;">
          <div class="slide-header">
            <h1 class="reveal" style="font-size: var(--title-size); color: var(--brand-green);">演示文稿标题</h1>
            <div class="brand-rule reveal" aria-hidden="true"></div>
            <p class="reveal" style="font-size: var(--subtitle-size); color: var(--text-secondary);">副标题或作者</p>
          </div>
          <div class="slide-body"></div>
          <!-- LOGO + 页码由slide-footer自动生成 -->
        </section>

        <!-- 内容页 -->
        <section class="slide" data-density="normal">
          <div class="slide-header">
            <p class="reveal" style="font-size: var(--small-size); color: var(--brand-green); text-transform: uppercase; letter-spacing: 0.1em;">章节标签</p>
            <h2 class="reveal" style="font-size: var(--content-title-size);">页面标题</h2>
            <!-- 内容页不使用 .brand-rule 横线，改用 brand-dot 替代 -->
          </div>
          <div class="slide-body">
            <p class="reveal" style="font-size:var(--body-l1);color:var(--text-secondary);">从[痛点]到[方案]，具体内容...</p>
            <p class="reveal">正文内容...</p>
          </div>
        </section>

        <!-- 目录页（≥8页时封面后第2页必须有） -->
        <section class="slide" data-density="normal">
          <div class="slide-header">
            <p class="reveal" style="font-size: var(--small-size); color: var(--brand-green); letter-spacing: 0.15em;">目录 · TABLE OF CONTENTS</p>
            <h2 class="reveal" style="font-size: var(--content-title-size); color: var(--text-primary);">内容导航</h2>
          </div>
          <div class="slide-body" style="display: grid; grid-template-columns: repeat(2, 1fr); gap: var(--content-gap);">
            <div class="reveal" style="display:flex;gap:clamp(0.5rem,1cqw,1rem);padding:clamp(0.8rem,1.5cqw,1.5rem);background:var(--brand-green-ultra);border-radius:var(--corner-radius);">
              <div style="flex-shrink:0;width:clamp(28px,3cqw,42px);height:clamp(28px,3cqw,42px);border-radius:50%;background:var(--brand-green-soft);color:var(--brand-green-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">01</div>
              <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.3cqw,0.3rem);">
                <h3 style="font-size: var(--h3-size); color: var(--brand-green);">章节标题</h3>
                <p style="font-size: var(--body-size); color: var(--text-secondary);">章节简短描述</p>
              </div>
            </div>
            <div class="reveal" style="display:flex;gap:clamp(0.5rem,1cqw,1rem);padding:clamp(0.8rem,1.5cqw,1.5rem);background:var(--accent-navy-ultra);border-radius:var(--corner-radius);">
              <div style="flex-shrink:0;width:clamp(28px,3cqw,42px);height:clamp(28px,3cqw,42px);border-radius:50%;background:var(--accent-navy-soft);color:var(--accent-navy-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">02</div>
              <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.3cqw,0.3rem);">
                <h3 style="font-size: var(--h3-size); color: var(--accent-navy);">章节标题</h3>
                <p style="font-size: var(--body-size); color: var(--text-secondary);">章节简短描述</p>
              </div>
            </div>
          </div>
        </section>

        <!-- 更多页面... -->
      </div>
      <nav class="nav-dots" id="navDots" aria-label="幻灯片导航"></nav>
    </div>

    <script>
      /* ===========================================
           SLIDE PRESENTATION CONTROLLER
           =========================================== */
      class SlidePresentation {
        constructor() {
          this.slides = document.querySelectorAll(".slide");
          this.currentSlide = 0;
          this.totalSlides = this.slides.length;
          this.setupIntersectionObserver();   // 触发动画
          this.setupKeyboardNav();            // 键盘翻页
          this.setupTouchNav();               // 触摸翻页
          this.setupProgressBar();
          this.setupNavDots();                // 导航点
          this.addSlideFooters();             // LOGO+页码
          this.updateNavDots();               // 激活状态
          this.setupPipelineNav();            // Pipeline逐步点亮
          setTimeout(() => this.checkOverflow(), 500);  // 内容溢出自检
        }

        /* 内容溢出自检 — 生成后打开浏览器 F12 → Console 查看结果 */
        /* 对比实际渲染高度 vs 可用高度，>85%标⚠️，>100%标❌ */
        checkOverflow() {
          const deck = document.querySelector('.deck');
          const slideH = deck.getBoundingClientRect().height;
          console.log('%c═══ 内容溢出自检 ═══', 'font-weight:bold;color:#00A758;font-size:14px');
          this.slides.forEach((slide, i) => {
            const style = getComputedStyle(slide);
            const header = slide.querySelector('.slide-header');
            const headerH = header ? header.getBoundingClientRect().height : 0;
            const slideFooter = slide.querySelector('.slide-footer');
            const footerH = slideFooter ? slideFooter.getBoundingClientRect().height : 0;
            const padTop = slide.classList.contains('title-slide') ? 0 : (parseFloat(style.paddingTop) || 0);
            const padBot = slide.classList.contains('title-slide') ? 0 : (parseFloat(style.paddingBottom) || 0);
            const rowGap = slide.classList.contains('title-slide') ? 0 : (parseFloat(style.rowGap) || 0);
            const availH = slideH - headerH - footerH - padTop - padBot - rowGap;
            const body = slide.querySelector('.slide-body');
            if (!body) { console.log('Slide ' + (i+1) + ': 无 slide-body，跳过'); return; }
            let contentH = 0;
            const children = [...body.children];
            const bodyGap = parseFloat(getComputedStyle(body).gap) || parseFloat(getComputedStyle(body).rowGap) || 0;
            children.forEach((child, j) => {
              contentH += child.getBoundingClientRect().height;
              if (j < children.length - 1) contentH += bodyGap;
            });
            const ratio = contentH / availH;
            const flag = ratio > 0.85 ? (ratio > 1 ? '❌ 溢出' : '⚠️ 接近上限') : '✓ 正常';
            const bar = '█'.repeat(Math.min(Math.round(ratio * 20), 20)).padEnd(20, '·');
            console.log('Slide ' + String(i+1).padStart(2) + ' ' + flag + ' ' + Math.round(ratio*100) + '%  ' + bar + '  avail=' + Math.round(availH) + 'px  content=' + Math.round(contentH) + 'px');
          });
          console.log('%c══════════════════════', 'font-weight:bold;color:#00A758');
        }

        /* 为每张幻灯片添加LOGO水印和页码 — 每页必须有LOGO，这是品牌硬约束 */
        addSlideFooters() {
          this.slides.forEach((slide, i) => {
            // 检查是否已有footer
            if (slide.querySelector('.slide-footer')) return;

            const footer = document.createElement('div');
            footer.className = 'slide-footer';
            footer.style.cssText = `
              position: absolute;
              left: 0; right: 0; bottom: 0;
              height: var(--footer-height);
              padding: clamp(0.5rem, 1cqw, 1rem) var(--slide-padding);
              display: flex;
              justify-content: space-between;
              align-items: center;
              background: var(--bg-primary);
              pointer-events: none;
              z-index: 10;
            `;

            // LOGO水印 — 标准组合：LOGO图片 + 中宏保险 + MANULIFE-SINOCHEM + 页码
            // 如替换 assets/logo.png，需同步更新下方 base64 数据，并在浏览器中确认渲染
            footer.innerHTML = `
              <div style="display:flex;align-items:center;gap:clamp(8px,0.8cqw,14px);">
                <img src="data:image/png;base64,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" alt="中宏保险" style="height:clamp(24px,3.2cqw,38px);width:auto;display:block;" />
                <div style="display:flex;flex-direction:column;line-height:1.2;">
                  <span style="font-size:clamp(11px,1.4cqw,16px);color:var(--brand-green);font-weight:700;letter-spacing:1px;">中宏保险</span>
                  <span style="font-size:clamp(7px,0.7cqw,9px);color:var(--brand-green);font-weight:400;letter-spacing:0.5px;opacity:0.85;">MANULIFE-SINOCHEM</span>
                </div>
              </div>
              <div style="font-family:'Manrope',monospace;font-size:var(--small-size);color:var(--text-tertiary);">
                ${String(i + 1).padStart(2, '0')} / ${String(this.totalSlides).padStart(2, '0')}
              </div>
            `;

            slide.appendChild(footer);
          });
        }

        setupIntersectionObserver() {
          // Add .visible class when slides enter viewport
          // Triggers CSS animations efficiently
          const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
              if (entry.isIntersecting) {
                entry.target.classList.add('visible');
              }
            });
          }, { threshold: 0.5 });
          this.slides.forEach(slide => observer.observe(slide));
        }

        setupKeyboardNav() {
          // Arrow keys, Space, Page Up/Down, Home, End
          document.addEventListener('keydown', (e) => {
            const deck = document.getElementById('deck');
            switch(e.key) {
              case 'ArrowDown': case 'ArrowRight': case ' ': case 'PageDown':
                e.preventDefault(); this.nextSlide(); break;
              case 'ArrowUp': case 'ArrowLeft': case 'PageUp':
                e.preventDefault(); this.prevSlide(); break;
              case 'Home':
                e.preventDefault(); this.goToSlide(0); break;
              case 'End':
                e.preventDefault(); this.goToSlide(this.totalSlides - 1); break;
            }
          });
        }

        setupTouchNav() {
          // Touch/swipe support for mobile
        }

        setupProgressBar() {
          // Update progress bar on scroll
        }

        setupNavDots() {
          // IMPORTANT: Always clear before building
          const container = document.getElementById('navDots');
          if (!container) return;
          container.innerHTML = '';
          this.slides.forEach((_, i) => {
            const dot = document.createElement('button');
            dot.className = 'nav-dot';
            dot.setAttribute('aria-label', `幻灯片 ${i + 1}`);
            dot.addEventListener('click', () => this.goToSlide(i));
            container.appendChild(dot);
          });
          this.updateNavDots();
        }

        updateNavDots() {
          // Update navigation dot active state on scroll
          const dots = document.querySelectorAll('.nav-dot');
          dots.forEach((dot, i) => {
            dot.classList.toggle('active', i === this.currentSlide);
          });
        }

        // Pipeline逐步点亮：点击当前页的step逐个点亮
        setupPipelineNav() {
          const deck = document.getElementById('deck');
          deck.addEventListener('click', (e) => {
            const slides = this.slides;
            const currentSlide = this.currentSlide;
            const slide = slides[currentSlide];
            if (slide.dataset.animate === 'pipeline') {
              const steps = slide.querySelectorAll('[data-anim="step"]:not(.active)');
              if (steps.length > 0) {
                steps[0].classList.add('active');
                e.stopPropagation();
              }
            }
          });
        }

        nextSlide() {
          if (this.currentSlide < this.totalSlides - 1) {
            this.goToSlide(this.currentSlide + 1);
          }
        }

        prevSlide() {
          if (this.currentSlide > 0) {
            this.goToSlide(this.currentSlide - 1);
          }
        }

        goToSlide(index) {
          this.currentSlide = index;
          this.slides[index].scrollIntoView({ behavior: 'smooth' });
          this.updateNavDots();
        }
      }

      new SlidePresentation();
    </script>
  </body>
</html>
```

---

## 四风格HTML差异点

四种风格在HTML结构上差异极小，主要靠CSS变量控制：

### 严肃风差异
- `<html>` 或 `.deck-shell` 加 `data-style="formal"`
- 无 `brand-rule::after`（删除灰尾，仅保留1px绿线）
- 卡片不加 `kpi-card` 类，直接用裸文字
- callout仅用 `border-left`，不加背景

### 商业办公风差异（默认）
- `<html>` 或 `.deck-shell` 加 `data-style="business"`
- 完整 `brand-rule`（绿条+灰尾）
- 卡片使用 `kpi-card`（浅灰底+微线边框）
- callout使用 `.callout`（浅灰底+绿左边框）

### 温柔风差异
- `<html>` 或 `.deck-shell` 加 `data-style="gentle"`
- 卡片背景色为 `var(--brand-green-soft)`
- 步骤编号使用绿色圆角tag
- 图片带8px圆角

### 活泼风差异
- `<html>` 或 `.deck-shell` 加 `data-style="lively"`
- KPI数字旁加 `.tag` 标签
- 步骤编号使用绿色圆形/方块
- 图片带12px圆角
- accent bar可渐变绿色

---

## Required JavaScript Features

Every presentation must include:

1. **SlidePresentation Class** — Main controller with:
   - Keyboard navigation (arrows, space, page up/down)
   - Touch/swipe support
   - Mouse wheel navigation
   - Progress bar updates
   - Navigation dots
   - **Auto slide footer** (LOGO + page number)

2. **Intersection Observer** — For scroll-triggered animations:
   - Add `.visible` class when slides enter viewport
   - Trigger CSS transitions efficiently

3. **Inline Editing** (only if user opted in during Phase 1 — skip entirely if they said No):
   - Edit toggle button (hidden by default, revealed via hover hotzone or `E` key)
   - Auto-save to localStorage
   - Export/save file functionality

## Inline Editing Implementation (Opt-In Only)

**If the user chose "No" for inline editing in Phase 1, do NOT generate any edit-related HTML, CSS, or JS.**

**Required approach: JS-based hover with 400ms delay timeout.**

HTML:
```html
<div class="edit-hotzone"></div>
<button class="edit-toggle" id="editToggle" title="编辑模式 (E)">&#9998;</button>
```

CSS (visibility controlled by JS classes only):
```css
.edit-hotzone {
  position: fixed;
  top: 0; left: 0;
  width: 80px; height: 80px;
  z-index: 10000;
  cursor: pointer;
}
.edit-toggle {
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.3s ease;
  z-index: 10001;
}
.edit-toggle.show, .edit-toggle.active {
  opacity: 1;
  pointer-events: auto;
}
```

JS:
```javascript
const hotzone = document.querySelector(".edit-hotzone");
const editToggle = document.getElementById("editToggle");
let hideTimeout = null;

hotzone.addEventListener("mouseenter", () => {
  clearTimeout(hideTimeout);
  editToggle.classList.add("show");
});
hotzone.addEventListener("mouseleave", () => {
  hideTimeout = setTimeout(() => {
    if (!editor.isActive) editToggle.classList.remove("show");
  }, 400);
});
editToggle.addEventListener("mouseenter", () => clearTimeout(hideTimeout));
editToggle.addEventListener("mouseleave", () => {
  hideTimeout = setTimeout(() => {
    if (!editor.isActive) editToggle.classList.remove("show");
  }, 400);
});
```

**CRITICAL: `exportFile()` must strip edit state before capturing outerHTML.**

```javascript
exportFile() {
    const editableEls = Array.from(document.querySelectorAll('[contenteditable]'));
    editableEls.forEach(el => el.removeAttribute('contenteditable'));
    document.body.classList.remove('edit-active');

    const editToggle = document.getElementById('editToggle');
    const editBanner = document.querySelector('.edit-banner');
    editToggle?.classList.remove('active', 'show');
    editBanner?.classList.remove('active', 'show');

    const html = '<!DOCTYPE html>\n' + document.documentElement.outerHTML;

    document.body.classList.add('edit-active');
    editableEls.forEach(el => el.setAttribute('contenteditable', 'true'));
    editToggle?.classList.add('active');
    editBanner?.classList.add('active');

    const blob = new Blob([html], { type: 'text/html' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'presentation.html';
    a.click();
    URL.revokeObjectURL(a.href);
}
```

## Image Pipeline (Skip If No Images)

If user chose "No images" in Phase 1, skip entirely. If images were provided:

### Image Processing
- Circular crop for logos (Pillow)
- Resize oversized images (>1MB)
- Use direct file paths (not base64) for local viewing

### Image Placement
```css
.slide-image {
  max-width: 100%;
  max-height: min(50cqh, 400px);
  object-fit: contain;
  border-radius: var(--corner-radius);
}
.slide-image.screenshot {
  border: 1px solid var(--divider);
  border-radius: var(--corner-radius);
}
.slide-image.logo {
  max-height: min(30cqh, 200px);
}
```

**Image ratio standards:**

| Scene | Ratio | CSS class |
|-------|-------|-----------|
| Left text + right image | 16:10 or 4:3 | `.r-16x10` / `.r-4x3` |
| Image grid (multi) | Fixed height | `height: clamp(18cqh, 22cqh, 26cqh)` |
| Full-bleed hero | 16:9 | `.r-16x9` |
| Small panel | 1:1 or 3:2 | `.r-1x1` / `.r-3x2` |

**Grid images must use fixed `height` — NOT `aspect-ratio` (it breaks grids).**

**Never repeat the same image on multiple slides (except logos on title + closing).**

## Code Quality

**Comments:** Every section needs clear comments explaining what it does and how to modify it.

**Accessibility:**
- Semantic HTML (`<section>`, `<nav>`, `<main>`)
- Keyboard navigation works fully
- ARIA labels where needed
- `prefers-reduced-motion` support

**Anti-AI Visual Rules（反AI视觉条例，必须遵守）：**
- 卡片式布局页数 ≤ 总页数40%，其余60%必须是无框纯文字/绿线分割/大引用等非卡片版式
- 连续2页以上出现相同结构的圆角卡片框框=违规
- 每2-3页卡片页后，必须接1页无框纯文字/大引用/章节分隔页
- 所有卡片等高等宽等间距、像Excel表格一样排列=AI味，必须用大小对比/留白呼吸/层级差异打破均匀感
- 禁止毛玻璃效果（backdrop-filter:blur）、彩色渐变卡片背景、阴影卡片（box-shadow）
- LOGO必须在每页底部左下角存在（JS自动添加+手动确认）
- 底板必须是纯白#ffffff，主色必须是品牌绿#00A758，严禁非品牌绿色值
- 内容重叠/溢出必须拆分到新页，绝不硬塞

**Font Size Ratio Rules（字号比例规则，写死，必须遵守）：**
- 全局字号使用 clamp() + cqw 体系，以 viewport-base.css 定义的CSS变量为准
- 中文行距标准：title=1.5, body=1.9, tight=1.8。严禁使用2.5以上行距
- 相邻字号层级cqw差值不超过1.0，确保平滑过渡无断崖
- 标题/正文字号比例必须在1.5~2.5倍之间，禁止3倍以上悬殊差距
- 正文最小不得小于0.9rem（~14.4px），禁止难以阅读的细小文字
- font-weight禁止200/300（极细体），正文最低400，标题最低500
- 1280px视口下任何字号不得渲染为小于14px
- 字号必须使用预定义CSS变量，禁止直接写clamp()或固定px值
- 严禁在内容页使用.h-hero（6.4cqw≈82px），仅限封面页
- 内容页标题必须使用 --content-title-size 变量（2.6cqw），严禁使用 .h-hero 类
- 字号变量体系：--stat-size > --content-title-size(冻结) > --title-size > --h2-size > --h3-size > --subtitle-size > --body-size > --body-l1 > --body-l2 > --small-size

**Content Page Title Upgrade（内容页标题升级，NON-NEGOTIABLE）：**
- 所有非封面页标题（内容页/章节分隔页/结尾页）使用 `--content-title-size`（2.6cqw）替代 `--title-size`（2.1cqw）
- 章节分隔页标题保持 5.2cqw，结尾页标题保持 5.2cqw，封面页标题保持 6.4cqw
- h3标题升级为 `--h2-size`（2.55cqw），与原h3拉开层级

**Module Content Font Rule（模块内容字号规则，NON-NEGOTIABLE）：**
- 模块标题(h3)：`--h2-size`（2.55cqw）
- 模块描述/解释：`--body-desc`（1.65cqw），**严禁使用 `--subtitle-size` 作为描述字号**（`--subtitle-size` 仅用于模块标题/大号强调）
- 模块注释：`--body-l1`（1.40cqw），颜色不变
- 钩子句：`--body-l1`（1.40cqw）不变，标签栏：`--small-size` 不变
- 图标适量变大
- **≤3模块和4+模块统一使用上述字号**
- Pipeline步卡例外：标题 ≥ `--subtitle-size`（2.0cqw），描述 ≥ `--body-size`（1.75cqw / compact下1.25cqw），行距 ≥ 1.6
- 无左侧栏2模块页面例外（Text-Heavy、Highlight Box、Comparison Dual等）：描述/列表字号 ≥ `--body-desc`（1.65cqw），行距 ≥ 2.0
- 解释文字每行≤30字，段落不超过一行，拆分为短句
- ≤3模块解释≤5句，4+模块解释≤3句

**TOC Page Font Rule（目录页字号）：**
- 标题：`--content-title-size`（2.6cqw）
- 非标题：`--subtitle-size`（2.0cqw）

**Cover/Closing/Section Font Rule（封面/结尾/分隔页字号）：**
- 标题：6.4cqw（封面）/ 5.2cqw（章节分隔/结尾）
- 非标题：`--h2-size`（2.55cqw）
- 章节分隔页标题在左侧白板居中

**Line Fill Rule（线条布局浅色填充，P1级强制）：**
- border-left/border-top装饰的容器必须加对应颜色的浅色背景
- 绿线用 `.line-fill-green`（竖线）或 `.topline-fill-green`（顶线）
- 蓝线用 `.line-fill-navy`（竖线）或 `.topline-fill-navy`（顶线）
- Feature Grid卡片豁免（已有 `--bg-secondary`）

**Style Usage Constraint（样式使用数量约束，P0级强制）：**
- 任何单一版式/样式整份deck≤3页（图标页除外）
- 竖线样式(border-left)≤3页
- 横线装饰(accent bar/brand-rule/border-top)≤3页，允许封面+结尾+章节分隔页
- 内容页禁止使用 `.brand-rule` 横线，改用 `.brand-dot` 小方块标记替代
- Metric Row禁用 `border-top`，改用短装饰线（`<div>` 元素）替代

**Table of Contents（目录页，≥8页强制）：**
- ≥8页时封面后第2页必须为目录页
- 使用 Feature Grid 卡片式布局排布章节标题
- **禁止竖线样式**：目录页不得使用 `border-left` 竖线双栏布局
- 禁止纯文字列表目录页

**No Short-Sentence Pages（禁止小短句独占页面，NON-NEGOTIABLE）：**
- 内容页不得仅由1-2行短语组成
- 唯一允许短文字：章节分隔/大引用/结尾页
- 其他页面必须满足≥100字+模块行数要求（1模块≥8行，2模块3-5行，3模块≥5行，4+模块3-5行）

**≤3 Modules Layout Rule（≤3模块竖向排版规则，写死）：**
- 当一页只有3个及以下内容模块时，禁止grid-3或横向flex排列（例外：2模块竖向溢出时强制横向排布）
- 必须竖向排版：模块从上到下堆叠
- 必须加侧面绿色块：左右两栏（3fr 8fr），左栏 `--sidebar-bg` 侧边块（必须有文字，文字上下左右居中），右栏内容竖堆
- HTML骨架：`<div style="display:grid;grid-template-columns:3fr 8fr;gap:var(--section-gap);">` 左侧green-side + 右侧flex-column
- **2模块+左侧栏：模块1无竖线**，仅模块2起可加border-left
- **右栏模块交替背景色**：第1个透明、第2个 `background: var(--brand-green-ultra)`、第3个透明；奇数透明偶数浅绿，>3个继续交替
- **竖线右文字靠左对齐**：`text-align:left`，禁止居中
- 封面/章节分隔/结尾页豁免

**≥3 Modules Layout Rule（≥3模块禁止单行排布，写死）：**
- 内容模块≥3时禁止排为单行，必须分为≥2行排布
- 3模块：品字型（上2下1）或 3竖排+左侧栏
- 4模块：2×2 网格（禁止 `repeat(4,1fr)`）
- 5模块：Split Layout（1+4/2+3/左大右4）
- 6模块：2×3 或 3×2 网格
- 唯一例外：Feature Grid 3横排、图表页（Chart Bar/H-Bar/Donut）
- 单列内容溢出时（文字总高超过容器可用高度90%），必须切换为多列布局

**Multi-Row Topline Alignment Rule（横线布局多行对齐，P0级）：**
- 使用 `border-top` 顶线的多行布局，**禁止两行均用横线但不对齐**
- 正确做法（二选一）：上行横线+下行卡片，或上行卡片+下行横线

**No Border-Top/Left Mixing Rule（禁止横线竖线同页混用，P1级）：**
- 同一页面内**禁止**同时出现 `border-top` 顶线模块和 `border-left` 竖线模块装饰
- 将其中一种改为纯背景卡片（仅有 `background` + `border-radius`，无边框线装饰），确保全页仅使用一种线装饰
- 替代方案色值：绿色系 `background: var(--brand-green-ultra)`，蓝色系 `background: var(--accent-navy-ultra)`

**Bottom Plate Style Rule（底板样式规范，P0级强制）：**
- 封面页/结尾页：左白右绿布局 `grid-template-columns:7fr 4fr;grid-row:1/-1;height:100%`，右侧品牌绿(#00A758)色块。**封面页与结尾页的绿色色块宽度必须一致（均使用 7fr 4fr），禁止封面用 7fr 4fr 而结尾用 6fr 5fr 或其他比例**
- 章节分隔页：纯白底板，标题居中，品牌绿色标题 + brand-rule
- 内容页：纯白底板，标准 slide-body 布局
- 右侧绿色色块负边距：`margin-top:calc(-1 * var(--slide-padding));margin-right:calc(-1 * var(--slide-padding));margin-bottom:calc(-1 * var(--footer-height))`
  - **前置条件**：负边距仅当 slide 有标准 padding（`var(--slide-padding)`）时使用。若 slide 已设 `padding:0`，**不得使用负边距**，绿色块改用 `padding` 对齐右侧边缘。所有使用左右布局的 `padding:0` slide 必须加 `overflow:hidden`
- 绿色色块内文字白色(#ffffff)，行距 1.5，色块内必须包含可阅读文字

**Mixed Module Spacing Rule（上下混合模块间距规则，P1级强制）：**
- 同一页面内两种不同模块样式上下分布时，不同种类模块之间的间距必须设为 `var(--content-gap)`（≈2cqw）
- 在下方模块的容器上添加 `style="margin-top: var(--content-gap)"`
- 不同种类判断标准：一种用 border-top 另一种无边框；一种表格/图表另一种文字卡片；一种带边框另一种纯背景
- 例外：Feature Grid 卡片网格之间、同排 Metric Row 卡片之间属于同种模块

**Universal Layout Micro-Rules（通用版式微调规则，必须遵守）：**
- **绿蓝双色交替**：品牌绿(#00A758)为主色，辅助蓝(#024097)为强调色，同行统一一种色系，行间/卡片间绿蓝交替
- **严禁渐变色**：禁止 linear-gradient/radial-gradient/conic-gradient，禁止渐变字体，所有颜色均为纯色
- **严禁AI风格**：禁止均匀等距卡片网格、毛玻璃效果、阴影卡片、彩色渐变背景
- **色块对侧文字垂直居中**：页面一侧有色块时，另一侧文字 `justify-content:center` 垂直居中
- **多排模块行间距增大+末行贴近底部**：≥2排模块时 `row-gap:var(--section-gap); column-gap:var(--content-gap);`，容器用 `flex;column;justify-content:space-between` 使末行贴近底部
- **竖线对齐+等长+行间颜色交替**：同行竖线 `align-items:stretch` 等高对齐+行内统一色，行间交替奇数行 `var(--brand-green)` 偶数行 `var(--accent-navy)`
- **混合展示方式间距增大**：同一页≥2种展示方式时，不同样式区域间距用 `var(--section-gap)`
- **色块内文字行距 1.5**：深绿底色块内文字 `line-height:1.5`，非全局 --line-height-body
- **章节分隔页 grid-row:1/-1**：内部容器必须加 `grid-row:1/-1; height:100%` 跨满 slide 三行，否则色块负边距无法接底

**New Module Styles（新版式模块，完整七种定义见 [references/module-styles.md](references/module-styles.md)）：**
- **Highlight Box（高亮框）**：`border-left:3px` + 极浅底色，绿版(`--brand-green`+`--brand-green-ultra`)用于客户/产品，蓝版(`--accent-navy`+`--accent-navy-ultra`)用于数据/合规，禁止全绿
- **Metric Row（无框大数字横排）**：无卡片边框，顶部短装饰线+大数字，色线绿蓝交替(奇绿偶蓝)，数字颜色跟随色线
- **Feature Grid（图标+文字卡片）**：左图标圆+右文字，图标圆绿蓝交替(奇`--brand-green-soft`偶`--accent-navy-soft`)，禁止全绿

**Layout Diversity Rules（版式多样性约束，NON-NEGOTIABLE）：**
- **相邻版式不可重复**：相邻2页不得使用同种版式名称或同种视觉结构，间隔≥1页才能复用
- **结构去重**：同一种结构整份PPT≤3页。主体区域布局相同=同结构，不受版式名称限制
- **竖线2列模块配额**：Text-Heavy/Two Column 的 border-left 版整份PPT≤3页（最常见的AI重复模式）
- **KPI Hero配额**：整份PPT≤3页，超出用 Metric Row 替代
- **Pipeline配额**：整份PPT≤2页
- **Table/Data配额**：整份PPT≤3页
- **新3种版式强制配额**：≥8页PPT至少使用 Highlight Box/Metric Row/Feature Grid 中的2种；≥12页PPT全部3种必须使用
- **替换策略**：竖线模块→Feature Grid，竖线模块→Highlight Box，KPI Hero→Metric Row
- **版式最低多样性**：8-12页≥6种，13-20页≥8种

**Anchor Hook Sentence Rule（锚点钩子句规则，P0级强制）：**
- 每个内容页（不含封面/章节分隔/结尾页）的 `slide-body` 内第1行必须是Anchor钩子句
- 钩子句格式：`<p class="reveal" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);">从[痛点]到[解决方案]，具体内容...</p>`
- 钩子使用"从/传统/过去 [痛点] → 系统/平台/方案 [解决方案]"对比句式
- 钩子句排在最前，后续紧跟模块内容
- 每页末尾必须包含版式计数注释：`<!-- 当前版式: [版式名] / 竖线2列:N / KPI Hero:N / Pipeline:N / Table:N / 版式种类:N -->`

**Module Quality Rule（模块质量规则，P1级强制）：**
- 每个内容模块的文本信息量不得少于2行可阅读内容（≥20字描述）
- 仅标题+1行描述的卡片不合格
- Feature Grid卡片内部：`flex;flex-direction:column;gap:clamp(0.1rem,0.3cqw,0.3rem)`，标题+描述纵向排列

**Space Utilization Rules（空间利用率规则，必须遵守）：**
- 纯白页面禁止：任何内容页必须有至少1个品牌绿色元素作为视觉锚点
- 严肃风严禁大面积纯白+1px细线+小字体组合

**Per-Page Word Count Rules（每页字数规则，必须遵守）：**
- 除封面/章节分隔/结尾页外，每页正文字数100-600字（中文字符含标点）
- 字数不足100字 → 增加说明文字/补充要点/加浅绿callout/合并页
- 字数超600字 → 分栏或拆分到下一页

**Whitespace Fix Rules（空白修复规则，强制执行）：**
- 空白定义：没有文字的区域就是空白。色块无文字=空白，装饰线=空白，只有可阅读文字不算空白
- 只加色块不加文字=无效修复，空白仍然存在
- 下方空白超页面1/3 → 第1步:line-height+0.1 → 第2步:再+0.1(上限2.0) → 第3步:加**带文字的**浅绿底色块 → 第4步:合并页
- 右边空白超页面1/3 → 第1步:gap+2 → 第2步:加**带文字的**绿色填充块 → 第3步:改左文右文(两侧都有文字) → 第4步:通栏布局+带文字总结
- 任何方向空白超40% = 该页不合格，必须修复后才能继续生成

## File Structure

```
presentation.html    # Self-contained, all CSS/JS inline
assets/              # Images only, if any
```
