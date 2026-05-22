# 十六种模块样式与场景触发器

> 本文档为 SKILL.md Phase 3 的扩展参考。定义除原有12种版式外的16种模块样式（Layout 13-31），以及内容类型→版式的自动触发规则。

---

## 十六种模块样式

除原有12种版式外，共16种模块样式（Layout 13-31），其中 Layout 13-16 已有骨架，Layout 17-22 为图表/关系/分割/对比样式，Layout 23-26 为第一轮新增视觉多样性样式，Layout 27-31 为第二轮新增展示风格，共计31种版式变体。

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

**单指标环形进度变体**——用于1-4个达标率/完成度展示：

- 使用 SVG `<circle>` + `stroke-dasharray` / `stroke-dashoffset` 实现单弧填充
- 环形尺寸：`width/height: clamp(80px,12cqw,140px)`
- 线宽：`stroke-width: clamp(6px,1cqw,12px)`
- 填充色：奇数 `stroke:var(--brand-green)`，偶数 `stroke:var(--accent-navy)`
- 轨道色：`stroke:var(--bg-secondary)`
- 中心：百分比大数字 `font-size:var(--h2-size);font-weight:700` + 标签 `font-size:var(--body-l1)`
- 下方说明：`font-size:var(--body-l2);color:var(--text-secondary)`
- SVG圆周长计算：`circumference = 2 × π × r`，`dashoffset = circumference × (1 - percentage/100)`
- 1-2个用横排 `1fr 1fr`，3-4个用 `repeat(4,1fr)` 或 2×2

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

### 8. Timeline（时间轴/里程碑图）— Layout 23

水平时间线 + 圆形日期节点 + 下方事件描述，用于项目里程碑、发展历程、路线图。**与 Pipeline 的本质区别**：Pipeline 是「流程步骤」（因果/操作顺序），Timeline 是「时间标记」（有日期锚点，节点间距可不等）。

**容器结构：**
```html
<div style="display:flex;align-items:flex-start;gap:0;flex:1;position:relative;">
  <!-- 水平连接线（绝对定位穿过所有节点中心） -->
  <div style="position:absolute;top:clamp(16px,2.2cqw,28px);left:0;right:0;height:2px;background:var(--divider);z-index:0;"></div>
  <!-- 每个时间节点 -->
  <div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:clamp(0.4rem,0.8cqw,0.8rem);position:relative;z-index:1;">
    <!-- 日期圆点 -->
    <div style="width:clamp(32px,4cqw,56px);height:clamp(32px,4cqw,56px);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:var(--small-size);font-weight:700;color:#fff;"></div>
    <!-- 事件描述 -->
    <div style="text-align:center;padding:0 clamp(0.3rem,0.5cqw,0.5rem);">
      <p style="font-size:var(--body-desc);font-weight:600;line-height:var(--line-height-tight);"></p>
      <p style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-tight);"></p>
    </div>
  </div>
</div>
```

**样式规则：**
- 日期圆点颜色绿蓝交替：奇数 `background:var(--brand-green)`，偶数 `background:var(--accent-navy)`
- 水平连接线：`position:absolute;top:50%;transform:translateY(-50%)`（修正：`top` 按圆点尺寸的一半计算，穿过圆点中心）
- 连接线颜色 `var(--divider)`，宽度 2px
- 节点间距：`flex:1` 自动均分（日期间距不等时用不同 flex 值）
- 3-5节点最佳，6节点需 `data-density="compact"`，7+节点必须拆分

**节点数量与密度：**

| 节点数 | 布局 | 圆点尺寸 | 描述字号 | 行距 |
|-------|------|---------|---------|------|
| 3-4 | 标准 | `clamp(32px,4cqw,56px)` | `var(--body-desc)` / `var(--body-l1)` | tight |
| 5 | 标准 | `clamp(28px,3.5cqw,48px)` | `var(--body-desc)` / `var(--body-l1)` | tight |
| 6 | compact | `clamp(24px,3cqw,40px)` | `var(--body-l1)` / `var(--body-l2)` | tight |

**字号层级：**

| 层级 | 变量 | 用途 |
|------|------|------|
| 日期 | `var(--small-size)` | 圆点内年/月数字 |
| 事件标题 | `var(--body-desc)` | 节点下方主文字 |
| 事件描述 | `var(--body-l1)` | 节点下方次要说明 |

**纵向变体**（3节点+信息量大时）：外层 `flex-direction:column;align-items:flex-start`，连线改为竖线，节点左对齐+右侧描述。竖线 `border-left:2px solid var(--divider)` 穿过所有节点左侧。

### 9. Color Block（品牌色块强调区）— Layout 24

品牌绿/蓝深色全宽色块 + 白色文字，无 border 无卡片，纯色块冲击力展示——

- **绿色版**：`background:var(--brand-green);color:#fff;` → 核心结论/成果摘要
- **蓝色版**：`background:var(--accent-navy);color:#fff;` → 数据摘要/合规要点
- 圆角：`border-radius:var(--corner-radius)`
- 内距：`padding:clamp(1rem,2cqw,2rem) clamp(1.2rem,2.5cqw,2.5rem)`
- **行距固定 1.5**（深色块内文字行距规则）

**容器结构：**
```html
<!-- 单色块 -->
<div style="background:var(--brand-green);color:#fff;border-radius:var(--corner-radius);padding:clamp(1rem,2cqw,2rem) clamp(1.2rem,2.5cqw,2.5rem);display:flex;align-items:center;gap:clamp(0.8rem,1.5cqw,1.5rem);">
  <!-- 左侧大数字/图标（可选） -->
  <span style="font-size:var(--stat-size);font-weight:800;opacity:0.9;"></span>
  <!-- 右侧文字 -->
  <div style="flex:1;">
    <p style="font-size:var(--subtitle-size);font-weight:600;line-height:1.5;"></p>
    <p style="font-size:var(--body-desc);opacity:0.85;line-height:1.5;"></p>
  </div>
</div>

<!-- 绿蓝双栏 -->
<div style="display:flex;gap:clamp(0.8rem,1.5cqw,1.8rem);">
  <div style="flex:1;background:var(--brand-green);color:#fff;border-radius:var(--corner-radius);padding:clamp(1rem,2cqw,2rem);">...</div>
  <div style="flex:1;background:var(--accent-navy);color:#fff;border-radius:var(--corner-radius);padding:clamp(1rem,2cqw,2rem);">...</div>
</div>
```

**变体：**

| 变体 | 布局 | 适用场景 |
|------|------|----------|
| 单色块全宽 | `flex` | 1条核心结论 |
| 绿蓝双栏 | `1fr 1fr` | 2条要点（1绿1蓝） |
| 色块+右侧数据 | `2fr 1fr` | 左结论+右指标 |
| 色块行内嵌入 | 与其他模块混排 | 底部总结条、页内强调 |

**与 Highlight Box 区别**：Highlight Box 是竖线+极浅底（`brand-green-ultra`），Color Block 是深色全宽底+白字，视觉冲击力强得多。Color Block **无 border**，色块本身就是视觉区隔。

**字号层级：**

| 层级 | 变量 | 用途 | 特殊说明 |
|------|------|------|----------|
| 色块标题 | `var(--subtitle-size)` | 核心结论文字 | `font-weight:600;color:#fff` |
| 色块描述 | `var(--body-desc)` | 辅助说明 | `opacity:0.85;color:#fff` |
| 大数字 | `var(--stat-size)` | 左侧数据强调 | `font-weight:800;opacity:0.9` |

**规则**：
- 单页色块数量≤3个，超出改用 Highlight Box
- 色块内禁止嵌套色块（深底+深底不可读）
- 色块**不是**卡片——无 border、无 `bg-secondary`、无阴影
- 色块属于**无框版式**，不计入卡片式占比

### 10. Icon Dashboard（图标仪表盘）— Layout 25

大面积图标 + 名称 + 一句话描述，**无框无卡片无线**，靠图标尺寸和颜色做视觉层级——

- 图标尺寸：`clamp(40px,5cqw,72px)`（标准）/ `clamp(32px,4cqw,56px)`（compact）
- 图标颜色绿蓝交替：奇数 `color:var(--brand-green)`，偶数 `color:var(--accent-navy)`
- 名称字号：`var(--body-desc)` `font-weight:600`
- 描述字号：`var(--body-l1)` `color:var(--text-secondary)`
- 间距：图标与名称 `gap:clamp(0.3rem,0.5cqw,0.5rem)`，名称与描述 `gap:clamp(0.1rem,0.2cqw,0.3rem)`

**容器结构：**
```html
<div style="display:grid;grid-template-columns:repeat(N,1fr);gap:clamp(1rem,2cqw,2rem);flex:1;align-content:center;">
  <!-- 每个图标项 -->
  <div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:clamp(0.3rem,0.5cqw,0.5rem);">
    <!-- 图标（Lucide图标库） -->
    <i data-lucide="icon-name" style="width:clamp(40px,5cqw,72px);height:clamp(40px,5cqw,72px);"></i>
    <!-- 名称 -->
    <span style="font-size:var(--body-desc);font-weight:600;"></span>
    <!-- 描述 -->
    <span style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-tight);"></span>
  </div>
</div>
```

**布局变体：**

| 图标数量 | grid布局 | 图标尺寸 | 描述字号 | density |
|---------|---------|---------|---------|----------|
| 3个 | `repeat(3,1fr)` | `clamp(40px,5cqw,72px)` | `var(--body-l1)` | 标准 |
| 4个 | `repeat(4,1fr)` 或 `1fr 1fr`(2×2) | `clamp(40px,5cqw,72px)` | `var(--body-l1)` | 标准 |
| 5个 | `repeat(5,1fr)` | `clamp(36px,4.5cqw,64px)` | `var(--body-l2)` | compact |
| 6个 | `repeat(3,1fr)` 2行 | `clamp(36px,4.5cqw,64px)` | `var(--body-l2)` | compact |

**与 Feature Grid 区别**：Feature Grid 是有框卡片（`border:1px solid var(--divider); background:var(--bg-secondary)`），Icon Dashboard 是纯图标无框，视觉更轻盈。Icon Dashboard 的图标比 Feature Grid 大得多（5cqw vs 3.6cqw），是视觉焦点。

**规则**：
- 图标必须使用 Lucide 图标库，禁止 emoji
- 图标颜色绿蓝交替，禁止全绿
- Icon Dashboard 属于**无框版式**，不计入卡片式占比
- 描述文字≤15字（一句话），超长描述改用 Feature Grid

### 11. Progress Track（进度追踪条）— Layout 26

品牌色进度条 + 百分比数字 + 目标虚线 + 标签，用于 KPI 达标率、项目完成度、目标进度——

- 进度条高度：`clamp(16px,2.5cqh,28px)`
- 进度条轨道：`background:var(--bg-secondary);border-radius:99px;overflow:hidden;`
- 进度条填充：绿蓝交替，`height:100%;border-radius:99px;`
- 百分比数字：`font-size:var(--h3-size);font-weight:700`，颜色跟随填充色
- 标签：`font-size:var(--body-desc);font-weight:600`
- 目标虚线（可选）：`position:absolute;right:X%;top:0;bottom:0;width:2px;border-left:2px dashed var(--text-tertiary);`

**容器结构：**
```html
<div style="display:flex;flex-direction:column;gap:clamp(0.8rem,1.5cqw,1.5rem);flex:1;justify-content:center;">
  <!-- 每条进度 -->
  <div style="display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
    <!-- 标签行 -->
    <div style="display:flex;justify-content:space-between;align-items:baseline;">
      <span style="font-size:var(--body-desc);font-weight:600;"></span>
      <span style="font-size:var(--h3-size);font-weight:700;"></span>
    </div>
    <!-- 进度条 -->
    <div style="position:relative;height:clamp(16px,2.5cqh,28px);background:var(--bg-secondary);border-radius:99px;overflow:hidden;">
      <div style="width:X%;height:100%;border-radius:99px;"></div>
      <!-- 目标虚线（可选） -->
      <div style="position:absolute;top:0;bottom:0;width:2px;border-left:2px dashed var(--text-tertiary);"></div>
    </div>
    <!-- 副说明 -->
    <span style="font-size:var(--body-l2);color:var(--text-secondary);"></span>
  </div>
</div>
```

**进度条填充颜色：**
- 奇数条：`background:var(--brand-green)`
- 偶数条：`background:var(--accent-navy)`
- 未达标项（<80%目标）：`background:var(--brand-green-soft)` + 实际值用 `var(--brand-green-dark)` 文字标注

**进度数量与密度：**

| 进度条数 | 布局 | 条形高度 | 标签字号 | 数值字号 |
|---------|------|---------|---------|----------|
| 2-3条 | 标准 | `clamp(16px,2.5cqh,28px)` | `var(--body-desc)` | `var(--h3-size)` |
| 4-5条 | compact | `clamp(14px,2cqh,24px)` | `var(--body-l1)` | `var(--body-desc)` |

**与 Chart H-Bar 区别**：Chart H-Bar 是多组数据横向对比（排名），Progress Track 是单项进度追踪（达标率），进度条有明确的起点和终点，且有目标线概念。

**规则**：
- 进度条数量≤5条，超出改用 Chart H-Bar
- 进度百分比必须显示在右侧
- 目标虚线可选，有目标值时必须添加
- Progress Track 属于**无框版式**，不计入卡片式占比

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
| **项目里程碑/发展历程** | **Timeline** | Pipeline | 有日期锚点的时间标记 |
| **核心结论/关键摘要** | **Color Block** | Highlight Box | 需要强视觉冲击的1-2条结论 |
| **平台能力/技术栈一览** | **Icon Dashboard** | Feature Grid | 无框图标驱动，描述极短(≤15字) |
| **KPI达标率/完成度** | **Progress Track** | Chart H-Bar | 单项进度追踪+目标线 |
| **分类+内容说明** | **Duo-Stripe** | Highlight Box | 左色带分类+右内容说明，有明确分类标签 |
| **战略→执行→操作层级** | **Tier Stack** | Feature Grid + 竖线 | 3层递进结构，有层级偏移 |
| **分类标识卡片** | **Top Ribbon** | Feature Grid | 顶部色带标识类型+下方内容 |
| **内容+底部关键数据** | **Bottom Callout** | Highlight Box | 上方说明+底部色带拉出关键数据 |
| **资质/荣誉/证书** | **Nested Frame** | Feature Grid | 框中框双层结构，证书式展示 |
| **单指标达标率** | **Chart Donut 单指标变体** | Progress Track | SVG环形进度+中心百分比，2-4个指标 |

**规则说明**：
- 当竖线2列模块计数已达3页上限时，**必须**使用触发器映射的替代版式
- 当 KPI Hero 计数已达3页上限时，**必须**使用 Metric Row 替代
- 当 Pipeline 计数已达2页上限时，**必须**使用 Timeline / Feature Grid 替代
- ≥8页PPT必须使用≥3种新版式，≥12页PPT必须≥5种新版式都使用
- **5模块页面必须使用 Split Layout（Layout 21），不得强行塞入 Feature Grid 或竖线模块**
- **里程碑/历程类内容必须使用 Timeline，不得用 Pipeline 替代**（Pipeline 是流程步骤，Timeline 是时间标记）
- **核心结论类内容优先使用 Color Block**（比 Highlight Box 视觉冲击力更强）

### 12. Duo-Stripe（双色横条）— Layout 27

左侧20-25%宽色带（绿/蓝）+ 右侧75-80%内容区，用于分类标注+内容说明——

- 左色带宽度：`flex:0 0 clamp(60px,8cqw,100px)`
- 左色带背景：奇数 `background:var(--brand-green)`，偶数 `background:var(--accent-navy)`
- 左色带文字：白色，编号 `font-size:var(--h3-size);font-weight:700` + 分类名 `font-size:var(--body-l1);font-weight:600`
- 右内容区：`flex:1;background:var(--bg-secondary);padding:clamp(0.8rem,1.4cqw,1.6rem)`
- 右内容区标题：`font-size:var(--body-desc);font-weight:600`
- 右内容区描述：`font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-tight)`
- 整体圆角：左色带 `border-radius:var(--corner-radius) 0 0 var(--corner-radius)`，右区 `border-radius:0 var(--corner-radius) var(--corner-radius) 0`

**容器结构：**
```html
<div style="display:flex;border-radius:var(--corner-radius);overflow:hidden;">
  <!-- 左色带 -->
  <div style="flex:0 0 clamp(60px,8cqw,100px);background:var(--brand-green);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:clamp(0.2rem,0.4cqw,0.4rem);padding:clamp(0.5rem,0.8cqw,1rem);">
    <span style="font-size:var(--h3-size);font-weight:700;">01</span>
    <span style="font-size:var(--body-l1);font-weight:600;">分类</span>
  </div>
  <!-- 右内容 -->
  <div style="flex:1;background:var(--bg-secondary);padding:clamp(0.8rem,1.4cqw,1.6rem);display:flex;flex-direction:column;justify-content:center;gap:clamp(0.2rem,0.4cqw,0.4rem);">
    <p style="font-size:var(--body-desc);font-weight:600;">标题文字</p>
    <p style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-tight);">说明描述</p>
  </div>
</div>
```

**布局变体：**

| 横条数 | grid布局 | 左色带宽度 | density |
|-------|---------|-----------|----------|
| 2个 | `1fr 1fr` 竖排 | `clamp(60px,8cqw,100px)` | 标准 |
| 3个 | `1fr 1fr 1fr` 竖排 | `clamp(60px,8cqw,100px)` | 标准 |
| 4个 | `1fr 1fr` (2×2) | `clamp(50px,7cqw,80px)` | 标准 |
| 5-6个 | `1fr 1fr` (2×3) | `clamp(45px,6cqw,70px)` | compact |

**规则**：
- 属于**有框版式**（有背景色区隔），计入卡片式占比
- 每deck最多2页
- 同一页面只能用一种展示风格

### 13. Tier Stack（阶梯层级）— Layout 28

3层递进结构，用于战略→执行→操作的层级展示、成熟度模型、能力分级——

- **顶层（战略层）**：`background:var(--brand-green);color:#fff;padding:clamp(0.6rem,1cqw,1.2rem) clamp(0.8rem,1.5cqw,1.5rem);`
  - 标题：`font-size:var(--body-desc);font-weight:700`
  - 描述：`font-size:var(--body-l1);opacity:0.85`
- **中层（执行层）**：`background:var(--brand-green-ultra);border-left:3px solid var(--brand-green);padding:clamp(0.5rem,0.8cqw,1rem) clamp(0.8rem,1.5cqw,1.5rem);margin-left:clamp(0.8rem,1.5cqw,1.5rem);`
  - 标题：`font-size:var(--body-desc);font-weight:600;color:var(--brand-green-dark)`
  - 描述：`font-size:var(--body-l1);color:var(--text-secondary)`
- **底层（操作层）**：`background:var(--accent-navy-ultra);border-left:3px solid var(--accent-navy);padding:clamp(0.4rem,0.6cqw,0.8rem) clamp(0.8rem,1.5cqw,1.5rem);margin-left:clamp(1.6rem,3cqw,3rem);`
  - 标题：`font-size:var(--body-desc);font-weight:600;color:var(--accent-navy-dark)`
  - 描述：`font-size:var(--body-l1);color:var(--text-secondary)`
- 行距：深色块内 1.5，浅色块内 `var(--line-height-tight)`

**容器结构：**
```html
<div style="display:flex;flex-direction:column;gap:clamp(0.3rem,0.6cqw,0.6rem);flex:1;justify-content:center;">
  <!-- 顶层 -->
  <div style="background:var(--brand-green);color:#fff;border-radius:var(--corner-radius);padding:clamp(0.6rem,1cqw,1.2rem) clamp(0.8rem,1.5cqw,1.5rem);line-height:1.5;">
    <p style="font-size:var(--body-desc);font-weight:700;">战略层标题</p>
    <p style="font-size:var(--body-l1);opacity:0.85;">战略层描述</p>
  </div>
  <!-- 中层 -->
  <div style="background:var(--brand-green-ultra);border-left:3px solid var(--brand-green);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.5rem,0.8cqw,1rem) clamp(0.8rem,1.5cqw,1.5rem);margin-left:clamp(0.8rem,1.5cqw,1.5rem);">
    <p style="font-size:var(--body-desc);font-weight:600;color:var(--brand-green-dark);">执行层标题</p>
    <p style="font-size:var(--body-l1);color:var(--text-secondary);">执行层描述</p>
  </div>
  <!-- 底层 -->
  <div style="background:var(--accent-navy-ultra);border-left:3px solid var(--accent-navy);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.4rem,0.6cqw,0.8rem) clamp(0.8rem,1.5cqw,1.5rem);margin-left:clamp(1.6rem,3cqw,3rem);">
    <p style="font-size:var(--body-desc);font-weight:600;color:var(--accent-navy-dark);">操作层标题</p>
    <p style="font-size:var(--body-l1);color:var(--text-secondary);">操作层描述</p>
  </div>
</div>
```

**2层变体**（只有战略+执行）：省略底层，中层偏移量减半。

**规则**：
- 属于**无框版式**，不计入卡片式占比
- 每deck最多2页
- 同一页面只能用一种展示风格

### 14. Top Ribbon（顶栏色带）— Layout 29

顶部3-4cqh高色带横贯模块 + 下方浅色内容区，用于分类标识卡片——

- 顶栏高度：`flex:0 0 clamp(20px,3.5cqh,40px)`
- 顶栏背景：奇数 `background:var(--brand-green)`，偶数 `background:var(--accent-navy)`
- 顶栏文字：白色，`font-size:var(--small-size);font-weight:600;letter-spacing:0.08em`（分类标签）
- 顶栏圆角：上方两角 `border-radius:var(--corner-radius) var(--corner-radius) 0 0`
- 下方内容区：`flex:1;background:var(--bg-secondary);padding:clamp(0.6rem,1cqw,1.2rem)`
- 下方内容圆角：下方两角 `border-radius:0 0 var(--corner-radius) var(--corner-radius)`
- 内容标题：`font-size:var(--body-desc);font-weight:600`
- 内容描述：`font-size:var(--body-l1);color:var(--text-secondary)`

**容器结构：**
```html
<div style="display:flex;flex-direction:column;border-radius:var(--corner-radius);overflow:hidden;">
  <!-- 顶栏色带 -->
  <div style="flex:0 0 clamp(20px,3.5cqh,40px);background:var(--brand-green);color:#fff;display:flex;align-items:center;padding:0 clamp(0.5rem,0.8cqw,1rem);gap:clamp(0.3rem,0.5cqw,0.5rem);">
    <i data-lucide="icon" style="width:clamp(14px,1.5cqw,20px);height:clamp(14px,1.5cqw,20px);"></i>
    <span style="font-size:var(--small-size);font-weight:600;letter-spacing:0.08em;">分类标签</span>
  </div>
  <!-- 下方内容 -->
  <div style="flex:1;background:var(--bg-secondary);padding:clamp(0.6rem,1cqw,1.2rem);display:flex;flex-direction:column;justify-content:center;gap:clamp(0.2rem,0.3cqw,0.3rem);">
    <p style="font-size:var(--body-desc);font-weight:600;">标题文字</p>
    <p style="font-size:var(--body-l1);color:var(--text-secondary);">说明描述</p>
  </div>
</div>
```

**布局变体：**

| 卡片数 | grid布局 | 顶栏高度 | density |
|-------|---------|---------|----------|
| 2个 | `1fr 1fr` | `clamp(20px,3.5cqh,40px)` | 标准 |
| 3个 | `repeat(3,1fr)` | `clamp(20px,3.5cqh,40px)` | 标准 |
| 4个 | `1fr 1fr` (2×2) | `clamp(18px,3cqh,36px)` | 标准 |
| 6个 | `1fr 1fr` (2×3) | `clamp(16px,2.5cqh,30px)` | compact |

**规则**：
- 属于**有框版式**（有背景色区隔），计入卡片式占比
- 每deck最多2页
- 同一页面只能用一种展示风格

### 15. Bottom Callout（底部引出条）— Layout 30

上方标题+说明内容，底部色带拉出关键数据，色带 `margin-top:auto` 自动贴底——

- 上方内容区：`flex:1;background:var(--bg-secondary);padding:clamp(0.8rem,1.4cqw,1.6rem)`
- 底部色带高度：`flex:0 0 clamp(20px,3cqh,36px)`
- 底部色带背景：奇数 `background:var(--brand-green)`，偶数 `background:var(--accent-navy)`
- 底部色带文字：白色，标签 `font-size:var(--small-size);font-weight:500` + 数据 `font-size:var(--body-desc);font-weight:700`
- 底部色带圆角：下方两角 `border-radius:0 0 var(--corner-radius) var(--corner-radius)`

**容器结构：**
```html
<div style="display:flex;flex-direction:column;border-radius:var(--corner-radius);overflow:hidden;background:var(--bg-secondary);">
  <!-- 上方内容 -->
  <div style="flex:1;padding:clamp(0.8rem,1.4cqw,1.6rem);display:flex;flex-direction:column;gap:clamp(0.2rem,0.4cqw,0.4rem);">
    <p style="font-size:var(--body-desc);font-weight:600;">标题文字</p>
    <p style="font-size:var(--body-l1);color:var(--text-secondary);">说明描述</p>
  </div>
  <!-- 底部引出条 -->
  <div style="margin-top:auto;background:var(--brand-green);color:#fff;padding:clamp(0.3rem,0.6cqw,0.6rem) clamp(0.6rem,1cqw,1rem);display:flex;align-items:center;gap:clamp(0.3rem,0.5cqw,0.5rem);">
    <span style="font-size:var(--small-size);font-weight:500;opacity:0.85;">同比变化</span>
    <span style="font-size:var(--body-desc);font-weight:700;">▲ +32%</span>
  </div>
</div>
```

**布局变体：** 同 Duo-Stripe 布局表

**规则**：
- 属于**有框版式**，计入卡片式占比
- 底部色带数据必须包含方向标识（▲/▼）+ 数值 + 单位
- 每deck最多2页
- 同一页面只能用一种展示风格

### 16. Nested Frame（嵌套方框）— Layout 31

外层1-2px细边框 + 内层浅色面板（绿柔光底/蓝柔光底），形成"框中框"双层结构——

- 外框：`border:1px solid var(--divider);border-radius:var(--corner-radius);padding:clamp(0.4rem,0.8cqw,0.8rem);`
- 内芯背景：奇数 `background:var(--brand-green-ultra)`，偶数 `background:var(--accent-navy-ultra)`
- 内芯圆角：`border-radius:calc(var(--corner-radius) - 2px)`
- 内芯内距：`padding:clamp(0.8rem,1.2cqw,1.4rem)`
- 内芯标题：奇数 `color:var(--brand-green-dark)`，偶数 `color:var(--accent-navy-dark)`，`font-size:var(--body-desc);font-weight:600`
- 内芯描述：`font-size:var(--body-l1);color:var(--text-secondary)`

**容器结构：**
```html
<!-- 外框 -->
<div style="border:1px solid var(--divider);border-radius:var(--corner-radius);padding:clamp(0.4rem,0.8cqw,0.8rem);">
  <!-- 内芯 -->
  <div style="background:var(--brand-green-ultra);border-radius:calc(var(--corner-radius) - 2px);padding:clamp(0.8rem,1.2cqw,1.4rem);">
    <p style="font-size:var(--body-desc);font-weight:600;color:var(--brand-green-dark);">标题文字</p>
    <p style="font-size:var(--body-l1);color:var(--text-secondary);">说明描述</p>
  </div>
</div>
```

**布局变体：** 同 Duo-Stripe 布局表

**规则**：
- 属于**有框版式**，计入卡片式占比
- 外框与内芯间距固定为 `clamp(0.4rem,0.8cqw,0.8rem)`，不可调节
- 每deck最多2页
- 同一页面只能用一种展示风格

---

## 新版式使用强制规则（P0级，Layout 23-31 专属）

### 新版式总页数硬约束

| PPT页数 | 新版式总页数最低要求 | 新版式种类最低要求 | 新展示风格种类 | 违规处理 |
|---------|-------------------|-------------------|-------------|----------|
| 5-7页 | ≥1页 | ≥1种 | 可选 | 补充新版式页 |
| 8-11页 | **≥3页** | **≥3种** | **≥1种** | 规划表不合格，禁止进入代码生成 |
| 12页+ | **≥5页** | **≥5种** | **≥2种** | 规划表不合格，禁止进入代码生成 |

新版式指 Timeline / Color Block / Icon Dashboard / Progress Track / Duo-Stripe / Tier Stack / Top Ribbon / Bottom Callout / Nested Frame（Layout 23-31）。

### 新版式主动选择规则（防止AI默认回避新版式）

1. 生成版式规划表时，**必须主动安排新版式页**，而非等触发器条件满足才使用
2. 旧版式（KPI Hero/竖线2列/Pipeline）计数达上限时，**剩余页面必须优先使用新版式填充**，不得反复使用 Feature Grid/Metric Row
3. **新版式总页数未达标时，禁止规划表中出现连续2页旧版式**
4. 当内容可以匹配多种版式时，**优先选择计数器中页数最少的新版式**，强制分散使用

### 新展示风格共性规则（Layout 27-31 专属）

- 全部遵循绿蓝双色交替（奇数位绿色，偶数位蓝色）
- 纯色无渐变（SVG描边除外）
- **每种风格每deck最多2页**
- **同一页面只能用一种展示风格**（Duo-Stripe/Tier Stack/Top Ribbon/Bottom Callout/Nested Frame 不可同页混用）
- **每deck必须使用≥3种展示风格**（P0级强制，含 Duo-Stripe/Tier Stack/Top Ribbon/Bottom Callout/Nested Frame 中至少3种）
- 展示风格与模块样式可同页混排（如上方 Timeline + 下方 Duo-Stripe），但展示风格之间不可同页

---

> 统一规则（避免重复）：深色块内文字行距固定 1.5；brand-rule 在深色背景必须加 `.on-dark`；同行同色、行间按绿蓝交替。
