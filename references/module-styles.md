# 七种新模块样式与场景触发器

> 本文档为 SKILL.md Phase 3 的扩展参考。定义除原有12种版式外的7种新模块样式（Layout 13-22），以及内容类型→版式的自动触发规则。

---

## 七种新模块样式

除原有12种版式外，还有7种新模块样式（Layout 13-22），其中 Layout 13-16 已有骨架，Layout 17-22 为新增图表/关系/分割/对比样式，共计22种版式变体。

### 1. Highlight Box（高亮框）

`border-left:3px` + 极浅底色的信息强调框，绿蓝双版——

- 绿色版：`border-left: 3px solid var(--brand-green); background: var(--brand-green-ultra);` → 用于客户/产品类信息
- 蓝色版：`border-left: 3px solid var(--accent-navy); background: var(--accent-navy-ultra);` → 用于数据/合规/监管类信息
- 内部文字：绿色版 `color: var(--brand-green-dark); font-weight: 500`，蓝色版 `color: var(--accent-navy-dark); font-weight: 500`
- 圆角：右侧两角 `border-radius: 0 var(--corner-radius) var(--corner-radius) 0`

### 2. Metric Row（无框大数字横排）

比 KPI Hero 更轻量的数字展示——

- 浅底色通铺（奇数位 `background: var(--brand-green-ultra)`，偶数位 `background: var(--accent-navy-ultra)`），卡片内无色块隔断
- 顶部**短装饰线**（`width: clamp(130px, 15cqw, 240px); height: 2px`），绿蓝交替
- 短线长度匹配该卡片内最长文字行宽度
- 数字颜色跟随色线：奇数 `color: var(--brand-green)`，偶数 `color: var(--accent-navy)`
- 数字字号：`font-size: clamp(1.2rem, 2.3cqw, 2.7rem); font-weight: 800`
- 布局：3列用 `repeat(3,1fr)`，4列**必须**用 `repeat(2,1fr)`（2×2），禁止 `repeat(4,1fr)` 单排横排
- **禁止 border-top 全宽横线**，禁止纯文字一行到底
- **底部填充物标配（P0级强制）**：指标网格下方必须追加2栏深色总结条，使总字数≥120字
  - 左栏 `background:var(--brand-green)`，标签（`--body-desc`，白色，600 weight）+ 数据值（`--body-l1`，白色，85% opacity）
  - 右栏 `background:var(--accent-navy)`，内容格式同上
  - 标签示例："覆盖规模" / "运营效能"，数据值示例："3大业务域 · 500+用户 · 95%自动化率"
  - 布局：`display:flex;gap:clamp(0.8rem,1.5cqw,1.8rem)`，每栏 `flex:1;display:flex;align-items:center;gap:clamp(0.5rem,0.8cqw,1rem);padding:clamp(0.5rem,0.8cqw,1rem);border-radius:var(--corner-radius)`
  - **禁止浅色底+border-left替代方案**（深色块自带视觉区隔，不需额外线装饰）
  - 当指标网格已占满 slide-body 垂直空间时，填充物移至 slide-body 外部（footer上方）
- **兼容**：单行4指标或双行6-8指标均适用上述填充物，标签内容根据数据特征调整

### 3. Feature Grid（图标+文字卡片）

左图标+右文字的功能展示卡片——

- 图标圆：`width/height: clamp(36px,3.6cqw,52px); border-radius:10px; display:flex; align-items:center; justify-content:center;`
- 图标圆颜色交替：奇数 `background:var(--brand-green-soft); color:var(--brand-green-dark)`，偶数 `background:var(--accent-navy-soft); color:var(--accent-navy-dark)`
- 卡片：`background:var(--bg-secondary); border:1px solid var(--divider); border-radius:var(--corner-radius); padding:clamp(0.9rem,1.6cqw,1.8rem); display:flex; gap:clamp(0.6rem,1cqw,1.2rem); align-items:flex-start;`
- 布局变体（按卡片数量选择）：

| 卡片数量 | grid布局 | 图标尺寸 | 内距调整 | 描述字号 |
|--------|---------|---------|---------|---------|
| 3个 | `repeat(3,1fr)` 横排 | `clamp(36px,3.6cqw,52px)` | 标准 | `var(--body-l1)` |
| 4个 | `1fr 1fr`（2x2） | `clamp(36px,3.6cqw,52px)` | 标准 | `var(--body-l1)` |
| **5个** | **`repeat(5,1fr)` 横排（`data-density="compact"`）** | **`clamp(28px,2.8cqw,40px)`** | **`clamp(0.6rem,1cqw,1.2rem)`** | **`var(--body-l2)`** |
| 6个 | `1fr 1fr`（2x3，`data-density="compact"`）**禁止6横排** | `clamp(32px,3.2cqw,46px)` | `clamp(0.7rem,1.2cqw,1.4rem)` | `var(--body-l2)` |
| 8个 | `1fr 1fr`（2x4，`data-density="compact" data-content-amount="dense"`）| `clamp(28px,2.8cqw,40px)` | `clamp(0.6rem,1cqw,1.2rem)` | `var(--body-l2)` |


**Feature Grid compact强制触发器（NON-NEGOTIABLE）**：生成前必须遍历所有卡片描述，**任一描述 ≥25 个中文字符时，无论卡片数量多少，必须使用 `data-density="compact"` 紧凑参数**：
- 描述字号从 `--body-desc` 降至 `--body-l2`，行距从 `--line-height-body` 收紧至 `--line-height-tight`
- 卡片内距从 `clamp(0.9rem,1.6cqw,1.8rem)` 收窄至 `clamp(0.6rem,1cqw,1.2rem)`
- 图标尺寸从 `clamp(36px,3.6cqw,52px)` 缩小至 `clamp(28px,2.8cqw,38px)`
- 卡片标题从 `--h2-size` 降至 `--h3-size`
- 此规则优先级高于按卡片数量的布局变体表（即5/6/8卡本就紧凑的，描述≥25字时进一步收紧各项参数）

### 4. Chart Bar（纯CSS柱状图）— Layout 17

垂直柱状图，用于3-6组数据对比。**注意：容器不可用 `align-items:flex-end`**（flex-end 使柱列不拉伸 → 子元素 `height:%` 无法解析 → 柱条不可见），必须使用 `align-items:stretch` + flex wrapper 实现底部对齐。

**容器结构：**
```html
<div style="display:flex;gap:clamp(1rem,2cqw,2rem);align-items:stretch;flex:1;">
  <!-- 每条柱 -->
  <div style="flex:1;display:flex;flex-direction:column;align-items:center;">
    <span style="font-size:var(--h3-size);font-weight:700;">数值</span>
    <div style="flex:1;width:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;">
      <div style="width:100%;max-width:clamp(40px,6cqw,80px);height:X%;border-radius:var(--corner-radius) var(--corner-radius) 0 0;"></div>
    </div>
    <span style="font-size:var(--body-size);">标签</span>
  </div>
</div>
```
`flex:1` 的内层容器使 `height:X%` 有确定父高度可正确解析，`justify-content:flex-end` 将柱条推到底部。

**两组对比布局（Before/After 常见场景）：**
```html
<div style="display:grid;grid-template-columns:1fr 1fr;gap:clamp(0.8rem,1.5cqw,1.8rem);flex:1;">
  <!-- 左组 -->
  <div style="display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.6rem);">
    <p style="font-size:var(--h2-size);font-weight:600;">组标题A</p>
    <div style="display:flex;gap:clamp(1rem,2cqw,2rem);align-items:stretch;flex:1;">
      <!-- 柱列同上 -->
    </div>
  </div>
  <!-- 右组 -->
  <div style="display:flex;flex-direction:column;gap:clamp(0.3rem,0.5cqw,0.6rem);">
    <p style="font-size:var(--h2-size);font-weight:600;">组标题B</p>
    <div style="display:flex;gap:clamp(1rem,2cqw,2rem);align-items:stretch;flex:1;">
      <!-- 柱列同上 -->
    </div>
  </div>
</div>
```

**底部趋势色块**（柱状图下方附加说明）：`border-left:3px` + 极浅底色，绿蓝交替。禁止 `border-top` 横线（与模块装饰规则冲突时用竖线版替代）。

**字号层级表：**

| 层级 | 变量 | 用途 | 说明 |
|------|------|------|------|
| 组标题 | `--h2-size` ~ `--h3-size` | 普通审批 / 紧急审批 | 绿蓝交替 |
| 柱顶数值 | `--body-size` ~ `--h3-size` | 72h, 4h, 24h, 2h | `font-weight:700`，颜色跟随柱色 |
| 柱底标签 | `--body-l1` ~ `--body-size` | 优化前 / 优化后 | 优化前用 `--text-tertiary`，优化后用品牌色 |
| 底部说明 | `--body-l2` | 趋势描述文字 | `border-left:3px` 色块内 |

**规则：** 柱体绿蓝交替（奇绿偶蓝），高度用百分比表示数据比例。柱体 `border-radius:var(--corner-radius) var(--corner-radius) 0 0`。优化前柱条加 `opacity:0.3` 降低视觉权重。

### 5. Chart Horizontal Bar（水平条形图）— Layout 18

用于4-6项排名/进度对比——

- 条形绿蓝交替，`width:X%` 表示数据比例
- 行结构：`display:flex; align-items:center; gap:clamp(0.5rem,1cqw,1rem);`
- 标签区固定宽度 `clamp(60px,10cqw,120px)`，条形高度 `clamp(20px,3cqh,36px)`
- 百分比数值右对齐，颜色跟随条形色

### 6. Chart Donut（环形图/饼图）— Layout 19

纯CSS `conic-gradient` 实现，用于3-6段占比展示——

- 色板循环：`--brand-green` → `--accent-navy` → `--brand-green-dark` → `--accent-navy-dark` → `--text-secondary`
- 3段用前3色，4段用前4色，5-6段用全部+复用浅色版
- 环形孔中心显示总计数字
- 图例：色块(16px方) + 标签 + 百分比（`font-weight:600`）
- **特别注意**：conic-gradient 用于扇区颜色分区（纯色块），不是渐变效果。每个扇区是独立纯色，相邻扇区颜色不同——这**不违反**"严禁渐变色"规则

### 7. Node Diagram（节点关系图）— Layout 20

圆形节点+连线，用于组织架构/系统关系——

- 节点圆形使用**自适应尺寸**：`min-width:clamp(...)` + `min-height:clamp(...)` + `aspect-ratio:1`，文字撑开时圆形自动扩大保持正圆
- 中心圆：`min-width:clamp(60px,9cqw,120px);min-height:clamp(60px,9cqw,120px);padding:clamp(0.3rem,0.6cqw,1rem);aspect-ratio:1;border-radius:50%;background:var(--brand-green);color:#fff;`
- 下级圆：`min-width:clamp(44px,5cqw,60px);min-height:clamp(44px,5cqw,60px);padding:clamp(0.35em,0.6cqw,0.8em);aspect-ratio:1;border-radius:50%;`
- 下级圆颜色绿蓝交替：奇数位 `background:var(--accent-navy-soft);border:2px solid var(--accent-navy)`，偶数位 `background:var(--brand-green-soft);border:2px solid var(--brand-green)`
- 连线：SVG `<line>` 或 `<path>`，颜色 `var(--divider)`，宽度1px
- **两种排列变体**：
  - **纵向**（上→下）：外层 `display:flex;flex-direction:column;align-items:center;gap:clamp(0.5rem,1cqw,1rem)`，层间用向下箭头SVG连接（适合3-6层）
  - **横向**（左→右）：外层 `display:flex;flex-direction:row;align-items:center;justify-content:center;gap:clamp(0.5rem,1.2cqw,1.5rem)`，层间用右向箭头SVG连接（适合≤3层）
- 变体：3节点(1+2)、4节点(1+3)、6节点(无中心2x3)
- 节点内文字简短(≤4字为佳)，超过时通过自适应圆自动扩大容纳
- **圆形文字溢出防护（P0）**：圆形节点必须加 `overflow:hidden` 防止文字溢出。文字字号需设上限：中心圆 `font-size:min(var(--h3-size),clamp(1.4rem,1.8cqw,2.4rem))`，下级圆 `font-size:min(var(--body-size),clamp(1.0rem,1.2cqw,1.6rem))`。文字总宽度（字数×字号）不得超过圆有效直径（`min-width - 2×padding`）的 90%

### Split Layout（分割布局）— Layout 21 & Comparison Dual（PART标签版双栏对比）— Layout 22

版式骨架变体，详见 [layouts.md](layouts.md)。Split Layout 填补了5模块排布空白，Comparison Dual 提供比 Comparison 更明确的双栏视觉区分。

---

## 新版式使用场景触发器

当页面内容匹配以下触发条件时，**优先使用新版式**，除非已有同结构超标：

| 内容类型 | 必须使用的版式 | 替代的旧版式 | 触发条件 |
|---------|--------------|------------|----------|
| 4+个数字指标展示 | **Metric Row** | KPI Hero | 页面无图片、纯数字+标签 |
| 3-4个功能特性介绍 | **Feature Grid** | 竖线2列模块 | 内容有图标/编号+短描述 |
| 2-4条要点强调 | **Highlight Box** | 竖线2列模块 | 内容有客户/产品/数据/合规类要点 |
| 对比分析（2项） | **Comparison Dual**(PART标签版) / Highlight Box（绿蓝双版） | Comparison | 对比项≤2个 |
| 核心数据（2-4个） | Metric Row | KPI Hero | 需要强调趋势（同比/环比） |
| **3-6组数据对比** | **Chart Bar** / Chart H-Bar | 文字列表 | 纯数值对比，有量级差异 |
| **3-6段占比/构成** | **Chart Donut** | 文字列表 | 需要展示占比、构成比例 |
| **组织架构/系统关系** | **Node Diagram** | Feature Grid | 有层级关系或连接关系 |
| **5个模块** | **Split Layout**(1+4/2+3) | Feature Grid 5横排 | 有主次层级差异 |

**规则说明**：
- 当竖线2列模块计数已达3页上限时，**必须**使用触发器映射的替代版式
- 当 KPI Hero 计数已达3页上限时，**必须**使用 Metric Row 替代
- 当 Pipeline 计数已达2页上限时，**必须**使用 Timeline / Feature Grid 替代
- ≥8页PPT必须使用≥3种新版式，≥12页PPT必须≥5种新版式都使用
- **5模块页面必须使用 Split Layout（Layout 21），不得强行塞入 Feature Grid 或竖线模块**

> 统一规则（避免重复）：深色块内文字行距固定 1.5；brand-rule 在深色背景必须加 `.on-dark`；同行同色、行间按绿蓝交替。
