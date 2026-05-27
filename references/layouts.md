# 版式骨架库（Layouts）

31种白绿品牌专用版式骨架。每种都是完整可粘贴的 `<section>` 代码块，直接替换文案即可。

---

## 生成前必读（Pre-flight）

### A. 所有尺寸使用 cqw/cqh

版式中的所有字号、间距、尺寸使用 `cqw`/`cqh` + `clamp()`，**严禁** `vw`/`vh` 或固定px/rem。唯一例外是 `.deck-shell` 自身。

### B. LOGO和页码由JS自动添加

`SlidePresentation` 类会自动在每页底部添加LOGO水印+页码，无需手动写入。如果手动写入了 `.slide-footer`，JS会跳过。

### C. 图片比例规范

| 场景 | 推荐比例 | 写法 |
|------|---------|------|
| 左文右图主图 | 16:10 或 4:3 | `style="aspect-ratio:16/10"` + `max-height:min(50cqh,400px)` |
| 图片网格（多图） | 统一高度 | `style="height:clamp(18cqh,22cqh,26cqh)"` |
| 全屏主视觉 | 16:9 | `style="aspect-ratio:16/9"` + `max-height:min(60cqh,500px)` |
| 小型面板 | 1:1 或 3:2 | `style="aspect-ratio:1/1"` |

**网格图片必须用固定 `height`，不要用 `aspect-ratio`（会撑破网格）。**

图片 `object-fit:cover; object-position:top center;`，只裁底部。

### D. 内容密度属性

每页 `<section>` 需加 `data-density` 属性：
- `"compact"` — 紧凑（汇报/总结类）
- `"normal"` — 标准（默认）
- `"relaxed"` — 宽松（培训/宣讲类）
- `"flexible"` — 弹性（活泼风）

### E. 动效标记

每个需要入场动画的元素加 `class="reveal"`。在 `<section>` 上通过 `data-animate` 选择recipe。详见 [animation-patterns.md](../animation-patterns.md)。

### E2. 模块质量要求（每个模块 ≥2行信息）

每个内容模块的文本信息量必须≥2行可阅读内容：
- Feature Grid卡片：图标(奇绿偶蓝) + 标题(h3) + 描述(≥20字) — 使用 `flex;flex-direction:column;gap:clamp(0.1rem,0.3cqw,0.3rem)` 布局
- Highlight Box：左侧色线(绿蓝交替) + 标题 + 正文描述(≥30字)
- Metric Row：顶线(奇绿偶蓝) + 大数字 + 指标名称 + 副说明（3行）
- Pipeline步骤：编号 + 步骤名 + 步骤说明(≥15字)
- Comparison：方案标签 + 方案标题 + ≥3个要点
- 竖线模块：左侧竖线 + 小标题 + 正文段落(≥20字)
- 仅标题+1行描述的卡片不合格

### E3. Anchor钩子句 + 版式计数注释

每个内容页（不含封面/章节分隔/结尾页）的 `slide-body` 第1行必须是Anchor钩子句：
```html
<p class="reveal" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);">从[痛点]到[解决方案]，具体内容...</p>
```

每页末尾必须包含版式计数注释：
```html
<!-- 当前版式: [版式名] / 竖线2列:N / KPI Hero:N / Pipeline:N / Table:N / Chart:N / Node:N / Split:N / 版式种类:N -->
```

使用"从/传统/过去 [痛点] → 系统/平台/方案 [解决方案]"对比句式。

### F. 反AI框框规则（必须遵守）

使用版式骨架时必须遵守以下反AI规则：

1. **卡片页比例**：带边框/背景的卡片式版式（如KPI Hero、Comparison、Pipeline、Table/Data等）不得超过总页数的40%
2. **无框页穿插**：每2-3页卡片页后，必须选用无框版式（Hero Cover、Section Divider、Big Quote、Text-Heavy、Closing等）
3. **打破均匀感**：使用卡片版式时，卡片不应等高等宽等间距排列；应通过字号大小对比、留白不均匀、主次层级差异来打破AI模板感
4. **非卡片版式优先**：优先使用绿线分割、左文右图、纯文字编号等无框版式，卡片仅用于真正需要视觉分隔的数据展示

**无框版式列表**（应占60%+页数）：Hero Cover、Section Divider、Big Quote、Text-Heavy、Closing、Highlight Box、Metric Row、Chart Bar、Chart H-Bar、Chart Donut、Node Diagram、Comparison Dual
**卡片版式列表**（应占≤40%页数）：KPI Hero、Image Grid、Pipeline/Process、Comparison、Table/Data、Feature Grid、Split Layout

5. **结构去重配额**（硬约束，最常见的AI重复问题）：
   - 竖线2列模块结构（Text-Heavy/Two Column 的 border-left 版）整份PPT ≤ **3页**
   - 同结构检测：主体区域布局相同即计为同结构，不受版式名称限制
   - 任何一种结构在整个PPT中使用不得超过3页
6. **新版式强制配额**：
   - ≥8页PPT：Highlight Box / Metric Row / Feature Grid / Chart Bar / Chart Donut / Node Diagram / Split Layout 至少使用 **3种**
   - **新版式总页数**：≥8页PPT **≥3页**，≥12页PPT **≥5页**（新版式=Timeline/ColorBlock/IconDash/Progress/DuoStripe/TierStack/TopRibbon/BottomCallout/NestedFrame，P0级强制）
   - ≥12页PPT：新版式至少使用 **5种**，且 Highlight Box + Metric Row + Feature Grid 三种基础版式每种至少1页，Timeline/Color Block/Icon Dashboard/Progress Track 中至少使用1种
   - **新版式总页数未达标时，禁止规划表中出现连续2页旧版式**（旧版式=KPI Hero/竖线2列/Pipeline）
7. **版式替换策略**（竖线模块超额时）：
   - 竖线模块 → Feature Grid（同类内容用图标+文字卡片展示）
   - 竖线模块 → Highlight Box（要点强调用高亮框展示）
   - KPI Hero → Metric Row（数字展示改用无框色线版）
   - 文字列表数据 → Chart Bar / Chart H-Bar（数据对比改用图表）
   - 文字列表占比 → Chart Donut（占比构成改用环形图）
   - Feature Grid层级关系 → Node Diagram（层级/连接关系改用节点图）
   - 5模块强行塞入 → Split Layout（1+4/2+3/左大右4）
   - 6模块一排横排 → Feature Grid 2×3 或 3×2
   - 目录页竖线双栏 → Feature Grid 卡片式
   - 两行横线不对齐 → 上行横线+下行卡片 或 上行卡片+下行横线

### G. ≤3模块竖向排版+侧面绿色块（写死，必须遵守）

当一页只有3个及以下内容模块时：
1. **禁止横向排列**：不得使用 grid-3 或横向flex
2. **必须竖向排版**：模块从上到下堆叠
3. **必须加侧面绿色块**：左右两栏布局（grid-template-columns: 3fr 8fr），左栏浅绿底色侧边块（必须有文字），右栏内容竖堆
4. **侧边块必须有文字**：空色块=空白，必须包含可阅读文字。侧边块内必须含 h3-size 小标题 + ul>li 要点列表（≥3条），禁止纯色块或仅有单句文字。例：`<p style="font-size:var(--h3-size);...">要点标题</p><ul>...</ul>`
5. **侧边块必须加 border-radius**：`border-radius: var(--corner-radius)`，禁止直角（直角色块视觉生硬，破坏商办风柔和感）
6. **右栏模块质量要求**：每个模块必须含 h3-size 标题 + body-size 正文描述（≥30字），禁止单句短文字。格式：`<p style="font-size:var(--h3-size);...">标题</p><p style="font-size:var(--body-size);...">描述...</p>`
7. **右栏模块交替背景色+竖线色**：3个竖排模块交替——第1个透明背景+绿竖线、第2个 `background: var(--accent-navy-ultra)`（浅蓝底）+蓝竖线、第3个透明背景+绿竖线，形成"绿→蓝→绿"视觉节奏。>3个模块继续交替。禁止全绿竖线或全蓝竖线。
8. **色块对侧文字垂直居中**：左栏侧边块与右栏文字模块，两侧内容均需 `justify-content:center` 垂直居中，使文字与色块垂直中轴对齐
9. **多排模块行间距增大+末行贴近底部**【不适用于右栏竖排3框】：≥2排模块时 `row-gap:var(--section-gap); column-gap:var(--content-gap);`，容器用 `flex;column;justify-content:space-between` 使末行贴近底部。**此规则仅适用于 grid 多行（2+行）布局，不适用于右栏3框竖向堆叠的单列布局**——单列竖排必须用 `justify-content:center` 居中（见规则#8）
10. **竖线对齐+等长+行间颜色交替**：同行竖线必须 `align-items:stretch` 等高对齐，行内统一色，行间交替——奇数行 `var(--brand-green)`，偶数行 `var(--accent-navy)`（绿蓝对比更鲜明）
11. **混合展示方式间距增大**：同一页≥2种展示方式时，不同样式区域间距用 `var(--section-gap)`，同样式内间距用 `var(--content-gap)`
12. 封面/章节分隔/结尾页豁免

**G+ 3fr:8fr 参数速查（附在本节，避免跳转N.1遗漏）**：

> 以下参数覆盖G节骨架的默认值。当右栏为3个模块时，**必须**用右侧「3模块」列参数替代模板默认值。

| 参数 | 2模块（默认） | **3模块（强制降级）** |
|------|-------------|-------------------|
| grid gap（左右栏间距） | `var(--content-gap)` | `var(--content-gap)` |
| 右栏内部 gap | 0.8-1.2cqw | **0.2-0.4cqw** |
| 每模块 padding | 1.0-1.4cqw | **0.3-0.6cqw** |
| 模块标题字号 | `--h3-size` | **`--subtitle-size`** |
| 模块描述字号 | `--body-size` | **`--body-l1`** |
| 标题-描述间距 | 0.15-0.3cqw | **0.1-0.2cqw** |
| 侧边栏标题字号 | `--h3-size` | **`--body-size`** |
| 侧边栏列表字号 | `--body-l1` | **`--body-l2`** |
| 钩子句 | `--body-l1` | **`--body-l2`，≤20字** |
| 容器防溢出 | 不需要 | **必须 `min-height:0`+`flex-shrink:1`** |

**触发条件**：3fr:8fr 且右栏模块数 = 3 时，强制触发上表降级。4个模块应拆页或改用Feature Grid。

### H. 线条布局浅色填充（P1级强制规则）

使用 `border-left` 或 `border-top` 装饰的布局容器，其主容器必须添加对应颜色的浅色背景填充：

| 线条类型 | 填充方案 | CSS类 |
|---------|---------|------|
| `border-left` 绿线 | 极浅绿底 | `class="line-fill-green"` |
| `border-left` 蓝线 | 极浅蓝底 | `class="line-fill-navy"` |
| `border-top` 绿线 | 极浅绿底 | `class="topline-fill-green"` |
| `border-top` 蓝线 | 极浅蓝底 | `class="topline-fill-navy"` |

**实施范围**：Metric Row指标列、Highlight Box、Text-Heavy双栏竖线模块、Pipeline流程卡、Summary Closing总结卡、Two Column竖线文字列

**禁止实施**：Feature Grid卡片（已有 `--bg-secondary`）、`data-content-amount="dense"` 时的最小装饰、偶数位交替背景色已覆盖的模块

### I. 横线装饰使用数量硬约束（P0级强制规则）

- 整份deck中使用横线装饰的页面数 **≤3页**
- 同一页面内的横线条数 **≤1行**
- 横线只允许在**封面页**和**Summary Closing结尾总结页**出现
- **除封面+结尾外，其余页面禁止使用任何 `.brand-rule` 横线或 `border-top` 装饰线**

**横线替代方案**：

| 原样式 | 替代 | 代码 |
|-------|------|------|
| `.brand-rule` 标题横线 | 品牌绿小方块标记 | `<span class="brand-dot"></span>标题文字` |
| `.brand-rule` 标题横线 | 空分隔（删除横线，加大间距） | 删除元素 + `margin-bottom:var(--content-gap)` 补偿 |
| Metric Row 短装饰线 | 纯背景色块 | `background:var(--brand-green-ultra);border-radius:var(--corner-radius)` |
| Summary总结卡 `border-top` | 无顶线，仅浅底填充 | `background:var(--brand-green-ultra);border-radius:var(--corner-radius);padding:clamp(0.8rem,1.5cqw,1.5rem)` |

### J. 竖线装饰对齐规则（P1级强制规则）

同一行/同一列内的所有竖线装饰必须严格对齐：
- **水平对齐**：相同 `border-left-width`（统一2px或3px）+ 相同 `padding-left`
- **垂直对齐**：容器使用 `align-items:stretch`（flex）或隐式等高（grid），使模块等高
- **行间对齐**：跨行竖线容器使用 `grid` 统一列宽
- 同一页面内同类竖线容器的 `border-left-width`、`padding-left`、`border-radius` 必须统一

### K. 目录页（≥8页强制）

页数≥8页时，封面后第2页**必须**为目录页，列出全部分节标题。

目录页版式选择：
- **Feature Grid 2x2/2x3**：每个章节占一格，标题+简短描述(≤15字)
- **禁止纯文字列表**目录页（缺乏视觉结构）
- **❌ 禁止竖线样式**：目录页不得使用 `border-left` 竖线双栏布局。竖线样式与目录页的导航定位功能冲突，视觉噪音过大，降低扫读效率。统一使用 Feature Grid 卡片式布局

目录页骨架（Feature Grid版）——圆形编号图标+无竖线装饰：
```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.15em;">目录 · TABLE OF CONTENTS</p>
    <h2 class="reveal" style="font-size:var(--content-title-size);color:var(--text-primary);">内容导航</h2>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:repeat(2,1fr);gap:var(--content-gap);">
    <div class="reveal" style="display:flex;gap:clamp(0.5rem,1cqw,1rem);padding:clamp(0.8rem,1.5cqw,1.5rem);background:var(--brand-green-ultra);border-radius:var(--corner-radius);">
      <div style="flex-shrink:0;width:clamp(28px,3cqw,42px);height:clamp(28px,3cqw,42px);border-radius:50%;background:var(--brand-green-soft);color:var(--brand-green-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">01</div>
      <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.3cqw,0.3rem);">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);">章节标题</h3>
        <p style="font-size:var(--body-size);color:var(--text-secondary);">章节简短描述</p>
      </div>
    </div>
    <div class="reveal" style="display:flex;gap:clamp(0.5rem,1cqw,1rem);padding:clamp(0.8rem,1.5cqw,1.5rem);background:var(--accent-navy-ultra);border-radius:var(--corner-radius);">
      <div style="flex-shrink:0;width:clamp(28px,3cqw,42px);height:clamp(28px,3cqw,42px);border-radius:50%;background:var(--accent-navy-soft);color:var(--accent-navy-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">02</div>
      <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.3cqw,0.3rem);">
        <h3 style="font-size:var(--h3-size);color:var(--accent-navy);">章节标题</h3>
        <p style="font-size:var(--body-size);color:var(--text-secondary);">章节简短描述</p>
      </div>
    </div>
    <!-- 更多章节... -->
  </div>
  <!-- 当前版式: Table of Contents / 竖线2列:0 / 版式种类:N -->
</section>
```

目录页骨架（竖线双栏版）——**已禁止，仅供历史参考，不得使用**：
~~删除竖线双栏目录页模板，目录页统一使用 Feature Grid 卡片式布局~~

### L. 禁止小短句独占页面（NON-NEGOTIABLE）

任何内容页不得仅由1-2句短语组成。唯一允许短文字独占的页面：章节分隔页、大引用页、结尾页。其他所有页面必须满足字数门禁（≥100字）和模块行数要求（1模块≥8行，2模块3-5行，3模块≥5行，4+模块3-5行）。违规时合并到相邻页或扩展为完整内容页。

### M. 多模块页面缩减规则（P1级强制规则）

**≤3模块**：每模块行数按模块数确定（1模块≥8行，2模块3-5行，3模块≥5行），描述/注释字号统一 `--body-l1`（1.40cqw，严禁使用 `--subtitle-size` 作为描述字号）

当单个页面内独立模块数量超过4个时：
- 4-6个模块：每模块≥5行≥80字，可用 `--body-l1` 或 `--body-size`，无需升级
- 7个以上：每模块≥3行≥40字，用 `--body-l2` 或 `--body-l1`，紧凑行距
- 不计入模块：页面标题、钩子句、图例区、底部补充块
- 优先使用grid多列布局减少单列堆叠

### N. 多模块间距缩放规则（Spacing Scaling — P0级强制）

模板中的 `gap`/`padding`/字号均为**默认推荐值**。当模块行数增多时，必须按此表同步缩放，否则必然溢出。

**核心公式**：可用纵向空间 ≈ 83cqh（100cqh - header 10cqh - footer 7cqh）。模块总需求高度 = Σ(模块padding×2 + 模块内容高 + 模块间gap)。若需求 > 可用×0.85 → 触发紧凑缩放。

#### N.1 3fr:8fr 侧边块布局（Highlight Box / ≤3模块页）

| 右栏模块数 | grid gap | 右栏 gap | 每个模块 padding | 模块标题 | 模块描述 | 钩子句 |
|-----------|----------|----------|-----------------|---------|---------|--------|
| 2个 | `var(--content-gap)` | 0.8-1.2cqw | 1.0-1.4cqw | `--h3-size` | `--body-size` | `--body-l1` |
| **3个** | **`var(--content-gap)`** | **0.3-0.5cqw** | **0.4-0.7cqw** | **`--subtitle-size`** | **`--body-l1`** | **`--body-l2`** |
| 4个 | 拆页或改用 Feature Grid | — | — | — | — | — |

#### N.2 Pipeline 流程页

| 步数×阶段 | 阶段间 gap | 卡片间 gap | 每卡 padding | 步卡标题 | 步卡描述 | 阶段标签 |
|----------|-----------|-----------|-------------|---------|---------|---------|
| 4步×1阶段 | 1.5-2cqw | 1.0-1.5cqw | 0.9-1.2cqw | `--subtitle-size` | `--body-size` | `--small-size` |
| 4步×2阶段 | 0.8-1.2cqw | 0.8-1.2cqw | 0.6-0.9cqw | `--subtitle-size` | `--body-l1` | `--body-l1` |
| **6步×2阶段** | **0.4-0.8cqw** | **0.5-0.8cqw** | **0.4-0.6cqw** | **`--body-desc`** | **`--body-l1`** | **`--body-l1`** |
| 7+步 | 拆为2页 | — | — | — | — | — |

#### N.3 Duo-Stripe 分类条

| 行数 | 行间 gap | 色带宽度 | 色带 padding | 右栏 padding | 标题字号 | 描述字号 |
|------|---------|---------|-------------|-------------|---------|---------|
| 2行 | 0.8-1.2cqw | 8-10cqw | 0.6-1.0cqw | 1.0-1.4cqw | `--h3-size` | `--body-desc` |
| **3行** | **0.4-0.7cqw** | **6-8cqw** | **0.3-0.6cqw** | **0.5-0.8cqw** | **`--subtitle-size`** | **`--body-l1`** |
| 4行 | 拆为2页或改用 Feature Grid | — | — | — | — | — |

#### N.4 Feature Grid 卡片网格

| 网格 | 卡片 gap | 每卡 padding | 图标尺寸 | 标题 | 描述 |
|------|---------|-------------|---------|------|------|
| 2×2 (4卡) | 1.0-1.6cqw | 1.2-1.8cqw | 3.6cqw | `--h3-size` | `--body-desc` |
| 2×3 (6卡) | 0.8-1.2cqw | 0.8-1.2cqw | 3.2cqw | `--subtitle-size` | `--body-l1` |
| 2×4 (8卡) | 0.6-1.0cqw | 0.6-1.0cqw | 2.8cqw | `--body-desc` | `--body-l2` |

#### N.5 Tier Stack 三层递进

固定3层，不可增减。间距参考：
- 层间 gap: 0.3-0.6cqw
- 顶层全色块 padding: 0.6-1.0cqw
- 中层 padding: 0.5-0.9cqw, margin-left: 1.5-2cqw
- 底层 padding: 0.4-0.8cqw, margin-left: 3-4cqw

#### N.6 Metric Row + Bottom Callout

- 指标网格 (2×2): gap 0.5-1.0cqw，每格 padding 0.5-1.0cqw，short-line width 12-15cqw
- Bottom Callout 色条: padding 0.4-0.8cqw，gap 0.8-1.5cqw
- 指标数≥6时换 2×3 或 3×2，每格描述降为 `--body-l2`

---

## Layout 1：Hero Cover（封面页）

```html
<section class="slide title-slide" data-animate="hero" data-density="normal">
  <div class="slide-header" style="flex:1;justify-content:center;align-items:center;gap:clamp(1rem,2cqw,2rem);">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.15em;text-transform:uppercase;">标签语 · Tagline</p>
    <h1 class="reveal" style="font-size:var(--hero-size);color:var(--brand-green);line-height:1.2;font-weight:700;">演示标题</h1>
    <div class="brand-rule reveal" aria-hidden="true"></div>
    <p class="reveal" style="font-size:var(--subtitle-size);color:var(--text-secondary);max-width:70cqw;">副标题描述文字，简洁说明本次演示的核心内容</p>
    <div class="reveal" style="display:flex;gap:clamp(1rem,2cqw,2rem);margin-top:clamp(1rem,2cqw,2rem);">
      <span style="font-size:var(--small-size);color:var(--text-tertiary);">分享人：张三</span>
      <span style="font-size:var(--small-size);color:var(--text-tertiary);">2026年5月</span>
    </div>
  </div>
</section>
```

**四风格差异**：
- 严肃风：标题直角、无brand-rule、极简
- 商业办公风：完整brand-rule、标准留白
- 温柔风：标题8px圆角背景块可选、宽松留白
- 活泼风：副标题前加`.tag`标签、标题可带渐变色

---

## Layout 2：Section Divider（章节分隔页）

> **底板样式规范（P0级）**：章节分隔页使用**纯白底板**，标题居中，品牌绿色标题 + brand-rule + 副标题。以下左右布局和上下布局为旧版样式，仅在需要视觉变化时使用，但需遵守底板样式规范。

**纯白底板变体（推荐，符合P0底板规范）**：
```html
<section class="slide" data-animate="hero" data-density="relaxed">
  <div style="grid-row:1/-1;height:100%;padding:0;margin:auto;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:clamp(1rem,2cqw,2rem);text-align:center;">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.15em;">第一部分 · Part I</p>
    <h2 class="reveal" style="font-size:var(--section-title-size);color:var(--brand-green);line-height:1.2;font-weight:700;">章节标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
    <p class="reveal" style="font-size:var(--body-size);color:var(--text-secondary);">章节简短描述</p>
  </div>
</section>
```

**左右布局（旧版，左白右绿）**：
```html
<section class="slide" data-animate="hero" data-density="relaxed">
  <div style="display:grid; grid-template-columns:7fr 4fr; gap:0; grid-row:1/-1; height:100%;">
    <!-- 左栏：章节标题（垂直居中） -->
    <div class="slide-header" style="justify-content:center;align-items:center;gap:clamp(1rem,2cqw,2rem); padding:clamp(1.5rem,3cqw,3rem);">
      <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.15em;">第一部分 · Part I</p>
      <h2 class="reveal" style="font-size:var(--section-title-size);color:var(--brand-green);line-height:1.2;font-weight:700;">章节标题</h2>
      <div class="brand-rule reveal" aria-hidden="true"></div>
      <p class="reveal" style="font-size:var(--body-size);color:var(--text-secondary);">章节简短描述</p>
    </div>
    <!-- 右栏：品牌绿色块（负边距接顶接底，内部grid-row:1/-1确保跨满slide全高） -->
    <div class="green-block reveal" style="background:var(--brand-green); margin-top:calc(-1 * var(--slide-padding)); margin-right:calc(-1 * var(--slide-padding)); margin-bottom:calc(-1 * var(--footer-height)); padding:clamp(1.5rem,3cqw,3rem); display:flex; flex-direction:column; justify-content:center;">
      <p style="font-size:var(--h3-size); font-weight:600; color:#ffffff; line-height:1.5; margin-bottom:clamp(0.5rem,1cqw,1rem);">本章要点</p>
      <ul style="font-size:var(--body-l1); color:#ffffff; line-height:1.5; padding-left:1em; opacity:0.95;">
        <li>要点一：关键内容预览</li>
        <li>要点二：核心概念说明</li>
        <li>要点三：学习目标/重点</li>
      </ul>
    </div>
  </div>
</section>
```

**上下布局（旧版，左侧文字宽度<50%PPT宽度）**：
```html
<section class="slide" data-animate="hero" data-density="relaxed">
  <div style="display:flex; flex-direction:column; grid-row:1/-1; height:100%;">
    <!-- 上方：章节标题 -->
    <div class="slide-header" style="justify-content:center;align-items:center;gap:clamp(1rem,2cqw,2rem); padding:clamp(1.5rem,3cqw,3rem); flex:0 0 auto;">
      <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.15em;">第一部分 · Part I</p>
      <h2 class="reveal" style="font-size:var(--section-title-size);color:var(--brand-green);line-height:1.2;font-weight:700;">章节标题</h2>
      <div class="brand-rule reveal" aria-hidden="true"></div>
      <p class="reveal" style="font-size:var(--body-size);color:var(--text-secondary);">章节简短描述</p>
    </div>
    <!-- 下方：品牌绿色块（全宽填充） -->
    <div class="green-block reveal" style="background:var(--brand-green); padding:clamp(1.5rem,3cqw,3rem); display:flex; flex-direction:column; justify-content:center; flex:1;">
      <p style="font-size:var(--h3-size); font-weight:600; color:#ffffff; line-height:1.5; margin-bottom:clamp(0.5rem,1cqw,1rem);">本章要点</p>
      <ul style="font-size:var(--body-l1); color:#ffffff; line-height:1.5; padding-left:1em; opacity:0.95;">
        <li>要点一：关键内容预览</li>
        <li>要点二：核心概念说明</li>
        <li>要点三：学习目标/重点</li>
      </ul>
    </div>
  </div>
</section>
```

**用途**：章节间呼吸页、主题切换过渡

**字号规范**：
- 标题字号：`var(--section-title-size)` 5.2cqw — **比封面页(`var(--hero-size)` 6.4cqw)小2号**
- 严禁使用 5.8cqw 或更高级别

**空间填充规则**：
- **色块位置自适应**：左侧文字宽度<50%PPT宽度→色块放下方；≥50%→色块放右侧
- **内部容器必须跨满 slide 全高**：加 `grid-row:1/-1; height:100%`，否则色块负边距无法接底
- **右侧色块必须接顶接底**：负边距突破 slide padding，从页面顶部边缘延伸到底部边缘
- **左栏文字垂直居中**：`justify-content:center`，文字视觉重心与色块垂直中轴对齐
- **必须使用品牌绿色（#00A758）**，不得使用浅绿
- **色块内文字行距 1.5**：`line-height:1.5`（非全局 --line-height-body）
- 色块内必须有文字（白色文字），不得为空色块

---

## Layout 3：KPI Hero（数据大字报）

```html
<section class="slide" data-density="compact">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.15em;">数据概览 · Overview</p>
    <h2 class="reveal">核心数据标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body">
    <div class="stat-grid stat-grid-4 reveal" style="margin-top:clamp(1rem,2cqw,2rem);">
      <div class="kpi-card">
        <div class="kpi-label">指标名称</div>
        <div class="kpi-number">1,234</div>
        <div class="kpi-note">同比+12%</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">指标名称</div>
        <div class="kpi-number" style="color:var(--text-primary);">5,678</div>
        <div class="kpi-note">环比+8%</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">指标名称</div>
        <div class="kpi-number">90%</div>
        <div class="kpi-note">达标率</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">指标名称</div>
        <div class="kpi-number" style="color:var(--text-primary);">¥2.5M</div>
        <div class="kpi-note">年度目标</div>
      </div>
    </div>
  </div>
</section>
```

**内容少时**（≤2个KPI）：核心数字放大至80pt，放在页面右下角平衡视觉。

**四风格差异**：
- 严肃风：kpi-card无背景无边框，仅绿色左边框
- 商业办公风：浅灰底+微线边框
- 温柔风：浅绿底+无框
- 活泼风：白底+绿色`.tag`标签

---

## Layout 4：Two Column（左文右图）

```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">标签 · Label</p>
    <h2 class="reveal">页面标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:7fr 5fr;gap:clamp(1.5rem,3cqw,3rem);align-items:start;">
    <!-- 左列：文字 -->
    <div style="display:flex;flex-direction:column;gap:var(--content-gap);">
      <p class="reveal" style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">正文段落描述</p>
      <ul class="reveal" style="font-size:var(--body-size);line-height:var(--line-height-body);padding-left:1.2em;display:flex;flex-direction:column;gap:clamp(0.4rem,0.8cqw,0.8rem);">
        <li>要点一</li>
        <li>要点二</li>
        <li>要点三</li>
      </ul>
      <div class="callout reveal">
        <div class="callout-text">"引用文字或关键说明"</div>
        <div class="callout-src">— 出处</div>
      </div>
    </div>
    <!-- 右列：图片 -->
    <div class="reveal" style="display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);">
      <img src="images/example.png" alt="说明" style="width:100%;max-height:min(50cqh,400px);object-fit:cover;object-position:top center;border-radius:var(--corner-radius);">
      <p style="font-size:var(--small-size);color:var(--text-tertiary);">图片说明</p>
    </div>
  </div>
</section>
```

**左文右图**：使用 `align-items:start` 让图片自然贴顶，图片不要用 `align-self:end`（会滑到页面底部被遮挡）。

**双文字栏变体**（左右均为文字，无图片）：

```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">标签 · Label</p>
    <h2 class="reveal">页面标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:1fr 1fr;gap:clamp(1.5rem,3cqw,3rem);align-items:stretch;">
    <!-- 左列 -->
    <div style="display:flex;flex-direction:column;gap:var(--content-gap);">
      <div class="reveal" style="border-left:3px solid var(--brand-green);padding-left:clamp(0.5rem,1cqw,1rem);flex:1;">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题一</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
      <div class="reveal" style="border-left:3px solid var(--accent-navy);padding-left:clamp(0.5rem,1cqw,1rem);flex:1;">
        <h3 style="font-size:var(--h3-size);color:var(--accent-navy);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题二</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
    </div>
    <!-- 右列 -->
    <div style="display:flex;flex-direction:column;gap:var(--content-gap);">
      <div class="reveal" style="border-left:3px solid var(--brand-green);padding-left:clamp(0.5rem,1cqw,1rem);flex:1;">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题三</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
      <div class="reveal" style="border-left:3px solid var(--accent-navy);padding-left:clamp(0.5rem,1cqw,1rem);flex:1;">
        <h3 style="font-size:var(--h3-size);color:var(--accent-navy);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题四</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
    </div>
  </div>
</section>
```

**双栏对齐规则**：
1. **左文右图**：`align-items:start`，图片自然贴顶
2. **双文字栏**：`align-items:stretch`，竖线从模块顶部延伸至底部，避免一侧悬空留白
3. **内容密度均衡**：左右两栏内容量（要点数/段落数）差异不得超过20%。若一侧内容明显偏少，应补充callout、调整段落长度或改用其他版式（如Highlight Box竖向堆叠）

**竖线双栏填充规则（防底部空白）**：
- 左右各仅2个模块时，每个模块内的 `<p>` 描述段必须加 `flex:1;display:flex;align-items:center;`，让文字块纵向拉伸填充模块空间
- 具体做法：将每个竖线模块的容器从 `flex:1`（仅占可用空间）改为 `display:flex;flex-direction:column;flex:1;`，标题加 `flex-shrink:0;`，`<p>` 描述段加 `flex:1;display:flex;align-items:center;`
- 模块高度不足时，优先拉伸描述段而非加多余文字 —— 保持内容精炼同时视觉填充
- 若拉伸后底部仍有 >1/4 空白，改用3框 + 左绿侧边块布局（3fr:8fr）

---

## Layout 5：Image Grid（图片网格）

```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">实证 · Evidence</p>
    <h2 class="reveal">图片展示标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body">
    <div class="reveal" style="display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(0.5rem,1cqw,1rem);margin-top:clamp(1rem,2cqw,2rem);">
      <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
        <img src="images/img1.png" alt="图1" style="width:100%;height:clamp(18cqh,22cqh,26cqh);object-fit:cover;object-position:top center;border-radius:var(--corner-radius);">
        <p style="font-size:var(--small-size);color:var(--text-tertiary);">图片1说明</p>
      </div>
      <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
        <img src="images/img2.png" alt="图2" style="width:100%;height:clamp(18cqh,22cqh,26cqh);object-fit:cover;object-position:top center;border-radius:var(--corner-radius);">
        <p style="font-size:var(--small-size);color:var(--text-tertiary);">图片2说明</p>
      </div>
      <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
        <img src="images/img3.png" alt="图3" style="width:100%;height:clamp(18cqh,22cqh,26cqh);object-fit:cover;object-position:top center;border-radius:var(--corner-radius);">
        <p style="font-size:var(--small-size);color:var(--text-tertiary);">图片3说明</p>
      </div>
    </div>
  </div>
</section>
```

**关键**：同组图片必须使用同一个 `height` 值，不要混用不同高度。

---

## Layout 6：Pipeline/Process（流程页）

```html
<section class="slide" data-animate="pipeline" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">流程 · Process</p>
    <h2 class="reveal">流程标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;flex-direction:column;gap:clamp(1.5rem,3cqw,3rem);margin-top:clamp(1rem,2cqw,2rem);">
    <!-- 流程组1 -->
    <div class="reveal">
      <p style="font-size:var(--small-size);color:var(--brand-green);margin-bottom:clamp(0.5rem,1cqw,1rem);">阶段一 · Phase 1</p>
      <div style="display:flex;gap:clamp(0.8rem,1.5cqw,1.5rem);flex:1;">
        <div class="reveal" data-anim="step" style="flex:1;display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);padding:clamp(0.8rem,1.5cqw,1.5rem);background:var(--card-bg);border:var(--card-border);border-radius:var(--corner-radius);justify-content:center;">
          <span style="display:inline-flex;align-items:center;justify-content:center;min-width:2.2em;min-height:2.2em;border-radius:50%;background:var(--brand-green);color:#fff;font-size:var(--body-size);font-weight:600;overflow:hidden;flex-shrink:0;">01</span>
          <p style="font-size:var(--subtitle-size);font-weight:600;color:var(--text-primary);">步骤名称</p>
          <p style="font-size:var(--body-size);color:var(--text-secondary);">步骤说明</p>
        </div>
        <div class="reveal" data-anim="step" style="flex:1;display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);padding:clamp(0.8rem,1.5cqw,1.5rem);background:var(--card-bg);border:var(--card-border);border-radius:var(--corner-radius);justify-content:center;">
          <span style="display:inline-flex;align-items:center;justify-content:center;min-width:2.2em;min-height:2.2em;border-radius:50%;background:var(--accent-navy);color:#fff;font-size:var(--body-size);font-weight:600;overflow:hidden;flex-shrink:0;">02</span>
          <p style="font-size:var(--subtitle-size);font-weight:600;color:var(--text-primary);">步骤名称</p>
          <p style="font-size:var(--body-size);color:var(--text-secondary);">步骤说明</p>
        </div>
        <div class="reveal" data-anim="step" style="flex:1;display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);padding:clamp(0.8rem,1.5cqw,1.5rem);background:var(--card-bg);border:var(--card-border);border-radius:var(--corner-radius);justify-content:center;">
          <span style="display:inline-flex;align-items:center;justify-content:center;min-width:2.2em;min-height:2.2em;border-radius:50%;background:var(--brand-green);color:#fff;font-size:var(--body-size);font-weight:600;overflow:hidden;flex-shrink:0;">03</span>
          <p style="font-size:var(--subtitle-size);font-weight:600;color:var(--text-primary);">步骤名称</p>
          <p style="font-size:var(--body-size);color:var(--text-secondary);">步骤说明</p>
        </div>
      </div>
    </div>
  </div>
</section>
```

---

## Layout 7：Comparison（对比页）

```html
<section class="slide" data-animate="directional" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">对比 · Comparison</p>
    <h2 class="reveal">对比标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:1fr 1fr;gap:clamp(1.5rem,3cqw,3rem);margin-top:clamp(1rem,2cqw,2rem);">
    <!-- 左列 -->
    <div class="reveal" data-anim="left" style="padding:clamp(1rem,2cqw,2rem);border-left:3px solid var(--brand-green);opacity:0.6;">
      <p style="font-size:var(--small-size);color:var(--brand-green);margin-bottom:clamp(0.5rem,1cqw,1rem);">方案A</p>
      <h3 style="font-size:var(--h3-size);margin-bottom:clamp(0.5rem,1cqw,1rem);">方案A标题</h3>
      <ul style="font-size:var(--body-size);line-height:var(--line-height-body);padding-left:1.2em;display:flex;flex-direction:column;gap:clamp(0.3rem,0.6cqw,0.6rem);">
        <li>要点一</li>
        <li>要点二</li>
        <li>要点三</li>
      </ul>
    </div>
    <!-- 右列 -->
    <div class="reveal" data-anim="right" style="padding:clamp(1rem,2cqw,2rem);border-left:3px solid var(--brand-green);">
      <p style="font-size:var(--small-size);color:var(--brand-green);margin-bottom:clamp(0.5rem,1cqw,1rem);">方案B（推荐）</p>
      <h3 style="font-size:var(--h3-size);margin-bottom:clamp(0.5rem,1cqw,1rem);">方案B标题</h3>
      <ul style="font-size:var(--body-size);line-height:var(--line-height-body);padding-left:1.2em;display:flex;flex-direction:column;gap:clamp(0.3rem,0.6cqw,0.6rem);">
        <li>要点一</li>
        <li>要点二</li>
        <li>要点三</li>
      </ul>
    </div>
  </div>
</section>
```

---

## Layout 8：Big Quote（大引用页）

```html
<section class="slide" data-animate="quote" data-density="relaxed">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">核心观点 · Quote</p>
  </div>
  <div class="slide-body" style="flex:1;justify-content:center;align-items:flex-start;gap:clamp(1.5rem,3cqw,3rem);">
    <blockquote class="reveal" style="font-size:var(--section-title-size);font-weight:700;line-height:1.2;color:var(--brand-green);max-width:75cqw;">
      <span data-anim="line" style="display:block;">"引用文字第一行，</span>
      <span data-anim="line" style="display:block;">引用文字第二行。"</span>
    </blockquote>
    <p class="reveal" style="font-size:var(--body-size);color:var(--text-secondary);max-width:60cqw;">引用的补充说明或英文原文</p>
    <div class="reveal" style="font-size:var(--small-size);color:var(--text-tertiary);">
      <span>— 出处</span><span style="margin:0 0.5em;">·</span><span>日期</span>
    </div>
  </div>
</section>
```

---

## Layout 9：Timeline（时间线）

```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">发展历程 · Timeline</p>
    <h2 class="reveal">时间线标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;flex-direction:column;justify-content:center;">
    <div class="reveal" style="display:flex;gap:0;position:relative;padding:clamp(1rem,2cqw,2rem) 0;align-items:center;">
      <!-- 全局横线：定位在节点圆点行的垂直中心，动态穿过所有圆点 -->
      <div style="position:absolute;top:50%;left:0;right:0;height:clamp(1px,0.25cqw,3px);background:var(--divider);transform:translateY(-50%);"></div>
      <!-- 时间节点 -->
      <div style="flex:1;display:grid;grid-template-rows:auto 1fr auto;align-items:center;text-align:center;gap:clamp(0.3rem,0.5cqw,0.5rem);position:relative;z-index:1;">
        <p style="font-size:var(--small-size);color:var(--brand-green);font-weight:600;">2023</p>
        <div style="display:flex;align-items:center;justify-content:center;">
          <div style="width:clamp(8px,1cqw,14px);height:clamp(8px,1cqw,14px);border-radius:50%;background:var(--brand-green);border:clamp(1px,0.25cqw,3px) solid #fff;box-shadow:0 0 0 clamp(1px,0.25cqw,3px) var(--brand-green);"></div>
        </div>
        <p style="font-size:var(--small-size);color:var(--text-secondary);text-align:center;">里程碑一</p>
      </div>
      <div style="flex:1;display:grid;grid-template-rows:auto 1fr auto;align-items:center;text-align:center;gap:clamp(0.3rem,0.5cqw,0.5rem);position:relative;z-index:1;">
        <p style="font-size:var(--small-size);color:var(--brand-green);font-weight:600;">2024</p>
        <div style="display:flex;align-items:center;justify-content:center;">
          <div style="width:clamp(8px,1cqw,14px);height:clamp(8px,1cqw,14px);border-radius:50%;background:var(--brand-green);border:clamp(1px,0.25cqw,3px) solid #fff;box-shadow:0 0 0 clamp(1px,0.25cqw,3px) var(--brand-green);"></div>
        </div>
        <p style="font-size:var(--small-size);color:var(--text-secondary);text-align:center;">里程碑二</p>
      </div>
      <div style="flex:1;display:grid;grid-template-rows:auto 1fr auto;align-items:center;text-align:center;gap:clamp(0.3rem,0.5cqw,0.5rem);position:relative;z-index:1;">
        <p style="font-size:var(--small-size);color:var(--brand-green);font-weight:600;">2025</p>
        <div style="display:flex;align-items:center;justify-content:center;">
          <div style="width:clamp(8px,1cqw,14px);height:clamp(8px,1cqw,14px);border-radius:50%;background:var(--brand-green);border:clamp(1px,0.25cqw,3px) solid #fff;box-shadow:0 0 0 clamp(1px,0.25cqw,3px) var(--brand-green);"></div>
        </div>
        <p style="font-size:var(--small-size);color:var(--text-secondary);text-align:center;">里程碑三</p>
      </div>
      <div style="flex:1;display:grid;grid-template-rows:auto 1fr auto;align-items:center;text-align:center;gap:clamp(0.3rem,0.5cqw,0.5rem);position:relative;z-index:1;">
        <p style="font-size:var(--small-size);color:var(--brand-green);font-weight:600;">2026</p>
        <div style="display:flex;align-items:center;justify-content:center;">
          <div style="width:clamp(8px,1cqw,14px);height:clamp(8px,1cqw,14px);border-radius:50%;background:var(--brand-green);border:clamp(1px,0.25cqw,3px) solid #fff;box-shadow:0 0 0 clamp(1px,0.25cqw,3px) var(--brand-green);"></div>
        </div>
        <p style="font-size:var(--small-size);color:var(--text-secondary);text-align:center;">里程碑四</p>
      </div>
    </div>
  </div>
</section>
```

**关键修复**：
1. **横线动态定位**：`top:50% + transform:translateY(-50%)` 精确穿过节点圆点的垂直中心，不再使用固定top偏移
2. **slide-body垂直居中**：`display:flex;flex-direction:column;justify-content:center` 确保时间线整体在页面垂直居中，避免顶部堆积
3. **节点圆点clamp化**：`width/height: clamp(8px,1cqw,14px)`，边框和阴影同步clamp，严禁固定px
4. **节点内部grid三行布局**：`grid-template-rows:auto 1fr auto` 确保年份、圆点、里程碑三层结构稳定，圆点行垂直居中

**严肃风**：时间点用直角方块代替圆点（`border-radius:0` 或改为 `clamp(0px,0cqw,2px)`）。

---

## Layout 10：Table/Data（表格数据页）

```html
<section class="slide" data-density="compact">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">数据 · Data</p>
    <h2 class="reveal">数据表格标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="margin-top:clamp(1rem,2cqw,2rem);">
    <table class="data-table reveal">
      <thead>
        <tr>
          <th>指标</th>
          <th>2024年</th>
          <th>2025年</th>
          <th>同比变化</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>营收（亿元）</td>
          <td>120.5</td>
          <td>135.8</td>
          <td class="val-positive">+12.7%</td>
        </tr>
        <tr>
          <td>净利润（亿元）</td>
          <td>18.3</td>
          <td>22.1</td>
          <td class="val-positive">+20.8%</td>
        </tr>
        <tr>
          <td>客户数（万）</td>
          <td>850</td>
          <td>920</td>
          <td class="val-positive">+8.2%</td>
        </tr>
        <tr>
          <td>投诉率</td>
          <td>0.32%</td>
          <td>0.28%</td>
          <td class="val-positive">-12.5%</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>
```

**规则**：仅保留水平线，取消垂直边框。表头品牌绿底白字，正值绿色，负值红色。

---

## Layout 11：Closing（结尾页）

```html
<section class="slide" data-animate="hero" data-density="relaxed">
  <div class="slide-header" style="flex:1;justify-content:center;align-items:center;text-align:center;gap:clamp(1rem,2cqw,2rem);">
    <h2 class="reveal" style="font-size:var(--section-title-size);color:var(--brand-green);font-weight:700;">感谢观看</h2>
    <div class="brand-rule reveal" aria-hidden="true" style="justify-content:center;"></div>
    <p class="reveal" style="font-size:var(--subtitle-size);color:var(--text-secondary);">副标题/联系信息</p>
    <div class="reveal" style="display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);margin-top:clamp(1rem,2cqw,2rem);">
      <span style="font-size:var(--body-size);color:var(--text-secondary);">邮箱：contact@company.com</span>
      <span style="font-size:var(--body-size);color:var(--text-secondary);">官网：www.company.com</span>
    </div>
  </div>
</section>
```

---

## Layout 12：Text-Heavy（文字密集型）

```html
<section class="slide" data-density="compact" data-content-amount="dense">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">详细说明 · Details</p>
    <h2 class="reveal">文字密集页标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:1fr 1fr;gap:clamp(1.5rem,3cqw,3rem);margin-top:clamp(0.5rem,1cqw,1rem);">
    <!-- 左列 -->
    <div style="display:flex;flex-direction:column;gap:var(--content-gap);">
      <div class="reveal" style="border-left:3px solid var(--brand-green);padding-left:clamp(0.5rem,1cqw,1rem);">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题一</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
      <div class="reveal" style="border-left:3px solid var(--brand-green);padding-left:clamp(0.5rem,1cqw,1rem);">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题二</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
    </div>
    <!-- 右列 -->
    <div style="display:flex;flex-direction:column;gap:var(--content-gap);">
      <div class="reveal" style="border-left:3px solid var(--brand-green);padding-left:clamp(0.5rem,1cqw,1rem);">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题三</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
      <div class="reveal" style="border-left:3px solid var(--brand-green);padding-left:clamp(0.5rem,1cqw,1rem);">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.3rem,0.5cqw,0.5rem);">小标题四</h3>
        <p style="font-size:var(--body-size);line-height:var(--line-height-body);color:var(--text-primary);">详细说明文字</p>
      </div>
    </div>
  </div>
</section>
```

**关键**：文字密集页必须分栏排列，避免单栏过长。使用 `data-content-amount="dense"` 触发极简模式（删除装饰背景）。

---

## Layout 13：Highlight Box（高亮框页）

绿蓝双色高亮框，用于信息强调。绿色版适合客户/产品类，蓝色版适合数据/合规/监管类。

```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">要点 · Highlights</p>
    <h2 class="reveal">关键要点标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;flex-direction:column;gap:var(--content-gap);margin-top:clamp(1rem,2cqw,2rem);">
    <!-- 绿色高亮框（客户/产品类信息） -->
    <div class="reveal" style="border-left:3px solid var(--brand-green);background:var(--brand-green-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.7rem,1.2cqw,1.4rem) clamp(0.9rem,1.4cqw,1.6rem);">
      <p style="font-size:var(--body-size);color:var(--brand-green-dark);font-weight:500;line-height:1.8;">客户/产品类关键信息</p>
    </div>
    <!-- 蓝色高亮框（数据/合规/监管类信息） -->
    <div class="reveal" style="border-left:3px solid var(--accent-navy);background:var(--accent-navy-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.7rem,1.2cqw,1.4rem) clamp(0.9rem,1.4cqw,1.6rem);">
      <p style="font-size:var(--body-size);color:var(--accent-navy-dark);font-weight:500;line-height:1.8;">数据/合规/监管类关键信息</p>
    </div>
    <!-- 绿色高亮框 -->
    <div class="reveal" style="border-left:3px solid var(--brand-green);background:var(--brand-green-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.7rem,1.2cqw,1.4rem) clamp(0.9rem,1.4cqw,1.6rem);">
      <p style="font-size:var(--body-size);color:var(--brand-green-dark);font-weight:500;line-height:1.8;">另一条客户/产品类关键信息</p>
    </div>
  </div>
</section>
```

**规则**：绿蓝交替使用，禁止全绿或全蓝。绿色=客户/产品，蓝色=数据/合规。

**左绿侧边块变体（≤3模块时推荐）**：当只有3个及以下要点且各部分有完整标题+描述时，使用 `grid-template-columns:3fr 8fr` 左右分栏布局——左侧浅绿侧边块放要点列表/数据总结，右侧竖线高亮框竖向堆叠。此变体视觉层次更丰富，适合审批链、流程步骤等有编号/有顺序的场景。
```html
<!-- Highlight Box 左绿侧边块变体（3fr:8fr） -->
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">标签 · Label</p>
    <h2 class="reveal">页面标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:3fr 8fr;gap:var(--section-gap);">
    <!-- 左栏：绿色侧边块（小标题+要点列表，必须有文字） -->
    <div class="reveal" style="background:var(--sidebar-bg);padding:clamp(1rem,2cqw,2rem);display:flex;flex-direction:column;justify-content:center;border-radius:var(--corner-radius);">
      <p style="font-size:var(--h3-size);font-weight:600;color:var(--brand-green-dark);line-height:1.5;margin-bottom:clamp(0.5rem,1cqw,1rem);">侧边标题</p>
      <ul style="font-size:var(--body-l1);color:var(--text-secondary);line-height:1.8;padding-left:1em;display:flex;flex-direction:column;gap:clamp(0.4rem,0.6cqw,0.8rem);">
        <li>要点一（含数据更佳）</li>
        <li>要点二</li>
        <li>要点三</li>
        <li>要点四</li>
      </ul>
    </div>
    <!-- 右栏：3个竖线高亮框竖向堆叠（交替背景色+竖线色） -->
    <div style="display:flex;flex-direction:column;gap:clamp(0.3rem,0.6cqw,0.8rem);justify-content:center;">
      <p class="reveal" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:1.5;margin-bottom:0;">Anchor钩子句：从[痛点]到[解决方案]，具体内容...</p>
      <!-- 模块1：透明背景+绿竖线 -->
      <div class="reveal" style="border-left:3px solid var(--brand-green);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.7rem,1.2cqw,1.4rem) clamp(0.9rem,1.4cqw,1.6rem);">
        <p style="font-size:var(--h3-size);color:var(--brand-green-dark);font-weight:600;line-height:1.8;margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">模块标题一</p>
        <p style="font-size:var(--body-size);color:var(--text-primary);line-height:1.8;">模块详细描述文字，至少2行≥30字。</p>
      </div>
      <!-- 模块2：浅蓝底+蓝竖线（偶数位） -->
      <div class="reveal" style="border-left:3px solid var(--accent-navy);background:var(--accent-navy-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.7rem,1.2cqw,1.4rem) clamp(0.9rem,1.4cqw,1.6rem);">
        <p style="font-size:var(--h3-size);color:var(--accent-navy-dark);font-weight:600;line-height:1.8;margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">模块标题二</p>
        <p style="font-size:var(--body-size);color:var(--text-primary);line-height:1.8;">模块详细描述文字，至少2行≥30字。</p>
      </div>
      <!-- 模块3：透明背景+绿竖线（奇数位） -->
      <div class="reveal" style="border-left:3px solid var(--brand-green);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.7rem,1.2cqw,1.4rem) clamp(0.9rem,1.4cqw,1.6rem);">
        <p style="font-size:var(--h3-size);color:var(--brand-green-dark);font-weight:600;line-height:1.8;margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">模块标题三</p>
        <p style="font-size:var(--body-size);color:var(--text-primary);line-height:1.8;">模块详细描述文字，至少2行≥30字。</p>
      </div>
    </div>
  </div>
</section>
```
**侧边块变体规则**：
- 左侧边块必须有 `border-radius: var(--corner-radius)`，禁止直角（避免生硬）
- 左侧边块内必须有 h3-size 小标题 + ul>li 列表（≥3条），禁止纯色块
- 右侧每个模块必须含 h3-size 标题 + body-size 正文描述段（≥30字），禁止单句短文字
- 右侧模块竖线颜色和背景色交替：奇数位透明+绿竖线，偶数位浅蓝底(`accent-navy-ultra`)+蓝竖线
- 右栏容器使用 `justify-content:center` 使内容垂直居中（与左侧色块中轴对齐），禁止 `space-between`（会导致钩子句与模块拉开、整体无法居中）
- 左右两侧内容均需 `justify-content:center` 垂直居中，使文字与色块垂直中轴对齐

**侧边块溢出优化规则**（P0级强制，内容溢出时启用）：

当右栏模块标题/描述超出容器高度导致溢出时，按以下顺序降级字号与间距：

1. **模块标题降级**：`font-size:var(--body-size)`（从原 h3-size 降1.5级），`line-height:1.5`
2. **模块描述降级**：`font-size:var(--body-l1)`（从原 body-size 降1级），`line-height:1.5`
3. **侧边栏列表降级**：`font-size:var(--body-l2)`（从原 body-l1 降1级）
4. **侧边栏标题降级**：`font-size:var(--body-size)`（从原 h3-size 降1.5级）
5. **模块内距收窄**：padding 改用 `clamp(0.5rem,0.8cqw,1rem) clamp(0.7rem,1.2cqw,1.4rem)`（原值收窄约28%）
6. **模块内 gap 收窄**：标题与描述间距 `clamp(0.1rem,0.2cqw,0.3rem)`

注意：此6条规则仅在内容溢出判定成立时启用（文字总高超过容器可用高度90%），正常内容使用标准字号。钩子句字号固定为 `var(--body-l1)` 不参与降级。

**2模块变体**：仅2个要点时，禁止并排放置（必导致底部大面积空白）。应选用以下方案之一：
- **凑3框（推荐）**：补第3个完整模块（h3标题 + p描述段）凑成3框，使用标准纵向3框模板。补的内容必须与主题相关，可选择：①数据型callout（含关键数字/指标）②引用型总结（共性提炼）③增值说明（主题下第三维信息）。禁止纯色块或单句短文字
- **纵向2框拉伸（仅当总字数≥200字时可用）**：容器改 `display:flex;flex-direction:column;flex:1;`，每框加 `flex:1;display:flex;flex-direction:column;justify-content:center;` 平分垂直空间，文字块自然居中。字数不足时纵向拉伸无效（只是居中，不增加视觉填充量），必须改用上一种方案
- **切换版式**：改用 Two Column 竖线双栏 + 左绿侧边块（3fr:8fr）布局

**卡片式变体（2x2）**：当要点有标题+描述且仅2个时，可改用无框底样式——
```html
<!-- Highlight Box 2x2 无框变体：2模块用flex:1纵向撑满 -->
<section class="slide" data-density="compact">
  <div class="slide-header">...</div>
  <div class="slide-body" style="display:flex;flex-direction:column;flex:1;gap:var(--content-gap);">
    <div style="display:flex;flex:1;gap:var(--content-gap);">
      <div style="flex:1;display:flex;flex-direction:column;justify-content:center;border-left:3px solid var(--brand-green);background:var(--brand-green-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.8rem,1.4cqw,1.6rem);">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">标题</h3>
        <p style="font-size:var(--body-l1);line-height:var(--line-height-body);color:var(--text-primary);">详细描述文字，至少2行内容</p>
      </div>
      <div style="flex:1;display:flex;flex-direction:column;justify-content:center;border-left:3px solid var(--accent-navy);background:var(--accent-navy-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.8rem,1.4cqw,1.6rem);">
        <h3 style="font-size:var(--h3-size);color:var(--accent-navy);margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">标题</h3>
        <p style="font-size:var(--body-l1);line-height:var(--line-height-body);color:var(--text-primary);">详细描述文字，至少2行内容</p>
      </div>
    </div>
  </div>
</section>
```
**要点**：外层 `.slide-body` 用 `flex:1` 占满垂直空间，2个框的外层容器用 `display:flex;flex:1;`，每个框用 `flex:1;justify-content:center;` 平分空间且内容垂直居中，杜绝底部空白。

---

## Layout 14：Metric Row（无框大数字横排）

比 KPI Hero 更轻量的数字展示，无卡片边框，顶部短装饰线+大数字。

```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">数据 · Metrics</p>
    <h2 class="reveal">核心数据标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="margin-top:clamp(1rem,2cqw,2rem);">
    <div class="reveal" style="display:grid;grid-template-columns:repeat(2,1fr);gap:clamp(0.5rem,1cqw,1.5rem);padding:clamp(0.75rem,1.5cqw,1.5rem) 0;">
      <!-- 奇数位：绿色 -->
      <div style="display:flex;flex-direction:column;gap:0.2em;padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,240px);height:2px;background:var(--brand-green);"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--brand-green);line-height:1;font-family:var(--font-num,Manrope,sans-serif);">1,234</span>
        <span style="font-size:var(--small-size);color:var(--text-secondary);">指标名称</span>
        <span style="font-size:var(--small-size);color:var(--text-tertiary);">同比+12%</span>
      </div>
      <!-- 偶数位：蓝色 -->
      <div style="display:flex;flex-direction:column;gap:0.2em;padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,240px);height:2px;background:var(--accent-navy);"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--accent-navy);line-height:1;font-family:var(--font-num,Manrope,sans-serif);">5,678</span>
        <span style="font-size:var(--small-size);color:var(--text-secondary);">指标名称</span>
        <span style="font-size:var(--small-size);color:var(--text-tertiary);">环比+8%</span>
      </div>
      <!-- 奇数位：绿色 -->
      <div style="display:flex;flex-direction:column;gap:0.2em;padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,240px);height:2px;background:var(--brand-green);"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--brand-green);line-height:1;font-family:var(--font-num,Manrope,sans-serif);">90%</span>
        <span style="font-size:var(--small-size);color:var(--text-secondary);">达标率</span>
        <span style="font-size:var(--small-size);color:var(--text-tertiary);">年度目标</span>
      </div>
      <!-- 偶数位：蓝色 -->
      <div style="display:flex;flex-direction:column;gap:0.2em;padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,240px);height:2px;background:var(--accent-navy);"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--accent-navy);line-height:1;font-family:var(--font-num,Manrope,sans-serif);">¥2.5M</span>
        <span style="font-size:var(--small-size);color:var(--text-secondary);">营收</span>
        <span style="font-size:var(--small-size);color:var(--text-tertiary);">季度累计</span>
      </div>
    </div>
  </div>
</section>
```

**规则**：色线绿蓝交替（奇绿偶蓝），数字颜色跟随色线。禁止全绿。

**Metric Row 视觉填充规则**：
- 仅4个单行指标时，内容量约80-100字，页面高度填充率不足50%，禁止仅放4列数字
- **装饰方向一致性规则（P1级）**：Metric Row 使用短装饰线（`<div>` 元素），底部填充物**必须使用横线装饰，禁止使用 `border-left` 竖线**。禁止同一页横竖线混用
- 必须选以下填充方案之一（三选一）：
  **① 加底部背景色块**：在指标行下方增加2个浅底色趋势块（无 border-top），如——
  ```html
  <div style="display:flex;gap:var(--section-gap);flex:1;">
    <div style="flex:1;background:var(--brand-green-ultra);border-radius:var(--corner-radius);padding:clamp(0.6rem,1.2cqw,1.2rem);display:flex;flex-direction:column;justify-content:center;">
      <p style="font-size:var(--body-l1);font-weight:600;color:var(--brand-green-dark);margin-bottom:clamp(0.1rem,0.2cqw,0.2rem);">趋势标题</p>
      <p style="font-size:var(--small-size);color:var(--text-secondary);line-height:1.5;">趋势说明文字≥20字</p>
    </div>
    <div style="flex:1;background:var(--accent-navy-ultra);border-radius:var(--corner-radius);padding:clamp(0.6rem,1.2cqw,1.2rem);display:flex;flex-direction:column;justify-content:center;">
      <p style="font-size:var(--body-l1);font-weight:600;color:var(--accent-navy-dark);margin-bottom:clamp(0.1rem,0.2cqw,0.2rem);">趋势标题</p>
      <p style="font-size:var(--small-size);color:var(--text-secondary);line-height:1.5;">趋势说明文字≥20字</p>
    </div>
  </div>
  ```
  **② 加2行数据表**：在指标行下方增加一个 3×6 的简要数据表（如各业务系统接入情况），表头使用品牌绿色 `background:var(--brand-green)`，数据行交替使用 `var(--brand-green-ultra)` 和 `var(--accent-navy-ultra)`
  **③ 加纯背景趋势块**：不使用任何 `border` 装饰，仅用绿蓝交替的 `background` 色块区分
- 填充物禁止纯色块或装饰线，必须有可阅读文字。填充物容器使用 `display:flex;flex-direction:column;gap:var(--content-gap);flex:1;` 布局，使其自然贴底

---

## Layout 15：Feature Grid（图标+文字卡片）

左图标+右文字的功能展示卡片，图标圆绿蓝交替。

```html
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">功能 · Features</p>
    <h2 class="reveal">功能特性标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="margin-top:clamp(1rem,2cqw,2rem);">
    <div class="reveal" style="display:grid;grid-template-columns:1fr 1fr;gap:clamp(0.75rem,1.4cqw,1.8rem);">
      <!-- 卡片1：绿色图标 -->
      <div style="background:var(--bg-secondary);border:1px solid var(--divider);border-radius:var(--corner-radius);padding:clamp(0.9rem,1.6cqw,1.8rem);display:flex;gap:clamp(0.6rem,1cqw,1.2rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(36px,3.6cqw,52px);height:clamp(36px,3.6cqw,52px);border-radius:10px;background:var(--brand-green-soft);color:var(--brand-green-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">01</div>
        <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
          <h3 style="font-size:var(--h3-size);margin-bottom:0.2em;">功能名称</h3>
          <p style="font-size:var(--body-l1);line-height:1.75;color:var(--text-secondary);">功能说明文字</p>
        </div>
      </div>
      <!-- 卡片2：蓝色图标 -->
      <div style="background:var(--bg-secondary);border:1px solid var(--divider);border-radius:var(--corner-radius);padding:clamp(0.9rem,1.6cqw,1.8rem);display:flex;gap:clamp(0.6rem,1cqw,1.2rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(36px,3.6cqw,52px);height:clamp(36px,3.6cqw,52px);border-radius:10px;background:var(--accent-navy-soft);color:var(--accent-navy-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">02</div>
        <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
          <h3 style="font-size:var(--h3-size);margin-bottom:0.2em;">功能名称</h3>
          <p style="font-size:var(--body-l1);line-height:1.75;color:var(--text-secondary);">功能说明文字</p>
        </div>
      </div>
      <!-- 卡片3：绿色图标 -->
      <div style="background:var(--bg-secondary);border:1px solid var(--divider);border-radius:var(--corner-radius);padding:clamp(0.9rem,1.6cqw,1.8rem);display:flex;gap:clamp(0.6rem,1cqw,1.2rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(36px,3.6cqw,52px);height:clamp(36px,3.6cqw,52px);border-radius:10px;background:var(--brand-green-soft);color:var(--brand-green-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">03</div>
        <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
          <h3 style="font-size:var(--h3-size);margin-bottom:0.2em;">功能名称</h3>
          <p style="font-size:var(--body-l1);line-height:1.75;color:var(--text-secondary);">功能说明文字</p>
        </div>
      </div>
      <!-- 卡片4：蓝色图标 -->
      <div style="background:var(--bg-secondary);border:1px solid var(--divider);border-radius:var(--corner-radius);padding:clamp(0.9rem,1.6cqw,1.8rem);display:flex;gap:clamp(0.6rem,1cqw,1.2rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(36px,3.6cqw,52px);height:clamp(36px,3.6cqw,52px);border-radius:10px;background:var(--accent-navy-soft);color:var(--accent-navy-dark);display:flex;align-items:center;justify-content:center;font-size:var(--h3-size);font-weight:700;">04</div>
        <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
          <h3 style="font-size:var(--h3-size);margin-bottom:0.2em;">功能名称</h3>
          <p style="font-size:var(--body-l1);line-height:1.75;color:var(--text-secondary);">功能说明文字</p>
        </div>
      </div>
    </div>
  </div>
</section>
```

**规则**：图标圆绿蓝交替（奇绿偶蓝），禁止全绿。3x1 布局时将 `grid-template-columns:1fr 1fr` 改为 `repeat(3,1fr)`。

**Feature Grid 多卡片变体**（6/8个卡片时）：
- 6个卡片（2x3）：图标缩小为 `clamp(32px,3.2cqw,46px)`，内距收紧为 `clamp(0.7rem,1.2cqw,1.4rem)`，`data-density="compact"`
- 8个卡片（2x4）：图标缩小为 `clamp(28px,2.8cqw,40px)`，内距最紧 `clamp(0.6rem,1cqw,1.2rem)`，`data-density="compact" data-content-amount="dense"`

---

## Layout 1B：Side Accent Cover（封面页·右侧色块变体）

**适用场景**：技术汇报、路演（商业办公风/严肃风）；项目标题≤6字时推荐，视觉张力更强。

```html
<!-- Layout 1B：Side Accent Cover -->
<section class="slide" data-animate="hero" data-density="normal">
  <div style="display:grid;grid-template-columns:7fr 4fr;gap:0;grid-row:1/-1;height:100%;">
    <!-- 左栏：标题区，垂直居中 -->
    <div style="display:flex;flex-direction:column;justify-content:center;align-items:center;gap:clamp(1rem,2cqw,2rem);padding:clamp(1.5rem,3cqw,3rem);">
      <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.15em;text-transform:uppercase;">项目汇报 · Project Report</p>
      <h1 class="reveal h-hero" style="font-size:var(--hero-size);color:var(--brand-green);line-height:1.2;font-weight:700;">封面主标题</h1>
      <div class="brand-rule reveal" aria-hidden="true"></div>
      <p class="reveal" style="font-size:var(--subtitle-size);color:var(--text-secondary);max-width:55cqw;">封面副标题说明文字</p>
      <div class="reveal" style="display:flex;gap:clamp(1rem,2cqw,2rem);margin-top:clamp(0.5rem,1cqw,1rem);">
        <span style="font-size:var(--small-size);color:var(--text-tertiary);">部门名称</span>
        <span style="font-size:var(--small-size);color:var(--text-tertiary);">日期</span>
      </div>
    </div>
    <!-- 右栏：品牌绿色块，负边距接顶接底 -->
    <div class="reveal" style="background:var(--brand-green);margin-top:calc(-1 * var(--slide-padding));margin-right:calc(-1 * var(--slide-padding));margin-bottom:calc(-1 * var(--footer-height));padding:clamp(1.5rem,3cqw,3rem);display:flex;flex-direction:column;justify-content:center;">
      <p style="font-size:var(--h3-size);font-weight:600;color:#ffffff;line-height:1.5;margin-bottom:clamp(0.5rem,1cqw,1rem);">项目关键词</p>
      <ul style="font-size:var(--body-l1);color:#ffffff;line-height:1.5;padding-left:1em;opacity:0.95;display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);">
        <li>关键词标签 1</li>
        <li>关键词标签 2</li>
        <li>关键词标签 3</li>
        <li>关键词标签 4</li>
      </ul>
    </div>
  </div>
</section>
```

**规则**：
- 右侧色块内容为项目关键词/核心分类/技术栈标签，不得为空
- 右侧色块使用品牌绿（#00A758），禁止浅绿
- 内部容器加 `grid-row:1/-1; height:100%`（已内联），负边距同章节分隔页
- 左栏文字 `justify-content:center` 垂直居中

---

## Layout 11B：Summary Closing（结尾页·要点回顾变体）

**适用场景**：工作汇报、季度总结、宣讲路演（用途为"强调结论"时推荐）；培训课件/团建活动使用原始纯感谢版（Layout 11）。

```html
<!-- Layout 11B：Summary Closing -->
<section class="slide" data-animate="hero" data-density="relaxed">
  <div class="slide-header" style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:clamp(0.8rem,1.5cqw,1.5rem);">
    <!-- 上半区：结束语 -->
    <h2 class="reveal" style="font-size:var(--section-title-size);color:var(--brand-green);font-weight:700;">感谢聆听</h2>
    <div class="brand-rule reveal" aria-hidden="true" style="justify-content:center;"></div>
    <p class="reveal" style="font-size:var(--subtitle-size);color:var(--text-secondary);">副标题或项目名称</p>
    <!-- 下半区：3条核心结论（短装饰线，绿蓝交替） -->
    <div class="reveal" style="display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(0.8rem,1.5cqw,1.5rem);margin-top:clamp(1rem,2cqw,2rem);width:100%;">
      <div style="padding:clamp(0.8rem,1.5cqw,1.5rem);text-align:left;">
        <div style="width:clamp(100px,12cqw,200px);height:2px;background:var(--brand-green);margin-bottom:0.3em;"></div>
        <p style="font-size:var(--body-l1);font-weight:600;color:var(--brand-green);margin-bottom:0.3em;">结论标题一</p>
        <p style="font-size:var(--small-size);color:var(--text-secondary);line-height:1.5;">一句话结论说明</p>
      </div>
      <div style="padding:clamp(0.8rem,1.5cqw,1.5rem);text-align:left;">
        <div style="width:clamp(100px,12cqw,200px);height:2px;background:var(--accent-navy);margin-bottom:0.3em;"></div>
        <p style="font-size:var(--body-l1);font-weight:600;color:var(--accent-navy);margin-bottom:0.3em;">结论标题二</p>
        <p style="font-size:var(--small-size);color:var(--text-secondary);line-height:1.5;">一句话结论说明</p>
      </div>
      <div style="padding:clamp(0.8rem,1.5cqw,1.5rem);text-align:left;">
        <div style="width:clamp(100px,12cqw,200px);height:2px;background:var(--brand-green);margin-bottom:0.3em;"></div>
        <p style="font-size:var(--body-l1);font-weight:600;color:var(--brand-green);margin-bottom:0.3em;">结论标题三</p>
        <p style="font-size:var(--small-size);color:var(--text-secondary);line-height:1.5;">一句话结论说明</p>
      </div>
    </div>
  </div>
</section>
```

**规则**：
- 结论标题短装饰线绿蓝交替（奇绿偶蓝）
- 结论卡片文字左对齐，标题颜色跟随装饰线颜色
- 下方结论区与上方感谢语之间保持 `margin-top: clamp(1rem,2cqw,2rem)` 间距
- 结论条数固定3条；若结论为2条，改用 `repeat(2,1fr)` 并加宽卡片
- **左白区域文字居中**：使用 `display:grid; place-items:center; height:100%;` 确保内容水平垂直居中，内层容器加 `text-align:center;`
- **右绿区域延伸至底部**：使用 `margin-bottom: calc(-1 * var(--footer-height))` 突破页脚区域

---

## Layout 16：Metric+Highlight Mix（数字指标+背景说明混合页）

**适用场景**：数字展示+背景解读一页呈现，替代"一页纯数字+下一页纯文字"的拆分模式，提升信息密度效率。

```html
<!-- Layout 16：Metric+Highlight Mix -->
<section class="slide" data-density="compact" data-content-amount="dense">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">数据指标 · Metrics</p>
    <h2 class="reveal" style="font-size:var(--title-size);color:var(--text-primary);font-weight:700;">页面标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body">
    <!-- 上区（约1/3）：Metric Row 4个指标 -->
    <div class="reveal" style="display:grid;grid-template-columns:repeat(2,1fr);gap:clamp(0.5rem,1cqw,1.5rem);">
      <div style="padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,180px);height:2px;background:var(--brand-green);margin-bottom:0.3em;"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--brand-green);line-height:1;font-family:'Manrope',sans-serif;">指标1</span>
        <p style="font-size:var(--body-l1);color:var(--text-secondary);margin-top:0.2em;">指标说明</p>
        <p style="font-size:var(--small-size);color:var(--text-tertiary);">副说明</p>
      </div>
      <div style="padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,180px);height:2px;background:var(--accent-navy);margin-bottom:0.3em;"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--accent-navy);line-height:1;font-family:'Manrope',sans-serif;">指标2</span>
        <p style="font-size:var(--body-l1);color:var(--text-secondary);margin-top:0.2em;">指标说明</p>
        <p style="font-size:var(--small-size);color:var(--text-tertiary);">副说明</p>
      </div>
      <div style="padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,180px);height:2px;background:var(--brand-green);margin-bottom:0.3em;"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--brand-green);line-height:1;font-family:'Manrope',sans-serif;">指标3</span>
        <p style="font-size:var(--body-l1);color:var(--text-secondary);margin-top:0.2em;">指标说明</p>
        <p style="font-size:var(--small-size);color:var(--text-tertiary);">副说明</p>
      </div>
      <div style="padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <div style="width:clamp(130px,15cqw,180px);height:2px;background:var(--accent-navy);margin-bottom:0.3em;"></div>
        <span style="font-size:clamp(1.2rem,2.3cqw,2.7rem);font-weight:800;color:var(--accent-navy);line-height:1;font-family:'Manrope',sans-serif;">指标4</span>
        <p style="font-size:var(--body-l1);color:var(--text-secondary);margin-top:0.2em;">指标说明</p>
        <p style="font-size:var(--small-size);color:var(--text-tertiary);">副说明</p>
      </div>
    </div>
    <!-- 分割线 -->
    <div style="width:100%;height:1px;background:var(--divider);margin:clamp(0.5rem,1cqw,1rem) 0;"></div>
    <!-- 下区（约2/3）：Highlight Box 2-3个背景说明 -->
    <div class="reveal" style="display:flex;gap:var(--section-gap);flex:1;">
      <div style="flex:1;border-left:3px solid var(--brand-green);background:var(--brand-green-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.8rem,1.5cqw,1.5rem);">
        <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">说明标题一</h3>
        <p style="font-size:var(--body-l1);line-height:var(--line-height-body);color:var(--text-primary);">对应指标的背景说明文字，解释数据来源、趋势变化或业务含义。</p>
      </div>
      <div style="flex:1;border-left:3px solid var(--accent-navy);background:var(--accent-navy-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.8rem,1.5cqw,1.5rem);">
        <h3 style="font-size:var(--h3-size);color:var(--accent-navy);margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">说明标题二</h3>
        <p style="font-size:var(--body-l1);line-height:var(--line-height-body);color:var(--text-primary);">对应指标的背景说明文字，解释数据来源、趋势变化或业务含义。</p>
      </div>
    </div>
  </div>
</section>
```

**规则**：
- 上区 Metric Row 绿蓝交替（全局顺序，不按页重置）
- 下区 Highlight Box 绿蓝交替（绿版客户/产品，蓝版数据/合规）
- 上下区用 1px `var(--divider)` 分割线明确区分层级
- 两区间距用 `var(--section-gap)`，同区内用 `var(--content-gap)`
- 若下区有3个说明框，改为 `grid-template-columns:repeat(3,1fr)`

---

## H. 标题排版规则（标题断行与美观）

> 本规则控制所有 `h1`/`h2`/`h3` 标题的断行行为，防止自动换行导致单字行、不均匀两行等视觉缺陷。适用于所有版式的 slide-header 内标题。

### H1. 标题断行规则（最高优先级）

1. **保持单行优先（最高优先级）**：标题文本若单行能完整显示（≤容器可用宽度），必须保持单行，不主动断行。**≤10个中文字符的内容页标题禁止强行分两行**。封面页标题（`var(--hero-size)` 6.4cqw）仅当≥12字时才分两行
2. **语义边界断行**：标题仅当确实一行排不下时（≥11字），才选择语义自然的断点，禁止在任何位置随意截断：
   - **中文**：在词/短语边界断，如"自动开通与到期回收"→ 断在"自动开通"与"与到期回收"中间，不断在"自"后或"动"后
   - **中英混排**：在中文与英文的边界断，如"权限审核管理平台 v2.0"→ 断在"平台"与"v2.0"之间。**中英混排标题≤10字如"三级审批与SLA保障"（9字）保持单行，禁止断行**
   - **英文/数字**：不断单词，不断数字串
3. **两行均匀分布**：两行标题必须行宽接近（字数差≤3字），禁止一行满一行空：
   - ❌ "集中用户权限审核管" + "理平台 v2.0"（差6字，不均匀）
   - ❌ "集中用户权限审核管理平台" + "v2.0"（差8字，不均匀）
   - ✅ "集中用户权限审核管理" + "平台 v2.0"（差3字，较均匀）
4. **三行及以上禁止**：标题必须在两行以内完成。超过两行的标题必须精简用词削减到两行内

### H2. 标题排版样式

1. **CSS 防护**：`h2` 标题必须使用 `word-break: keep-all; overflow-wrap: break-word;` 防止浏览器在单词内断裂
2. **手动断行判定流程（必须按序执行）**：
   - ① 计算标题总字数（含标点）
   - ② 如果 ≤10字（中英混排标题同理按总字符计）→ **禁止加 `<br>`**，保持单行
   - ③ 如果 ≥11字 → 判断容器宽度下是否一行排得下：用 `max-width:85cqw` 做参考，内容页 `var(--content-title-size)` (2.6cqw) 下一行约容纳15-18个中文字符
   - ④ 一行确实排不下时，在语义边界插入 `<br>`，确保两行字数差≤3字
   - ⑤ 封面页（`var(--hero-size)` 6.4cqw）仅在 ≥12字时才分两行
3. **多行行距**：多行标题的 `line-height` 设为 1.3-1.4（比单行的1.2略大），行间距≥字间距
4. **标题宽度约束**：标题 `max-width` 建议设为 `85cqw`（封面页可设 `70cqw`），避免标题撑满整个顶部宽度导致过早换行
5. **封面/章节分隔标题豁免**：封面页 h1 使用 `var(--hero-size)` 6.4cqw 大字，章节分隔页使用 `var(--section-title-size)` 5.2cqw，需单独保证断行美观

### H3. 生成检查清单

生成每页标题后，逐项检查：
- [ ] 标题是否在两行以内？
- [ ] 如果两行，字数差是否≤3字？
- [ ] 断点是否在语义边界（中文短语/中英边界/标点后）？
- [ ] 是否有单字行？（单字行=不合格，必须修复）
- [ ] 手动 `<br>` 是否插在正确位置？

---

## 页脚与LOGO（手动嵌入备用代码）

> JS 方案（`SlidePresentation.addSlideFooters()`）会自动为每页添加LOGO+页码，通常无需手动嵌入。  
> **仅当 JS 方案失效时**，在每个 `<section class="slide">` 内添加以下代码：

```html
<div style="display:flex;align-items:center;gap:8px;position:absolute;left:var(--slide-padding);bottom:var(--slide-padding);">
  <img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEwAAABYCAMAAABoDuGUAAADAFBMVEX+/v4EqUzY9OhGxomx6M8ou3KQ3LUSsFx01qkVtWab4sI5wH3F7ts6w4JlzpkAoTyU4L5o0J3I8N9BwX8AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAD6xp00AAABAHRSTlP//////////////////////////wAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAPUZjQAAAAnxJREFUeNrNmet2rCAMhRsICN5mpn3/dz1TqmiiIBjWafPPpX7DZWcnOB8fvxJO0WuL9BqxggUU1gN9eQRbweoUZVHY2D1sOQvIyN4sAhs7KB7ZN2sPQ6Cwb1YpLLB2sMDawQKrEPbD2mA/rA2mAqsMtrAibGFF2OihHAYMZhhMQzlsmcRfginrWsH6qXuYJjDlwg61gKnX8n4DmPWrGMQwtT7bAGYBmsFmaAfThNWJdGbIsHpRBuxZBmXpNOwmaIW5uVsvrYSJ7jaWk7oGbiwrtqCYQtCL/UwnWfUwTM3xDiyqQsttG0kyCmFR+iiH4bnA7sHWK9+g1CnIV4QqmM0OrBKmcytWC1sf/pTBQhuKGY3tYZZ56Iulot57j8vDLDPkmRmhJlPGLMwyd5+Zq2oy6i7bUllWKmZm0RNdkiEHs6zuzKw+DvFkAWwNjjBWxB70Wf0YuF+7JIzf8synpk0Hz6u+T/E7Ln1CsxebWXfyiyNTwqD1UhiaNWRS2LMZzJFSLgy7iVYe7/KtfCsYhuxoBAtC+9KiMBfmekv1ugVsHdmzAQv5QVkSuuGSXbQD9wbWYpaf0HAvh2Nn9/RLuEpW9K99bevglnkrOHsv/oK/pVe2YgZuyGU7PKhzHacre4blEuka24YKlknPH0yJ/tQXQFqvsUF878L1nqKH9GmLHhLBFXpYOinx9Ih+9uD+MP+60nOQTgqHA6u8qc9c9BOJPVlZSz5XJMfFZxpE53ADKnTmWMRzO24OFcyY6V2DJnO80/XlWryKEj2iL+5Taiphtn8qtml1NdepyveWL5in0en6/he1PyXdrWmj1WbLf/CTk/bkCpf4z/8A/QNjsRY/65vlIwAAAABJRU5ErkJggg==" alt="中宏保险" style="max-height:clamp(28px,4cqh,44px);width:auto;">
  <b style="display:inline-block;vertical-align:middle;">
    <span style="display:block;font-size:clamp(12px,1.6cqw,18px);color:#00A758;font-weight:bold;letter-spacing:2px;">中宏保险</span>
    <span style="display:block;font-size:clamp(6px,0.7cqw,8px);color:#00A758;font-weight:normal;">MANULIFE-SINOCHEM</span>
  </b>
</div>
```

---

## 网格布局速查

| 配比 | 写法 | 用途 |
|------|------|------|
| 1:1 | `grid-template-columns:1fr 1fr` | 对比/并列 |
| 7:5 | `grid-template-columns:7fr 5fr` | 左文右图 |
| 5:7 | `grid-template-columns:5fr 7fr` | 左图右文 |
| 8:4 | `grid-template-columns:8fr 4fr` | 大段文字+小图 |
| 3等分 | `grid-template-columns:repeat(3,1fr)` | 3项并列 |
| 4等分 | `grid-template-columns:repeat(2,1fr)` 2×2 | 4项2行2列 |
| 5等分 | `grid-template-columns:repeat(5,1fr)` | 5项并列(compact) |
| **5fr:4fr** | **`grid-template-columns:5fr 4fr`** | **Split 1+3(左大右小)** |
| **6fr:5fr** | **`grid-template-columns:6fr 5fr`** | **Split 左大右4** |
| **3fr:8fr** | **`grid-template-columns:3fr 8fr`** | **≤3模块侧边块** |

所有网格预留 `gap: clamp(0.5rem, 1.5cqw, 1rem)`，可单独覆写。

---

## 页面节奏建议

推荐以下节奏（8页模板）：

| 页 | 版式 | 用途 |
|---|------|------|
| 1 | Hero Cover | 开场 |
| 2 | KPI Hero 或 **Metric Row** | 数据抛出 |
| 3 | **Feature Grid** 或 Two Column | 核心内容 |
| 4 | Section Divider | 呼吸过渡 |
| 5 | Pipeline | 流程讲解 |
| 6 | **Highlight Box** 或 Comparison | 对比/要点 |
| 7 | Big Quote | 金句/总结 |
| 8 | Closing | 收尾 |

推荐节奏（14页模板）：

| 页 | 版式 | 用途 |
|---|------|------|
| 1 | Hero Cover | 开场 |
| 2 | KPI Hero | 核心数据 |
| 3 | **Feature Grid** | 功能全景 |
| 4 | Section Divider | 第一部分 |
| 5 | Two Column | 详细内容 |
| 6 | **Highlight Box** | 要点强调 |
| 7 | Pipeline | 流程讲解 |
| 8 | Section Divider | 第二部分 |
| 9 | **Metric Row** | 数据指标 |
| 10 | Table/Data | 表格数据 |
| 11 | Comparison | 对比分析 |
| 12 | **Feature Grid** | 更多功能 |
| 13 | Big Quote | 金句总结 |
| 14 | Closing | 收尾 |

先画版式规划表，再动手写代码。跳过规划直接粘骨架 = 全是同一版式。

---

## Layout 17：Chart Bar（纯CSS柱状图）

纯CSS/SVG实现的垂直柱状图，用于数据对比展示。柱体绿蓝交替，无需JS依赖。

**适用模块数量**：3-6组数据对比

```html
<!-- Layout 17：Chart Bar（3-6组柱状图） -->
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">数据对比 · Comparison</p>
    <h2 class="reveal">数据对比标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;flex-direction:column;gap:var(--content-gap);flex:1;">
    <p class="reveal hook-sentence" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);">从[痛点]到[解决方案]，具体内容...</p>
    <!-- ⚠️ 必须使用 align-items:stretch + flex wrapper（不可用 align-items:flex-end——flex-end 使柱列不拉伸，子元素 height:% 无法解析，柱条不可见） -->
    <div class="reveal" style="display:flex;gap:clamp(1rem,2cqw,2rem);align-items:stretch;flex:1;min-height:clamp(150px,28cqh,260px);">
      <!-- 柱1：绿色 -->
      <div style="flex:1;display:flex;flex-direction:column;align-items:center;">
        <span style="font-size:var(--h3-size);font-weight:700;color:var(--brand-green);">85%</span>
        <div style="flex:1;width:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;">
          <div style="width:100%;max-width:clamp(40px,6cqw,80px);height:70%;background:var(--brand-green);border-radius:var(--corner-radius) var(--corner-radius) 0 0;"></div>
        </div>
        <span style="font-size:var(--body-l1);color:var(--text-secondary);">Q1</span>
      </div>
      <!-- 柱2：蓝色 -->
      <div style="flex:1;display:flex;flex-direction:column;align-items:center;">
        <span style="font-size:var(--h3-size);font-weight:700;color:var(--accent-navy);">67%</span>
        <div style="flex:1;width:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;">
          <div style="width:100%;max-width:clamp(40px,6cqw,80px);height:55%;background:var(--accent-navy);border-radius:var(--corner-radius) var(--corner-radius) 0 0;"></div>
        </div>
        <span style="font-size:var(--body-l1);color:var(--text-secondary);">Q2</span>
      </div>
      <!-- 柱3：绿色 -->
      <div style="flex:1;display:flex;flex-direction:column;align-items:center;">
        <span style="font-size:var(--h3-size);font-weight:700;color:var(--brand-green);">92%</span>
        <div style="flex:1;width:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;">
          <div style="width:100%;max-width:clamp(40px,6cqw,80px);height:80%;background:var(--brand-green);border-radius:var(--corner-radius) var(--corner-radius) 0 0;"></div>
        </div>
        <span style="font-size:var(--body-l1);color:var(--text-secondary);">Q3</span>
      </div>
      <!-- 柱4：蓝色 -->
      <div style="flex:1;display:flex;flex-direction:column;align-items:center;">
        <span style="font-size:var(--h3-size);font-weight:700;color:var(--accent-navy);">78%</span>
        <div style="flex:1;width:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;">
          <div style="width:100%;max-width:clamp(40px,6cqw,80px);height:65%;background:var(--accent-navy);border-radius:var(--corner-radius) var(--corner-radius) 0 0;"></div>
        </div>
        <span style="font-size:var(--body-l1);color:var(--text-secondary);">Q4</span>
      </div>
    </div>
    <!-- 底部趋势色块（Chart Bar 无横竖线装饰，底部用竖线色块补充，与竖向柱体方向一致） -->
    <div class="reveal" style="display:flex;gap:var(--section-gap);">
      <div style="flex:1;border-left:3px solid var(--brand-green);background:var(--brand-green-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <p style="font-size:var(--body-l1);font-weight:600;color:var(--brand-green-dark);margin-bottom:clamp(0.1rem,0.2cqw,0.2rem);">趋势标题</p>
        <p style="font-size:var(--small-size);color:var(--text-secondary);line-height:1.5;">趋势说明文字≥20字</p>
      </div>
      <div style="flex:1;border-left:3px solid var(--accent-navy);background:var(--accent-navy-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.6rem,1.2cqw,1.2rem);">
        <p style="font-size:var(--body-l1);font-weight:600;color:var(--accent-navy-dark);margin-bottom:clamp(0.1rem,0.2cqw,0.2rem);">对比标题</p>
        <p style="font-size:var(--small-size);color:var(--text-secondary);line-height:1.5;">对比说明文字≥20字</p>
      </div>
    </div>
  </div>
</section>
```

**规则**：
- 柱体绿蓝交替（奇绿偶蓝），高度用百分比（`height:X%`）表示数据比例
- 柱顶标注数值（`font-weight:700`），底部标签用 `var(--small-size)`
- 底部必须加趋势色块填充（装饰方向一致性：仅 `border-top` 横线，禁止 `border-left` 竖线）
- 3组数据用 `repeat(3,1fr)`，5-6组用 `repeat(5,1fr)` 或 `repeat(6,1fr)` 并缩小柱宽为 `max-width:clamp(30px,4cqw,60px)`

---

## Layout 18：Chart Horizontal Bar（水平条形图）

水平条形图，用于排名/进度/占比对比。适合4-6项数据。

```html
<!-- Layout 18：Chart Horizontal Bar（4-6组水平条形） -->
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">排名 · Ranking</p>
    <h2 class="reveal">排名/进度标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;flex-direction:column;gap:var(--content-gap);flex:1;">
    <p class="reveal hook-sentence" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);">从[痛点]到[解决方案]，具体内容...</p>
    <div class="reveal" style="display:flex;flex-direction:column;gap:clamp(0.6rem,1.2cqw,1.2rem);flex:1;justify-content:space-evenly;">
      <!-- 条1：绿色 -->
      <div style="display:flex;align-items:center;gap:clamp(0.5rem,1cqw,1rem);">
        <div style="width:clamp(60px,10cqw,120px);text-align:right;font-size:var(--body-l2);color:var(--text-primary);font-weight:500;">类别一</div>
        <div style="flex:1;background:var(--bg-secondary);border-radius:0 var(--corner-radius) var(--corner-radius) 0;height:clamp(20px,3cqh,36px);overflow:hidden;">
          <div style="width:85%;height:100%;background:var(--brand-green);border-radius:0 var(--corner-radius) var(--corner-radius) 0;"></div>
        </div>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--brand-green);min-width:clamp(36px,4cqw,52px);text-align:right;">85%</span>
      </div>
      <!-- 条2：蓝色 -->
      <div style="display:flex;align-items:center;gap:clamp(0.5rem,1cqw,1rem);">
        <div style="width:clamp(60px,10cqw,120px);text-align:right;font-size:var(--body-l2);color:var(--text-primary);font-weight:500;">类别二</div>
        <div style="flex:1;background:var(--bg-secondary);border-radius:0 var(--corner-radius) var(--corner-radius) 0;height:clamp(20px,3cqh,36px);overflow:hidden;">
          <div style="width:67%;height:100%;background:var(--accent-navy);border-radius:0 var(--corner-radius) var(--corner-radius) 0;"></div>
        </div>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--accent-navy);min-width:clamp(36px,4cqw,52px);text-align:right;">67%</span>
      </div>
      <!-- 条3：绿色 -->
      <div style="display:flex;align-items:center;gap:clamp(0.5rem,1cqw,1rem);">
        <div style="width:clamp(60px,10cqw,120px);text-align:right;font-size:var(--body-l2);color:var(--text-primary);font-weight:500;">类别三</div>
        <div style="flex:1;background:var(--bg-secondary);border-radius:0 var(--corner-radius) var(--corner-radius) 0;height:clamp(20px,3cqh,36px);overflow:hidden;">
          <div style="width:45%;height:100%;background:var(--brand-green);border-radius:0 var(--corner-radius) var(--corner-radius) 0;"></div>
        </div>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--brand-green);min-width:clamp(36px,4cqw,52px);text-align:right;">45%</span>
      </div>
      <!-- 条4：蓝色 -->
      <div style="display:flex;align-items:center;gap:clamp(0.5rem,1cqw,1rem);">
        <div style="width:clamp(60px,10cqw,120px);text-align:right;font-size:var(--body-l2);color:var(--text-primary);font-weight:500;">类别四</div>
        <div style="flex:1;background:var(--bg-secondary);border-radius:0 var(--corner-radius) var(--corner-radius) 0;height:clamp(20px,3cqh,36px);overflow:hidden;">
          <div style="width:23%;height:100%;background:var(--accent-navy);border-radius:0 var(--corner-radius) var(--corner-radius) 0;"></div>
        </div>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--accent-navy);min-width:clamp(36px,4cqw,52px);text-align:right;">23%</span>
      </div>
    </div>
  </div>
</section>
```

**规则**：
- 条形绿蓝交替（奇绿偶蓝），宽度用百分比表示数据
- 左侧标签区固定宽度 `clamp(60px,10cqw,120px)`，右侧百分比数值右对齐
- 条形背景用 `var(--bg-secondary)` 底色，前景条用品牌色
- 5-6项时条形高度缩小为 `clamp(16px,2.5cqh,30px)`，`data-density="compact"`

---

## Layout 19：Chart Donut（环形图/饼图）

纯CSS `conic-gradient` 实现的环形图，用于占比/构成展示。3-6段均可。

```html
<!-- Layout 19：Chart Donut（3-6段环形图+图例） -->
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">构成 · Composition</p>
    <h2 class="reveal">数据构成标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;gap:var(--section-gap);align-items:center;flex:1;margin-top:clamp(1rem,2cqw,2rem);">
    <p class="reveal hook-sentence" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);display:none;">从[痛点]到[解决方案]，具体内容...</p>
    <!-- 左侧：环形图 -->
    <div class="reveal" style="flex:0 0 clamp(140px,25cqw,240px);position:relative;display:flex;align-items:center;justify-content:center;">
      <!-- conic-gradient 5段：品牌绿/蓝/深绿/深蓝/灰 循环色板 -->
      <div style="width:clamp(140px,25cqw,240px);height:clamp(140px,25cqw,240px);border-radius:50%;
        background:conic-gradient(
          var(--brand-green) 0% 35%,
          var(--accent-navy) 35% 60%,
          var(--brand-green-dark) 60% 75%,
          var(--accent-navy-dark) 75% 87%,
          var(--text-secondary) 87% 100%
        );"></div>
      <!-- 中心圆（环形孔） -->
      <div style="position:absolute;top:20%;left:20%;width:60%;height:60%;border-radius:50%;background:var(--bg-primary);display:flex;flex-direction:column;align-items:center;justify-content:center;">
        <span style="font-size:clamp(1.1rem,1.75cqw,1.8rem);font-weight:800;color:var(--brand-green);font-family:'Manrope',sans-serif;">100%</span>
        <span style="font-size:var(--small-size);color:var(--text-secondary);">总计</span>
      </div>
    </div>
    <!-- 右侧：图例 -->
    <div class="reveal" style="flex:1;display:flex;flex-direction:column;gap:clamp(0.5rem,1cqw,1rem);">
      <div style="display:flex;align-items:center;gap:clamp(0.4rem,0.8cqw,0.8rem);">
        <div style="width:16px;height:16px;border-radius:3px;background:var(--brand-green);flex-shrink:0;"></div>
        <span style="font-size:var(--body-l2);color:var(--text-primary);flex:1;">类别一</span>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--brand-green);">35%</span>
      </div>
      <div style="display:flex;align-items:center;gap:clamp(0.4rem,0.8cqw,0.8rem);">
        <div style="width:16px;height:16px;border-radius:3px;background:var(--accent-navy);flex-shrink:0;"></div>
        <span style="font-size:var(--body-l2);color:var(--text-primary);flex:1;">类别二</span>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--accent-navy);">25%</span>
      </div>
      <div style="display:flex;align-items:center;gap:clamp(0.4rem,0.8cqw,0.8rem);">
        <div style="width:16px;height:16px;border-radius:3px;background:var(--brand-green-dark);flex-shrink:0;"></div>
        <span style="font-size:var(--body-l2);color:var(--text-primary);flex:1;">类别三</span>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--brand-green-dark);">15%</span>
      </div>
      <div style="display:flex;align-items:center;gap:clamp(0.4rem,0.8cqw,0.8rem);">
        <div style="width:16px;height:16px;border-radius:3px;background:var(--accent-navy-dark);flex-shrink:0;"></div>
        <span style="font-size:var(--body-l2);color:var(--text-primary);flex:1;">类别四</span>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--accent-navy-dark);">12%</span>
      </div>
      <div style="display:flex;align-items:center;gap:clamp(0.4rem,0.8cqw,0.8rem);">
        <div style="width:16px;height:16px;border-radius:3px;background:var(--text-secondary);flex-shrink:0;"></div>
        <span style="font-size:var(--body-l2);color:var(--text-primary);flex:1;">其他</span>
        <span style="font-size:var(--body-l2);font-weight:600;color:var(--text-secondary);">13%</span>
      </div>
    </div>
  </div>
</section>
```

**规则**：
- 色板循环：`--brand-green` → `--accent-navy` → `--brand-green-dark` → `--accent-navy-dark` → `--text-secondary`
- 3段时只用前3色，4段用前4色，5-6段用全部+可复用浅色版
- 环形孔中心显示总计数字
- 图例每行：色块(16px方) + 标签 + 百分比（`font-weight:600`）
- 严禁渐变色，所有扇区为纯色

---

## Layout 20：Node Diagram（节点关系图）

圆形节点+连线的关系展示，用于组织架构、系统关系、分类关系。

**3节点变体（1中心+2下级）**：
```html
<!-- Layout 20：Node Diagram（3节点关系） -->
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">关系 · Relationship</p>
    <h2 class="reveal">关系图标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;flex-direction:column;align-items:center;justify-content:center;flex:1;gap:var(--content-gap);">
    <p class="reveal hook-sentence" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);">从[痛点]到[解决方案]，具体内容...</p>
    <!-- 中心节点 -->
    <div class="reveal" style="display:flex;flex-direction:column;align-items:center;gap:clamp(0.5rem,1cqw,1rem);">
      <div style="min-width:clamp(60px,9cqw,120px);min-height:clamp(60px,9cqw,120px);padding:clamp(0.3rem,0.6cqw,1rem);aspect-ratio:1;border-radius:50%;background:var(--brand-green);color:#fff;display:flex;align-items:center;justify-content:center;font-size:min(var(--h3-size),clamp(1.4rem,1.8cqw,2.4rem));font-weight:700;text-align:center;overflow:hidden;">核心概念</div>
      <!-- 连线区（SVG） -->
      <svg width="200" height="40" style="overflow:visible;">
        <line x1="50" y1="0" x2="0" y2="40" stroke="var(--divider)" stroke-width="1"/>
        <line x1="150" y1="0" x2="200" y2="40" stroke="var(--divider)" stroke-width="1"/>
      </svg>
      <!-- 下级节点 -->
      <div style="display:flex;gap:clamp(2rem,6cqw,6rem);">
        <div style="min-width:clamp(44px,5cqw,60px);min-height:clamp(44px,5cqw,60px);padding:clamp(0.35em,0.6cqw,0.8em);aspect-ratio:1;border-radius:50%;background:var(--accent-navy-soft);border:2px solid var(--accent-navy);color:var(--accent-navy-dark);display:flex;align-items:center;justify-content:center;font-size:min(var(--body-l1),clamp(1.0rem,1.2cqw,1.6rem));font-weight:600;text-align:center;overflow:hidden;">模块A</div>
        <div style="min-width:clamp(44px,5cqw,60px);min-height:clamp(44px,5cqw,60px);padding:clamp(0.35em,0.6cqw,0.8em);aspect-ratio:1;border-radius:50%;background:var(--brand-green-soft);border:2px solid var(--brand-green);color:var(--brand-green-dark);display:flex;align-items:center;justify-content:center;font-size:min(var(--body-l1),clamp(1.0rem,1.2cqw,1.6rem));font-weight:600;text-align:center;overflow:hidden;">模块B</div>
      </div>
    </div>
  </div>
</section>
```

**4节点变体（1中心+3下级）**：中心节点下方3个下级节点横排，`gap:clamp(1.5rem,4cqw,4rem)`，连接线从中心扇形展开。

**6节点变体（无中心）**：2×3或3×2网格排列，每节点为圆形，用CSS `border` + `gap` 暗示关系（无连线），绿蓝交替。

**规则**：
- 中心圆用 `brand-green` 实底白字，下级圆用 `soft` 底+`border`+`dark` 字
- 下级圆绿蓝交替：奇数位 `accent-navy-soft`，偶数位 `brand-green-soft`
- 节点圆形使用自适应尺寸：`min-width` + `min-height` + `aspect-ratio:1`，文字撑开时圆形自动扩大保持正圆
- 连线用 SVG `<line>` 或 `<path>`，颜色 `var(--divider)`，宽度1px
- **两种排列变体**：
  - 纵向（上→下）：外层 `display:flex;flex-direction:column;align-items:center`，层间用向下箭头SVG连接（适合3-6层）
  - 横向（左→右）：外层 `display:flex;flex-direction:row;align-items:center;justify-content:center`，层间用右向箭头SVG连接（适合≤3层）
- 节点内文字简短（≤4字为佳），超过时通过自适应圆自动扩大容纳

---

## Layout 21：Split Layout（分割布局）

上下或左右分割布局，用于5个模块的多种排布，以及4模块的1+3变体。填补5模块排布空白。

**1+4变体（上1大+下4小）**：
```html
<!-- Layout 21：Split Layout 1+4（5模块） -->
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">要点 · Key Points</p>
    <h2 class="reveal">页面标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:flex;flex-direction:column;gap:var(--section-gap);flex:1;margin-top:clamp(0.5rem,1cqw,1rem);">
    <p class="reveal hook-sentence" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);">从[痛点]到[解决方案]，具体内容...</p>
    <!-- 上区：1个大模块（跨满宽） -->
    <div class="reveal" style="border-left:3px solid var(--brand-green);background:var(--brand-green-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.8rem,1.5cqw,1.5rem);">
      <h3 style="font-size:var(--h3-size);color:var(--brand-green);margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">核心要点标题</h3>
      <p style="font-size:var(--body-size);color:var(--text-primary);line-height:var(--line-height-body);">核心要点的详细描述，说明为什么这是最重要的模块，至少2行≥30字。</p>
    </div>
    <!-- 分割线 -->
    <div style="width:100%;height:1px;background:var(--divider);"></div>
    <!-- 下区：4个小编号卡 -->
    <div class="reveal" style="display:grid;grid-template-columns:repeat(2,1fr);gap:clamp(0.5rem,1cqw,1.2rem);">
      <div style="display:flex;gap:clamp(0.3rem,0.5cqw,0.5rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(28px,2.8cqw,40px);height:clamp(28px,2.8cqw,40px);border-radius:8px;background:var(--brand-green);color:#fff;display:flex;align-items:center;justify-content:center;font-size:var(--body-l2);font-weight:700;">01</div>
        <div><p style="font-size:var(--body-l1);font-weight:600;color:var(--text-primary);">标题</p><p style="font-size:var(--body-l2);color:var(--text-secondary);">简短说明</p></div>
      </div>
      <div style="display:flex;gap:clamp(0.3rem,0.5cqw,0.5rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(28px,2.8cqw,40px);height:clamp(28px,2.8cqw,40px);border-radius:8px;background:var(--accent-navy);color:#fff;display:flex;align-items:center;justify-content:center;font-size:var(--body-l2);font-weight:700;">02</div>
        <div><p style="font-size:var(--body-l1);font-weight:600;color:var(--text-primary);">标题</p><p style="font-size:var(--body-l2);color:var(--text-secondary);">简短说明</p></div>
      </div>
      <div style="display:flex;gap:clamp(0.3rem,0.5cqw,0.5rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(28px,2.8cqw,40px);height:clamp(28px,2.8cqw,40px);border-radius:8px;background:var(--brand-green);color:#fff;display:flex;align-items:center;justify-content:center;font-size:var(--body-l2);font-weight:700;">03</div>
        <div><p style="font-size:var(--body-l1);font-weight:600;color:var(--text-primary);">标题</p><p style="font-size:var(--body-l2);color:var(--text-secondary);">简短说明</p></div>
      </div>
      <div style="display:flex;gap:clamp(0.3rem,0.5cqw,0.5rem);align-items:flex-start;">
        <div style="flex-shrink:0;width:clamp(28px,2.8cqw,40px);height:clamp(28px,2.8cqw,40px);border-radius:8px;background:var(--accent-navy);color:#fff;display:flex;align-items:center;justify-content:center;font-size:var(--body-l2);font-weight:700;">04</div>
        <div><p style="font-size:var(--body-l1);font-weight:600;color:var(--text-primary);">标题</p><p style="font-size:var(--body-l2);color:var(--text-secondary);">简短说明</p></div>
      </div>
    </div>
  </div>
</section>
```

**2+3变体（上2大+下3小，5模块）**：
- 上区2个Highlight Box（绿蓝），`grid-template-columns:1fr 1fr`
- 分割线
- 下区3个小编号卡，`grid-template-columns:repeat(3,1fr)`，编号圆绿蓝绿交替

**1+3变体（4模块）**：
- 左侧1个大模块（`5fr`）含 h3 + 多行描述 + 可选指标
- 右侧3个小模块（`4fr`）竖排，每模块1行标题+1行描述
- `grid-template-columns:5fr 4fr`

**左大右4变体（5模块）**：
- 左侧1大模块（`6fr`）竖跨全高
- 右侧4小卡（`5fr`）2×2网格
- `grid-template-columns:6fr 5fr`

**规则**：
- 上下区用 `1px solid var(--divider)` 分割线明确区分
- 两区间距 `var(--section-gap)`，同区内用 `var(--content-gap)`
- 编号圆绿蓝交替（奇绿偶蓝），紧凑尺寸 `clamp(28px,2.8cqw,40px)`
- 下区卡片无背景无边框（纯编号+文字），避免与上区Highlight Box重复

---

## Layout 22：Comparison Dual（PART标签版双栏对比）

带PART标签的双栏对比，视觉区分比Comparison更明确，适合方案对比、新旧对比。

```html
<!-- Layout 22：Comparison Dual（PART标签双栏对比） -->
<section class="slide" data-density="normal">
  <div class="slide-header">
    <p class="reveal" style="font-size:var(--small-size);color:var(--brand-green);">对比 · Comparison</p>
    <h2 class="reveal">方案对比标题</h2>
    <div class="brand-rule reveal" aria-hidden="true"></div>
  </div>
  <div class="slide-body" style="display:grid;grid-template-columns:1fr 1fr;gap:var(--section-gap);flex:1;margin-top:clamp(1rem,2cqw,2rem);">
    <p class="reveal hook-sentence" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);grid-column:1/-1;">从[痛点]到[解决方案]，具体内容...</p>
    <!-- 左栏：PART 01 -->
    <div class="reveal" style="border-top:2px solid var(--brand-green);padding-top:clamp(0.6rem,1.2cqw,1.2rem);">
      <p style="font-size:var(--small-size);color:var(--brand-green);letter-spacing:0.1em;text-transform:uppercase;margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">PART 01</p>
      <h3 style="font-size:var(--h3-size);color:var(--text-primary);font-weight:700;margin-bottom:clamp(0.4rem,0.8cqw,0.8rem);">方案A标题</h3>
      <ul style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);padding-left:1em;display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);">
        <li>要点一：关键特征说明</li>
        <li>要点二：核心优势描述</li>
        <li>要点三：适用场景列举</li>
      </ul>
    </div>
    <!-- 右栏：PART 02 -->
    <div class="reveal" style="border-top:2px solid var(--accent-navy);padding-top:clamp(0.6rem,1.2cqw,1.2rem);">
      <p style="font-size:var(--small-size);color:var(--accent-navy);letter-spacing:0.1em;text-transform:uppercase;margin-bottom:clamp(0.2rem,0.4cqw,0.4rem);">PART 02</p>
      <h3 style="font-size:var(--h3-size);color:var(--text-primary);font-weight:700;margin-bottom:clamp(0.4rem,0.8cqw,0.8rem);">方案B标题</h3>
      <ul style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);padding-left:1em;display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.5rem);">
        <li>要点一：关键特征说明</li>
        <li>要点二：核心优势描述</li>
        <li>要点三：适用场景列举</li>
      </ul>
    </div>
  </div>
</section>
```

**规则**：
- 左栏 `PART 01` 用绿色（`--brand-green`），右栏 `PART 02` 用蓝色（`--accent-navy`）
- PART标签样式：`font-size:var(--small-size); letter-spacing:0.1em; text-transform:uppercase`
- 两栏顶部各用2px色线区分（绿/蓝），替代传统竖线分隔
- 每栏包含：PART标签 + h3标题 + ul要点列表（≥3条）
- 两栏内容量差异不得超过20%，否则需补内容或调结构

---

## I. 模块数量→版式选择决策树

生成时根据模块数量和信息类型，从此决策树选择版式变体：

| 模块数 | 信息类型 | 首选版式 | 备选版式 | 备注 |
|-------|---------|---------|---------|------|
| 2 | 要点对比 | L22 Comparison Dual | L13 Highlight Box 2框 | PART标签版区分度更高 |
| 2 | 要点强调 | L13 Highlight Box 2框横排 | L13 左绿侧边+2竖排 | ≤3模块侧边块优先 |
| 2 | 数字指标 | L14 Metric Row 2列 | L3 KPI Hero 2卡 | Metric Row更轻量 |
| 2 | 图文混排 | L4 Two Column 左文右图 | — | 7:5分栏 |
| 2 | 核心结论 | L24 Color Block 绿蓝双栏 | L13 Highlight Box | 色块冲击力更强 |
| 3 | 功能/特性 | L15 Feature Grid 3横排 | L13 Highlight Box 3竖排 | 横排更适合带图标的特性 |
| 3 | 关系展示 | L20 Node Diagram 3节点 | — | 中心+2下级圆 |
| 3 | 要点强调 | L13 Highlight Box 3竖排 | L13 左绿侧边+3竖排 | ≤3模块侧边块优先 |
| 3 | 层级差异 | L21 Split 品字型(1上2下) | — | 上1大+下2小 |
| 3 | 数字指标 | L14 Metric Row 3列 | — | 绿蓝绿交替顶线 |
| 3 | 平台能力 | L25 Icon Dashboard 3列 | L15 Feature Grid 3横排 | 无框图标+短描述，描述≤15字 |
| 4 | 编号/功能 | L15 Feature Grid 2×2编号 | L15 Feature Grid 2×2图标 | 编号圆01-04 vs 图标圆 |
| 4 | 数字指标 | L14 Metric Row 2×2列 | L3 KPI Hero 2×2卡 | 无框色线 vs 卡片框 |
| 4 | 混合内容 | L16 Metric+Highlight Mix | L21 Split 2+2上下 | 上数字下说明 |
| 4 | 主次分明 | L21 Split 1+3(左大右小) | — | 5fr:4fr分栏 |
| 4 | 数据对比 | L17 Chart Bar 4组 | L18 Chart H-Bar 4组 | 垂直柱 vs 水平条 |
| 4 | 排名/进度 | L18 Chart H-Bar 4组 | L26 Progress Track 4条 | 水平条形 vs 进度条 |
| 4 | 达标率/完成度 | L26 Progress Track 4条 | L18 Chart H-Bar 4组 | 进度条+目标线更直观 |
| 4 | 核心结论+辅助 | L24 Color Block 1+3 | L21 Split 1+3 | 上色块结论+下3要点 |
| **5** | **有1个核心** | **L21 Split 1+4** | — | **上1大Highlight+下4小编号** |
| **5** | **两层结构** | **L21 Split 2+3** | — | **上2大+下3小编号** |
| **5** | **编号列表** | **L15 Feature Grid 5横排(compact)** | **L21 Split 1+4** | **5横排需compact密度** |
| **5** | **占比/构成** | **L19 Chart Donut 5段** | — | **环形图+图例** |
| **5** | **主次+网格** | **L21 Split 左大右4** | — | **左1大+右2×2小卡** |
| **5** | **达标率/完成度** | **L26 Progress Track 5条** | — | **进度条+目标线** |
| 6 | 功能/特性 | L15 Feature Grid 2×3 | L15 Feature Grid 3×2 | **禁止6横排**，必须2×3或3×2 |
| 6 | 数字指标 | L14 Metric Row 2×3 | L3 KPI Hero 2×3 | 双行指标 |
| 6 | 占比/构成 | L19 Chart Donut 6段 | — | 6色循环色板 |
| 6 | 平台能力 | L25 Icon Dashboard 2×3 | L15 Feature Grid 2×3 | 无框图标 vs 有框卡片 |
| 7+ | 密集功能 | L15 Feature Grid 2×4(dense) | Text-Heavy 双栏 | dense密度 |
| 任意 | 架构/关系 | L20 Node Diagram | — | 按节点数选变体 |
| 任意 | 里程碑/历程 | L23 Timeline | — | 有日期锚点的时间标记，不用Pipeline |
| 任意 | 核心结论/摘要 | L24 Color Block | L13 Highlight Box | 需强视觉冲击时用色块 |
| 任意 | 分类+内容说明 | L27 Duo-Stripe | L13 Highlight Box | 左色带分类+右内容，有明确分类标签 |
| 任意 | 战略→执行→操作 | L28 Tier Stack | L15 Feature Grid + 竖线 | 3层递进结构，逐层偏移 |
| 任意 | 分类标识卡片 | L29 Top Ribbon | L15 Feature Grid | 顶部色带标识类型+下方内容 |
| 任意 | 内容+底部关键数据 | L30 Bottom Callout | L13 Highlight Box | 上说明+底色带拉出关键数据 |
| 任意 | 资质/荣誉/证书 | L31 Nested Frame | L15 Feature Grid | 框中框双层，证书式展示 |

**决策规则**：
- 5模块页面**必须**使用 Split Layout（1+4/2+3/左大右4），不得强行塞入 Feature Grid 或竖线模块
- 4模块有多种排布选择时，优先选与前后页不同结构的变体
- 3模块首选 Feature Grid 3横排（功能类）或 Node Diagram（关系类），避免与相邻页同结构

**模块数量与版式匹配规则（NON-NEGOTIABLE）**：
- Highlight Box **仅2个独立要点**时：禁止使用标准并排2模块；必须选其一——
  - 改用 **Two Column（竖线双栏）+ 左绿侧边块（3fr:8fr）** 布局
  - 或**补第3个完整模块凑成3框** → 使用标准 Highlight Box 纵向3框模板。补的模块必须满足（三选一）：①数据型callout（含关键数字/指标）②引用型总结（共性提炼）③增值说明（主题下第三维信息）。格式：h3标题 + p描述段，禁止纯色块或单句短文字
  - 或使用纵向2框变体：容器 `display:flex;flex-direction:column;flex:1;`，每框 `flex:1;justify-content:center;` 平分垂直空间（仅当总字数≥200字时可用，字数不足时纵向拉伸无效，必须改用前两种方案）
- Feature Grid **仅2个卡片**时：禁止使用卡片页（2个卡片必导致底部大面积空白）；必须改用竖线双栏模块（Two Column 双文字栏变体）
- Two Column 双文字栏 **左右各仅2个模块**时：每个模块内的 `<p>` 描述段必须加 `flex:1;display:flex;align-items:center;`，使文字块纵向拉伸填充，禁止顶部对齐后留出底部空白
- **Metric Row 页（仅4列无框数字）**：若仅有 1 行 anchor 句 + 4 列数字指标且无底部填充区块，判定为底部空白超标。必须在指标行下方补充 callout/数据表/趋势块，使其内容总字数≥120字
- **所有内容页**（封面/结尾除外）：任意模块数≤3且非竖向堆叠的页，必须检查底部空白；超标则执行垂直拉伸填充；模块数≤2且字数<200字时按"内容量不足直接重构"处理
