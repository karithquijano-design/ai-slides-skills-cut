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
- 此规则替代上述行数要求中的行数/字数限制（Pipeline不按常规行数判定）

### 解释文字格式规则

- 解释文字每行不超过30个字（超长句必须拆分）
- 段落不宜过长，最好不超过一行，可拆分为多个短句
- ≤3模块：每模块解释文字不超过5句
- 4+模块：每模块解释文字不超过3句
- 模块内数字无最大位数限制（大数字正常展示）

### 无左侧栏2模块页面规则（P1级强制）

无左侧栏（grid双栏或flex并排）的2模块页面（如 Text-Heavy、Highlight Box、Comparison Dual 等）必须遵守：

- 描述/列表字号 ≥ `--body-l1`（1.40cqw）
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
- 描述性文字字号标准为 `--body-l1`（1.40cqw），注释同字号。**严禁使用 `--subtitle-size` 作为描述字号**（`--subtitle-size` 仅用于模块标题或大号强调）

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

---

## 多模块页面缩减规则（P1级强制规则）

**当单个页面内的独立模块数量（不计标题和钩子句）超过 4 个时，模块内容及字号可以缩减至 3-5 行/模块。**

| 模块数量 | 每模块行数 | 每模块最少字数 | 解释句数 | 字号策略 |
|---------|-----------|--------------|---------|---------|
| 1 个模块 | ≥8 行 | ≥120 字 | ≤5 句 | 模块标题 `--h2-size`，描述/注释 `--body-l1` |
| 2 个模块（+左侧栏） | 3-5 行 | ≥60 字 | ≤5 句 | 模块标题 `--h2-size`，描述/注释 `--body-l1` |
| 3 个模块（+左侧栏） | ≥5 行 | ≥80 字 | ≤5 句 | 模块标题 `--h2-size`，描述/注释 `--body-l1` |
| 4+ 个模块 | 3-5 行 | ≥50 字 | ≤3 句 | 模块标题 `--h2-size`，描述/注释 `--body-l1` |

### 缩减规则细节

- 模块数量计算：页面内独立的内容卡片、竖线框、指标卡、步骤框等，每个算 1 个模块
- 不计入模块的：页面标题、钩子句、图例区、底部补充块
- 4+ 模块时，模块描述文字可使用 `font-size:var(--body-l1)` 替代升级字号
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
