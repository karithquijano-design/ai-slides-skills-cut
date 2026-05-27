# 版式细节规则

> 本文档为 SKILL.md Phase 3 的扩展参考。包含底板样式、通用微调、模块行数格式、线条填充、竖线对齐、多模块缩减等 P0-P1 级强制规则。

---

## 底板样式规范（P0级强制规则）

不同页面类型使用固定的底板样式，确保整体视觉节奏清晰：

| 页面类型 | 底板样式 | 布局 | 说明 |
|---------|---------|------|------|
| 封面页(右绿版式) | 左白右绿 | `grid-template-columns:7fr 4fr;grid-row:1/-1;height:100%;overflow:hidden` | 左侧白色区放标题，右侧品牌绿(#00A758)放关键词/要点。不可设 padding:0，右侧绿色块使用负边距接顶接底。**封面页与结尾页的绿色色块宽度必须一致（均使用 7fr 4fr，4fr 为绿色块宽），禁止封面用 7fr 4fr 而结尾用 6fr 5fr 或其他比例** |
| 章节分隔页(纯白) | 纯白底板 | `slide-header` 居中，`grid-row:1/-1;height:100%;padding:0;overflow:hidden;margin:auto` | 品牌绿色标题 + brand-rule + 副标题，纯白底无装饰，无绿色块 |
| 章节分隔页(左右版式) | 左白右绿 | `grid-template-columns:7fr 4fr;grid-row:1/-1;height:100%;overflow:hidden` | 左侧文字区，右侧品牌绿色块。不可设 padding:0，右侧绿色块使用负边距接顶接底 |
| 结尾页(右绿版式) | 左白右绿 | `grid-template-columns:7fr 4fr;grid-row:1/-1;height:100%;overflow:hidden` | 左侧白色区放感谢语，右侧品牌绿放核心价值总结。不可设 padding:0。**封面页与结尾页的绿色色块宽度必须一致（均使用 7fr 4fr），禁止使用不同比例** |
| 内容页 | 纯白底板 | 标准 slide-body 布局 | — |

### 绿色色块实现规范

- 右侧绿色色块使用负边距突破 slide padding：`margin-top:calc(-1 * var(--slide-padding));margin-right:calc(-1 * var(--slide-padding));margin-bottom:calc(-1 * var(--footer-height))`
- 绿色色块内文字白色（`#ffffff`），行距 1.5，字体大小根据层级使用 `--small-size` / `--h3-size` / `--body-l1`
- 绿色色块内必须包含可阅读文字（关键词列表/核心价值），不得为空色块

---

## 通用版式微调规则

以下规则适用于所有内容页，确保视觉层级分明、节奏舒适：

### 0. 目录页禁止竖线样式（P0级强制）

目录页**禁止**使用 `border-left` 竖线双栏布局。原因：竖线样式与目录页的导航定位功能冲突，视觉噪音过大，降低扫读效率。目录页统一使用 Feature Grid 卡片式布局。

**Feature Grid 目录卡片实现细节**：
- 每项为圆角浅底卡片（`border-radius: var(--corner-radius)`），无任何 `border-left` 装饰
- 卡片左侧放置圆形编号图标（直径约 3cqw），绿蓝交替：
  - 奇数位（1,3）：`background: var(--brand-green-soft)` + `color: var(--brand-green-dark)`
  - 偶数位（2,4）：`background: var(--accent-navy-soft)` + `color: var(--accent-navy-dark)`
- 卡片背景奇偶交替：绿底（`var(--brand-green-ultra)`）和蓝底（`var(--accent-navy-ultra)`）
- 卡片内容：图标 + 标题（`--h3-size`）+ 描述（`--body-size`）

### 0.5 六模块禁止一排布局（P0级强制）

6个模块的内容页**禁止**使用单排横排布局（`grid-template-columns:repeat(6,1fr)`），必须采用 **2×3**（`repeat(3,1fr)` 两行）或 **3×2**（`1fr 1fr` 三行）网格布局。唯一例外：图表页（Chart Bar/H-Bar/Donut）的6组数据可视需要横排。

### 0.6 横线布局多行对齐规则（P0级强制）

使用 `border-top`（顶线/横线）装饰的多行模块布局，**禁止两行均使用横线但不对齐**的情况（如上行3列横线+下行2列横线，宽窄不一导致横线错位）。

**正确做法**（二选一）：
- **上行横线 + 下行卡片**：上行使用 `border-top` 顶线模块，下行使用 Feature Grid 卡片（无边框顶线，仅有 `background` + `border-radius`），两种样式视觉层次分明
- **上行卡片 + 下行横线**：上行使用卡片式模块，下行使用 `border-top` 顶线模块

**禁止**：两行均为 `border-top` 顶线模块但列数不同或宽窄不一致的情况。

### 0.7 禁止横线竖线同页混用（P1级强制）

同一页面内**禁止**同时出现 `border-top` 顶线模块和 `border-left` 竖线模块装饰。两种线装饰在视觉上冲突，导致页面杂乱。

**正确做法**：将其中一种模块样式改为纯背景卡片（仅有 `background` + `border-radius`，无边框线装饰），确保全页仅使用一种线装饰。

**示例**：
- 上行 Metric Row（短装饰线）+ 下行原竖线模块 → 下行改为纯背景卡片（去掉 border-left）
- 上行原竖线模块 + 下行 border-top 卡片 → 上行改为纯背景卡片

**替代方案色值**：
- 绿色系：`background: var(--brand-green-ultra); border-radius: var(--corner-radius)`
- 蓝色系：`background: var(--accent-navy-ultra); border-radius: var(--corner-radius)`

### 0.8 横线双行对齐规则（P1级强制）

同一页面出现上下两行横线装饰模块（border-top）时，两行必须对齐（相同模块数）。

**不对齐时的强制替换方案**：
- 当上方N个模块 + 下方M个模块（N≠M）且均有 border-top 横线时，必须将其中一行改为**卡片样式**（去掉 border-top，仅保留 `background` + `border-radius`）
- **推荐**：上方横线 + 下方卡片，或上方卡片 + 下方横线，不可两行均为横线但不对齐

### 0.9 ≥3模块禁止单行排布（P1级强制）

内容模块≥3时禁止排为单行，必须分≥2行排布：
- 3模块：品字型（上2下1）或 3竖排+左侧栏
- 4模块：2×2 网格（禁止 `repeat(4,1fr)`）
- 5模块：Split Layout（1+4/2+3/左大右4）
- 6模块：2×3 或 3×2 网格

_例外_：Feature Grid 3横排、Chart Bar/Donut/H-Bar 可维持单行。

### 0.10 内容溢出禁止单列（P1级强制）

单列排布时，若文字总高超过容器可用高度90%（内容即将溢出或已溢出一行），必须切换为多列布局释放垂直空间：
- 竖排模块 → 改为 2列网格（每列纵向堆叠）
- 长列表 → 均分2栏或3栏
- 长段落描述 → 合并精简或缩短行距

### 0.11 单行模块垂直定位规则（P1级强制）

当 `.slide-body` 的子元素只有1个网格行（grid）或1个 flex 行时，**禁止默认居中**。

**核心原则**：优先填满 > 拉伸容器 > 居中（最后手段）

**判断流程（按序执行）**：

1. **计算填充率**：内容总高度（模块高 + gap + 钩子句） / slide-body 可用高度（≈69cqh）
2. **填充率 ≥ 55%** → 保持顶部自然排列（`align-content:start`，浏览器默认值），无需任何居中
3. **填充率 35%-55%** → 先用 `flex:1` 拉伸模块容器（`align-items:stretch`），模块内部 `justify-content:center` 使文字居中——拉伸的是容器而非整行
4. **填充率 < 35%** → 补充底部填充物（色块+文字）使填充率 ≥ 55%，仍不足时检查是否拆页或合并内容
5. **仅当以上手段均不适用**（如纯封面/章节分隔/结尾页）→ 才可使用 `align-content:center`/`align-items:center`

**数据展示页特别约束**：Metric Row / Progress Track / Icon Dashboard 等数据展示页**禁止使用居中**（P0级）。数据少时用底部双栏总结条 + 趋势块填充，不得以居中虚增空白。

**实施速查**：

| 场景 | 填充率判定 | 策略 |
|------|-----------|------|
| 目录页 2x2（6卡） | 通常 ≥ 55% | 自然顶对齐，不居中 |
| 目录页 3横格（3卡） | 通常 35-55% | `flex:1` 拉伸容器，模块内居中 |
| 时间线（含钩子句） | 通常 35-55% | 时间线容器 `flex:1;display:flex;align-items:center` |
| 单行 KPI Hero（4卡） | 通常 ≥ 55% | 自然顶对齐 |
| 单行 Metric Row（4指标） | 通常 < 35% | **禁止居中**，必须加底部填充物 |
| Icon Dashboard（6项） | 通常 ≥ 55% | 自然顶对齐 |
| Progress Track（5条） | 通常 ≥ 55% | 自然顶对齐 |

**旧版规则（已废弃，仅供对照）**：~~单行模块必须 `align-content:center`~~→ 已改为上述按填充率分级策略。旧版强制居中规则导致内容悬浮、底部大量空白，视觉效果空洞。

### 0.12 内容溢出预制测算规则（P0级强制）

**生成前必须执行**内容高度估算，防止生成后内容溢出。测算方法：逐模块累加字高 + 行距 + 行数 + padding，与可用纵向空间对比。

#### 可用高度估算

以1280×720（16:9）画布为参考系：

| 项目 | 值（cqh） | 说明 |
|------|----------|------|
| slide 总高 | 100cqh | 16:9 容器 |
| 标题 header 高 | ≈12cqh | 含 tag + 标题 + 与 body 间距 |
| footer 高 | 7cqh | `--footer-height` |
| padding-top + padding-bottom | ≈11cqh | 当 `--slide-padding: 5cqw` 时 |
| row-gap | ≈1.1cqh | `--header-body-gap: 2cqw` |
| **body 可用高度** | **≈ 69cqh** | 100 − 12 − 7 − 11 − 1.1 ≈ 69 |

实际可用高度约 **69cqh**（约500px 在 1280×720 下）。

#### 内容高度估算

对于每个模块，计算：**字高 × line-height × 行数 + padding（上下）**。

估算公式：`字高(cqw) × 比例系数 × line-height × 估算行数 + padding × 2`

**每行字符数速查表**（容器宽度参考，精确值需按实际容器宽度计算）：

| 字号（cqw） | 像素值 @1280px | 每行字符数（中英文混排） |
|------------|---------------|----------------------|
| 1.65 (body-desc) | ≈21px | ≈35-40字 |
| 1.4 (body-l1) | ≈18px | ≈42-48字 |
| 2.15 (h3-size) | ≈28px | ≈25-30字 |
| 2.0 (subtitle-size) | ≈26px | ≈28-33字 |
| 1.75 (body-size) | ≈22px | ≈32-38字 |

**估算行数** = ceil(总字符数 / 每行字符数)

#### 对比判断

| 比值 | 判断 | 操作 |
|------|------|------|
| 内容高 < 85% 可用高 | ✓ 正常 | 继续 |
| 85% ≤ 内容高 < 100% | ⚠️ 接近上限 | 缩减描述或收紧行距 |
| 内容高 ≥ 100% 可用高 | ❌ 溢出 | 必须：缩减内容/精简描述/切换版式/拆页 |

#### flex/grid 溢出兜底（P0级强制）

任何使用 `flex:1` 或 `grid` 且内容可能较多的容器，必须在关键节点加 `min-height:0`，否则 flex/grid 子项默认 `min-height:auto` 导致无法收缩溢出：

- 3fr:8fr grid 容器：`flex:1;min-height:0;`
- 右栏 flex 容器（内容多模块）：`display:flex;flex-direction:column;min-height:0;`
- 右栏每个 flex 子项：`flex-shrink:1;min-height:0;`
- `.slide-body` 本身已有 `min-height:0`（CSS 基础），不需重复

**典型溢出场景**：3模块左绿侧边栏 + 右栏3个竖线模块+长描述 → 最易溢出，必须加 `min-height:0` 链。

### 0. header-body间距控制（P1级）

- `.slide` 使用 `grid-template-rows: auto 1fr auto` 时，`row-gap` 必须设为 `var(--content-gap)`（约 2cqw），**禁止使用 `var(--section-gap)`（约 4cqw）**，否则标题与正文之间出现大段空白
- 具体实施：`.slide` CSS 的 `row-gap` 引用 `var(--header-body-gap)`（= `var(--content-gap)`），不要直接写 `var(--section-gap)`
- 示例：`.slide { display: grid; grid-template-rows: auto 1fr auto; row-gap: var(--header-body-gap); ... }`
- 四风格密度异常规则：若非 content-gap 不足以区分层级，最多用到 `clamp(0.5rem, 1.5cqw, 1.5rem)`

### 0.5 钩子句与正文内容间距控制（P1级）

- `.slide-body` 的 `gap` 必须设为 `var(--element-gap)`（约1cqw），**禁止使用 `var(--content-gap)`（约2cqw）**，否则钩子句与后续内容块之间间距过大
- 钩子句 `<p>` 必须添加 `.hook-sentence` CSS 类，该类设置 `margin-bottom: calc(var(--element-gap) * 0.5)`（约0.5cqw）
- 效果：钩子句→正文的最终间距 = `max(slide-body gap, hook-sentence margin-bottom)` ≈1cqw，比原先减半
- CSS实现：
  ```css
  .slide-body { gap: var(--element-gap); }
  .hook-sentence { margin-bottom: calc(var(--element-gap) * 0.5); }
  .hook-sentence + * { margin-top: 0; }
  ```
- 所有包含 `从...到...` 钩子句的 slide-body 内的 `<p>` 标签，必须添加 `class="reveal hook-sentence"`
- **严禁**在 `.slide-body` 上使用内联 `style="gap: var(--content-gap)"` 覆盖上述规则

### 1. 色块对侧文字垂直居中

当页面一侧有色块（浅绿侧边块/深绿分隔块），另一侧的文字内容必须 `justify-content:center` 垂直居中，使文字的垂直中轴与色块的垂直中轴对齐。严禁文字顶部对齐后留出大片底部空白。

### 2. brand-rule水平居中强制

任何包含 `.brand-rule` 的 `flex-direction:column` 容器，必须同时声明 `align-items:center`。brand-rule为 `inline-flex`，仅靠 `justify-content:center` 只能垂直居中，无法水平居中——遗漏 `align-items:center` 会导致绿条+灰尾装饰线整体偏左，视觉失衡。

### 3. 双栏内容密度均衡

左右双栏布局时，两栏内容量（要点数/段落数）差异不得超过20%。若一侧内容明显偏少（导致悬空留白），应①补充callout块 ②调整段落长度 ③改用竖向堆叠版式（Highlight Box/Pipeline）。差异超20%的页面必须重构。

### 4. 多排模块行间距增大+末行贴近底部

同一页面出现≥2排模块时，必须遵守——

- **排间距 > 同行内模块间距**：`row-gap: var(--section-gap); column-gap: var(--content-gap);`，禁止行列间距相同
- **末行贴近页面底部**：多排模块的容器使用 `display:flex; flex-direction:column; justify-content:space-between`，使最后一行内容自动贴近页面底部。禁止末行与页面底边之间留出大面积空白

### 5. 竖线对齐+等长+行间颜色交替

模块使用 `border-left` 竖线时，必须遵守以下子规则——

- **对齐与等长**：同一行内所有模块的竖线必须严格左对齐（相同 `border-left-width` + 相同 `padding-left`），使用 `align-items:stretch` 让同行模块等高，竖线从模块顶部延伸至底部
- **行内统一色**：同一行所有模块竖线使用同一颜色，禁止同行混色
- **行间颜色交替**：奇数行绿、偶数行蓝，详见"绿蓝交替速查表"

### 6. 混合展示方式间距增大

当同一页使用≥2种模块展示方式（如无框文字+竖线框、卡片+绿线分割等），**不同样式区域之间的间距必须使用 `var(--section-gap)`**（而非 `var(--content-gap)`），确保视觉层级分明。

### 7. Timeline横线动态定位

时间线节点横线必须 `top:50%; transform:translateY(-50%)` 穿过圆点中心；圆点尺寸用 `clamp(8px,1cqw,14px)`；slide-body 用 `justify-content:center` 保持垂直居中。

### 8. 竖线模块数量下限（P1级）

同一页内使用 `border-left` 竖线装饰的模块（Highlight Box 框、Two Column 竖线栏、Comparison 竖线对比栏等），单个页面的竖线模块数量**不得少于4个**：

- 竖线模块 < 4个 → 必然导致底部大面积空白或填充困难，必须改用无框装饰方案
- 替代方案：使用纯背景色块（`background: var(--brand-green-ultra)`）替代竖线，或改用 Feature Grid 卡片式布局
- 竖线模块内部必须有 h3 标题 + ≥3 行/≥50 字正文描述（见"模块质量要求"），禁止空竖线框
- 竖线模块自身使用 `flex:1;display:flex;flex-direction:column;justify-content:center;` 使内容垂直居中，避免顶部对齐底部空白
- **扩展至所有模块容器**：除竖线模块外，flex行/列中的非竖线模块、grid单元格内的模块也应加 `flex:1;display:flex;flex-direction:column;justify-content:center;`（纯文字/引用/图表类模块除外）。详见 SKILL.md "模块容器弹性填充规则"

---

## 模块行数与解释格式规则（P0级强制规则，覆盖所有内容页）

### 模块行数要求

| 模块数量 | 每模块行数 | 每模块解释句数上限 | 每模块最少字数 | 模块内行距(line-height) |
|---------|-----------|-----------------|-------------|----------------------|
| 1 个模块 | ≥8 行 | ≤5 句 | ≥120 字 | 1.85（宽松） |
| 2 个模块（+左侧栏） | 3-5 行 | ≤5 句 | ≥60 字 | 1.85（宽松） |
| 3 个模块（+左侧栏） | ≥5 行 | ≤5 句 | ≥80 字 | 1.7（标准） |
| 4+ 个模块 | 3-5 行 | ≤3 句 | ≥50 字 | 1.6（紧凑） |

### Pipeline步卡专属字号规则

Pipeline 步卡因天然结构（编号tag + 步名 + 1行描述）无法达到常规行数要求，适用独立规则：

- 步卡标题字号 ≥ `--subtitle-size`（2.0cqw），描述字号 ≥ `--body-size`（compact下1.25cqw）
- 步卡行距 ≥ 1.6
- 步卡容器必须包含 `flex:1;display:flex;flex-direction:column;justify-content:center;`
- **步卡编号圆圈自适应**：圆圈使用 `min-width/min-height:2.2em`（em相对单位，随字号等比缩放），`border-radius:50%`，`overflow:hidden` 防数字溢出，`font-size:var(--body-size)`。使用 `.step-circle` 类或等效内联样式，绿蓝交替
- 此规则替代上述行数要求中的行数/字数限制（Pipeline不按常规行数判定）

### 解释文字格式规则

- 解释文字每行不超过30个字（超长句必须拆分）
- 段落不宜过长，最好不超过一行，可拆分为多个短句
- ≤3模块：每模块解释文字不超过5句
- 4+模块：每模块解释文字不超过3句
- 模块内数字无最大位数限制（大数字正常展示）

### 无左侧栏2模块页面规则（P1级强制）

无左侧栏（grid双栏或flex并排）的2模块页面（如 Text-Heavy、Highlight Box、Comparison Dual 等）必须遵守：

- 描述/列表字号 ≥ `--body-desc`（1.65cqw）
- 行距 ≥ 2.0（宽松排版提升紧凑密度下的阅读舒适度）
- 每个模块容器必须加 `flex:1;display:flex;flex-direction:column;justify-content:center;` 实现自适应填充与内容垂直居中
- 双列 grid 布局下，两列宽度用 `1fr 1fr`，禁止固定宽度差

### ≤2模块（+左侧栏）的固化规则

- 模块内容（标题+解释+注释）控制在3-5行
- 模块1前面不加竖线装饰（仅模块2起可有竖线）
- 竖向排列出现内容溢出时，强制横向排布

### ≤3模块的填充策略

已达行数要求但不足70%视觉填充率时：

- 使用"垂直拉伸"（flex容器撑满），而非继续加文字
- 模块内的 `<p>` 使用 `flex:1;display:flex;align-items:center;` 纵向拉伸

### 所有模块的通用固化规则

- 禁止将短标签（"灵活高效"、"集成便捷"等4字短语）作为完整描述
- 每个模块的第一个 `<p>` 必须是完整句，不得以项目符号/图标开头
- 描述性文字字号标准为 `--body-desc`（1.65cqw），注释为 `--body-l1`（1.40cqw）。**严禁使用 `--subtitle-size` 作为描述字号**（`--subtitle-size` 仅用于模块标题或大号强调）

---

## 线条布局浅色填充规则（P1级强制规则）

**使用 `border-left` 或 `border-top` 装饰的布局容器，其主容器必须添加对应颜色的浅色背景填充。**

| 线条类型 | 填充方案 | CSS |
|---------|---------|-----|
| `border-left` 竖线（品牌绿） | 极浅绿底 | `background: var(--brand-green-ultra); border-radius: 0 var(--corner-radius) var(--corner-radius) 0;` |
| `border-left` 竖线（辅助蓝） | 极浅蓝底 | `background: var(--accent-navy-ultra); border-radius: 0 var(--corner-radius) var(--corner-radius) 0;` |
| `border-top` 顶线（品牌绿） | 极浅绿底 | `background: var(--brand-green-ultra); border-radius: var(--corner-radius);` |
| `border-top` 顶线（辅助蓝） | 极浅蓝底 | `background: var(--accent-navy-ultra); border-radius: var(--corner-radius);` |

### 实施范围

必须对所有线装饰布局应用，包括但不限于：

- Metric Row 的每个指标列（顶线 + 浅底填充）
- Highlight Box 的每个框（竖线 + 浅底填充）
- Text-Heavy 双栏竖线模块的每个竖线容器
- Pipeline 流程卡的边框/背景
- Summary Closing 的顶线总结卡
- 竖线双栏（Two Column）的每个竖线文字列

### 禁止实施场景

- 纯白色卡片的 `border-left` 作为数据密度高时的最小装饰（`data-content-amount="dense"` 时豁免）
- 模块偶数位交替背景色（`≤3模块竖向排版+侧面绿色块` 规则的奇透偶浅绿已覆盖，不重复添加）
- Feature Grid 卡片已有 `--bg-secondary` 边框背景，不额外添加

### 色值明细

- `--brand-green-ultra: rgba(0,167,88,0.06)` — 极浅绿，用于品牌绿线的填充
- `--accent-navy-ultra: rgba(2,64,151,0.06)` — 极浅蓝，用于辅助蓝线的填充
- 禁止使用高透明度（opacity < 0.05 不可见，> 0.15 喧宾夺主）

---

## 竖线装饰对齐与文字规则（P1级强制规则）

**使用 `border-left` 竖线装饰的布局容器，同一行/同一列内的所有竖线必须严格保持对齐。**

| 对齐维度 | 强制规则 | CSS 实施 |
|---------|---------|---------|
| **水平位置** | 同一列内所有模块的 `border-left` 竖线必须位于相同的水平起始位置 | 相同 `border-left-width`（统一 2px 或 3px）+ 相同 `padding-left` 值 |
| **垂直位置** | 同一行内所有模块的竖线必须从模块顶部延伸至底部 | 容器使用 `align-items:stretch`（flex）或隐式等高（grid），使模块等高 |
| **行间对齐** | 跨行的竖线容器，各行之间的竖线水平位置必须一致 | 使用 `grid` 布局统一列宽，避免 flex + wrap 导致竖线错位 |
| **文字对齐** | 竖线右边的文字必须靠左对齐 | `text-align: left`，禁止 `text-align: center` |

### 实施方式

- 同一页面内，同类竖线容器的 `border-left-width` 必须统一（不能有的 2px 有的 3px）
- 同一页面内，同类竖线容器的 `padding-left` 必须统一（不能有的 1rem 有的 1.2rem）
- 竖线容器使用相同的 `border-radius` 值（竖线风格的统一为 `0 var(--corner-radius) var(--corner-radius) 0`）
- **不同行/不同列的竖线容器**可混用不同装饰样式（如一行用竖线、另一行用浅底填充无竖线），但**同一行内**的所有竖线必须对齐

### 混合样式规则

一个页面可以混合使用竖线装饰和其他样式（如纯浅底填充、卡组顶线的替代样式），但：

- 竖线装饰的容器必须保持对齐（遵守上述对齐规则）
- 非竖线容器不需要与竖线容器对齐
- 混合样式适用于页面底部补充块、标题区域装饰等

### 9. 竖线双栏页容量公式（P0级强制规则）

**竖线双栏页（Two Column / Text-Heavy 的 border-left 竖线版）的内容容量公式**：

```
每列内容量 = items × description_lines ≤ 4
```

其中 `items` 为该列中的竖线模块数，`description_lines` 为每个模块的描述行数（以15中文字符/行为基准）。

**判定规则**：
- items × description_lines ≤ 4 → 安全（使用正常参数）
- items × description_lines = 5-6 → 需用紧凑参数（description 降为 `--body-l1`，行距1.5，padding收窄28%）
- items × description_lines ≥ 7 → 必须缩短描述文字至 ≤15字/条，否则改用其他版式

**示例**：
- 每列2个模块 × 各2行描述 = 4 ✓ 安全
- 每列2个模块 × 各3行描述 = 6 ⚠ 需紧凑参数
- 每列3个模块 × 各2行描述 = 6 ⚠ 需紧凑参数
- 每列2个模块 × 各4行描述 = 8 ✗ 必须缩短或换版式

**容量超标处理方案**（优先级从高到低）：
1. 缩短各模块描述文字至 ≤15字（1行），使乘积 ≤4
2. 应用紧凑参数（description 降为 `--body-l1`，行距1.5，padding收窄28%）
3. 将竖线双栏改为 Feature Grid 无边框卡片式
4. 拆分为2页

---

## 多模块页面缩减规则（P1级强制规则）

**当单个页面内的独立模块数量（不计标题和钩子句）超过 4 个时，模块内容及字号可以缩减至 3-5 行/模块。**

| 模块数量 | 每模块行数 | 每模块最少字数 | 解释句数 | 字号策略 |
|---------|-----------|--------------|---------|---------|
| 1 个模块 | ≥8 行 | ≥120 字 | ≤5 句 | 模块标题 `--h2-size`，描述 `--body-desc`，注释 `--body-l1` |
| 2 个模块（+左侧栏） | 3-5 行 | ≥60 字 | ≤5 句 | 模块标题 `--h2-size`，描述 `--body-desc`，注释 `--body-l1` |
| 3 个模块（+左侧栏） | ≥5 行 | ≥80 字 | ≤5 句 | 模块标题 `--h2-size`，描述 `--body-desc`，注释 `--body-l1` |
| 4+ 个模块 | 3-5 行 | ≥50 字 | ≤3 句 | 模块标题 `--h2-size`，描述 `--body-desc`，注释 `--body-l1` |

### 缩减规则细节

- 模块数量计算：页面内独立的内容卡片、竖线框、指标卡、步骤框等，每个算 1 个模块
- 不计入模块的：页面标题、钩子句、图例区、底部补充块
- 4+ 模块时，模块描述文字可使用 `font-size:var(--body-desc)` 替代升级字号
- 4+ 模块时，模块内部间距可缩减至 `gap:clamp(0.1rem,0.2cqw,0.3rem)`
- 模块数目超过 4 个时优先使用 grid 多列布局（2 列或 3 列），减少单列堆叠高度

### 非缩减场景

- Big Quote 呼吸页、Section Divider 章节页、Closing 结尾页不适用此规则（这些页面的"模块"定义不同）
- 表格行不计入模块数量
- 底部补充块不计入

---

## 上下混合模块间距规则（P1级强制规则）

**同一页面内两种不同模块样式上下分布时，不同种类模块之间的间距必须设为 `var(--content-gap)`（≈2cqw），替代默认的 `var(--element-gap)`（≈1cqw）。**

### 实施方式

在下方模块的容器上添加 `style="margin-top: var(--content-gap)"`，覆盖 `.slide-body` 默认的 `gap: var(--element-gap)`。

### 适用场景

| 上方模块 | 下方模块 | 间距值 |
|---------|---------|-------|
| Metric Row（短装饰线指标卡） | 纯背景卡片 | `margin-top: var(--content-gap)` |
| 数据表格（data-table） | Pipeline 步卡 | `margin-top: var(--content-gap)` |
| Metric 指标行（短装饰线） | Highlight 卡片 | `margin-top: var(--content-gap)` |

### 判断标准

两种模块满足以下任一条件即为"不同种类"：
- 一种使用 `border-top` 装饰，另一种无边框（仅 `background`）
- 一种是表格/图表，另一种是文字卡片/步卡
- 一种带边框，另一种纯背景

> **例外**：Feature Grid 卡片网格之间、同排 Metric Row 卡片之间属于同种模块，不适用此规则。

---

## 空白治理快速流程（优先执行）

当页面看起来"空"时，必须按以下顺序处理（不可跳步）：

1. **先判定是否不合格**：
   - 下方空白 > 1/3 或右侧空白 > 1/3
   - 任一方向空白 > 40%
2. **先调排版参数，不先拆页**：
   - 正文 `line-height` 每次 +0.1（上限 2.0）
   - 非章节分隔页优先从 `relaxed` 调为 `normal`，必要时 `compact`
3. **垂直拉伸填充（优先于加内容）**：
   - 底部空白 > 1/4 时，检查是否可做垂直拉伸——
   - **容器级拉伸**：给模块的外层容器加 `display:flex;flex-direction:column;flex:1;` 或 `justify-content:space-between`，让模块组撑满 `.slide-body` 的 `1fr` 高度
   - **模块内拉伸**：每个模块内的描述段 `<p>` 加 `flex:1` + `display:flex;align-items:center`，让文字块占满模块垂直空间
   - **2模块纵向变体**：Highlight Box 仅2框时，容器改用 `display:flex;flex-direction:column;flex:1;`，每框加 `flex:1;display:flex;flex-direction:column;justify-content:center;` 平分垂直空间
   - **2模块横向变体**：并排2模块时，容器加 `display:flex;flex:1;`，每模块加 `flex:1;display:flex;flex-direction:column;justify-content:center;` 等分水平空间 + 垂直撑满
   - **Feature Grid/卡片页**：卡片数<4时，每张卡片内的描述段必须加 `flex:1;display:flex;align-items:center;`，使单行文字在卡片内垂直居中填充
4. **内容量不足直接重构（NON-NEGOTIABLE）**：
   - 内容页模块数≤2 且 总字数 < 200字 → 跳过柔性修复，直接重构版式（拉伸/补内容对内容量太少无效）
   - 重构方案优先级：
     ① 合并到相邻页（两页同主题时合并为1页）
     ② 加第3个完整模块（带 h3 标题 + p 描述段，必须与被补页面主题相关）
     ③ 切换为竖线双栏+左绿侧边块布局（3fr:8fr）
5. **再补"有文字"的填充内容**：
   - 补**带标题+描述的完整模块**：Highlight Box ≤2框时，强制补1个配套模块凑成3框
   - 填充物标准：必须满足以下之一——
     - **数据型callout**：包含1-2个关键数字/指标
     - **引用型总结**：从已有2框内容中提炼的共同结论
     - **增值说明**：该主题下未被前2框覆盖的第三维度信息
   - 格式：与标准 Highlight Box 框一致（h3 标题 + p 描述段），禁止纯色块或单句短文字
6. **仍不达标再重构**：
   - 改为双栏/竖排结构，或与相邻页合并

> 只加色块不加文字 = 无效修复。

---

## 侧边块溢出优化规则

**主动触发器**：当模块描述文字 ≥30字 时，**必须**在生成代码时直接应用以下降级参数，无需等待内容溢出。此规则防止参考代码默认 padding/gap 值偏大导致长文本内容截断。

当右栏模块内容溢出时（或触发主动触发器时），按以下顺序降级字号与间距：

- **模块标题** → `font-size:var(--body-size)`（从 h3-size 降1.5级），`line-height:1.5`
- **模块描述** → `font-size:var(--body-desc)`（从 body-size 降1级），`line-height:1.5`
- **侧边栏标题** → `font-size:var(--body-size)`（从 h3-size 降1.5级）
- **侧边栏列表** → `font-size:var(--body-l2)`（从 body-l1 降1级）
- **模块内距** → 收窄28%：`padding:clamp(0.5rem,0.8cqw,1rem) clamp(0.7rem,1.2cqw,1.4rem)`
- **模块内 gap** → 标题与描述间距 `clamp(0.1rem,0.2cqw,0.3rem)`

---

## 章节分隔页色块填充规则

章节分隔页（Section Divider）虽不适用"≤3模块竖向排版"规则，但**必须遵守绿色色块填充规则**：

### 色块位置自适应判断（关键规则）

1. **判断左侧文字区域宽度**：
   - 左侧文字版（标题+描述）宽度 < PPT宽度的50% → **色块放下方**（上下布局）
   - 左侧文字版宽度 ≥ PPT宽度的50% → **色块放右侧**（左右布局）

2. **左右布局（色块在右侧）**：
   - 采用左右两栏布局（比例 7fr 4fr 或 8fr 3fr）
   - **前置条件**：本布局仅适用于 slide 有标准 padding（`var(--slide-padding)`）时。若 slide 已设 `padding:0`，则必须改用纯白居中版式（无绿色块），或移除 slide 的 `padding:0`、改用标准 padding + 负边距方案
   - **内部容器必须跨满 slide 全高**：`.slide` 的 CSS grid 为 `auto 1fr auto`（三行），章节分隔页的唯一子容器默认只占第一行——必须加 `grid-row:1/-1; height:100%` 强制跨满三行，否则负边距无法接底
   - **右侧色块必须从页面顶部边缘延伸到底部边缘**：由于 `.slide` 自带 `padding`，仅靠 `height: 100%` 无法填满色块上下空白——必须使用**负边距突破 slide padding**。`margin-bottom` 与 `.slide` 的 `padding-bottom`（即 `var(--footer-height)`）一致：
     ```
     margin-top: calc(-1 * var(--slide-padding));
     margin-right: calc(-1 * var(--slide-padding));
     margin-bottom: calc(-1 * var(--footer-height));
     ```
   - 禁止右侧色块只占一小块高度（如只占50%高度=违规）
   - 右侧色块样式：`background: var(--brand-green); margin-top: calc(-1 * var(--slide-padding)); margin-right: calc(-1 * var(--slide-padding)); margin-bottom: calc(-1 * var(--footer-height)); padding: clamp(1.5rem, 3cqw, 3rem); display: flex; flex-direction: column; justify-content: center;`
   - **必须使用品牌绿色（#00A758）**，不得使用浅绿（var(--brand-green-soft)）
   - **色块内文字行距**：固定为 `line-height: 1.5`
   - **左栏文字必须垂直+水平居中**：左栏 `justify-content:center; align-items:center`，使文字视觉重心与右侧色块的垂直中轴对齐，brand-rule水平居中。严禁使用 `justify-content:flex-start` 或 `align-items:flex-start`

3. **上下布局（色块在下方）**：
   - 采用上下两栏布局（上方标题区 + 下方色块区）
   - 下方色块全宽填充：`grid-template-rows: auto 1fr` 或 `flex: 1`
   - 下方色块样式：`background: var(--brand-green); padding: clamp(1.5rem, 3cqw, 3rem); width: 100%;`
   - **必须使用品牌绿色（#00A758）**

4. **色块内容**：可包含章节要点预览（3-4条）、核心数据、引用金句、或章节关键词标签云
5. **色块内必须有文字**：不得为空色块（空色块=空白）

**HTML骨架**详见 [layouts.md](layouts.md) Layout 2。关键要点：
- 左右布局：内部 grid 容器必须加 `grid-row:1/-1; height:100%`（跨满 slide 三行），否则负边距无法接底
- 左栏 `justify-content:center` 垂直居中，右栏绿色块负边距接顶接底
- 上下布局：内部 flex 容器加 `grid-row:1/-1`，下方色块 `flex:1` 全宽填充
