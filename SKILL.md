---
name: frontend-slides
description: 企业级PPT生成技能——白绿品牌风格，支持严肃/商业办公/温柔/活泼四种风格切换，智能自适应排版，适用于汇报、培训、宣讲、制度宣导等全办公场景。当用户需要制作演示文稿、转换PPT、或创建演讲幻灯片时使用。
---

# 企业级PPT生成技能

生成零依赖、单文件HTML演示文稿，严格遵循企业品牌VI体系，支持四种风格切换与智能自适应排版。

## 品牌硬约束（8条 NON-NEGOTIABLE）

以下规则在任何风格、任何场景下均不可违反：

1. **16:9纯白底板** — 页面固定16:9宽屏比例，整体采用纯白色底板（#ffffff），严禁深色背景、渐变底色
2. **品牌绿主色调** — 全程以企业专属绿色（#00A758）作为品牌主色调，搭配浅绿（#e6f5ed）、浅灰（#f5f6f8）、深灰（#5a6b60）、黑色（#0f1a13）作为辅助色，严禁高饱和杂色、花哨渐变、撞色配色
3. **固定LOGO位置** — 每一页必须在固定统一位置放置公司LOGO，LOGO尺寸、摆放位置全程保持不变，不得随意改动、偏移或省略
4. **商务无衬线字体** — 全篇统一使用商务简约无衬线字体（Noto Sans SC + Manrope），禁止艺术字、手写体、卡通花体及各类特效装饰字体
5. **字号行距布局自适应** — 标题字号、正文字号、行间距、段间距、页面边距与模块布局不设置固定数值，需根据每页文案内容多少智能自适应调节，做到层级分明、不拥挤、不空洞
6. **四风格仅差异于细节** — 严肃/商业办公/温柔/活泼四种风格仅在圆角弧度、装饰元素、留白松紧、版式细节做差异化区分，不得更改底色、主色、LOGO规范
7. **文字配色规范** — 大标题可用品牌绿，小标题、正文统一用深灰或黑色，禁止彩色文字杂乱堆砌
8. **装饰方向一致性** — 同一页面禁止同时出现横线（border-top）和竖线（border-left）模块样式。Metric Row 使用短装饰线（`<div>` 元素，非 border-top），页面内仍禁止混入竖线模块；竖线版式（Highlight Box / Two Column）底部填充仅可使用竖线装饰。违反即不合格，不得交付。

### 装饰替代方案速查（装饰被禁或超额时使用）

| 被禁装饰 | 替代方案 | 适用场景 |
|---------|---------|---------|
| border-top（内容页） | 浅纯色背景块（`background: var(--brand-green-ultra)`） | 统计/摘要卡 |
| border-top（内容页） | Feature Grid 卡片式 | 功能/技术展示 |
| border-left（超出配额≤3页） | Feature Grid 卡片式 | 功能/列表 |
| border-left（超出配额） | 纯文字双栏（colored PART label） | 对比/说明 |
| border-left（超出配额） | 左绿侧边栏 + 右栏竖向堆叠（3fr:8fr） | ≤3模块内容 |
| 纯文字列表目录页 | Feature Grid 卡片式 | 目录页 |

---

## 核心设计原则

**反AI slop（必须严格遵守）**：
   - 禁止紫色渐变、Inter/Roboto系统字体、居中堆砌
   - **禁止千篇一律卡片网格**：连续2页以上出现相同结构的圆角卡片框框=违规
   - **框框频率上限**：整个deck中，带边框/背景的卡片式布局页数不得超过总页数的40%；其余60%必须使用无框纯文字、绿线分割、左文右图等非卡片版式
   - **必须穿插无框页**：每2-3页卡片式布局后，必须接1页无框纯文字/大引用/章节分隔等非卡片页
   - **禁止AI典型装饰**：渐变背景块、半透明毛玻璃、圆角阴影卡片、彩色图标堆砌、emoji作图标
   - **禁止过度对齐的均匀卡片**：所有卡片等高等宽等间距、像Excel表格一样排列=AI味；应使用大小对比、留白呼吸、层级差异打破均匀感
5. **视口锁定** — 每张幻灯片必须精确适配16:9画布，不可滚动、不可溢出
   - **防溢出兜底规则（P0）**：所有 `padding:0` 的 slide（封面/章节分隔/结尾）必须在 `<section>` 上添加 `overflow:hidden`，这是防止内容越界的最后防线
6. **版式多样** — 禁止连续3页使用同种版式，每3-4页插入呼吸页
7. **模块排布硬约束** — 内容模块≥3时禁止排为单行，必须分为≥2行（如 2×2、3×2 网格）。_例外_：Feature Grid 3横排、图表类（Chart Bar/Donut/H-Bar）维持单行排列。单列内容溢出时（文字总高超过容器可用高度90%），必须切换为多列布局释放垂直空间。

---

## 四种风格定义

所有风格共享品牌基础色（白底+品牌绿+LOGO），仅在以下维度做差异化：

| 维度 | 严肃风 | 商业办公风 | 温柔风 | 活泼风 |
|------|--------|-----------|--------|--------|
| **圆角** | 0px（直角） | 2px（微圆角） | 8px（柔圆角） | 12px（弹圆角） |
| **装饰** | 无装饰，1px细线分割 | 品牌绿accent bar（3px） | 浅绿背景块+绿色左边框 | 绿色圆点/条纹tag |
| **留白** | 紧凑（内容密度高） | 标准（均衡） | 宽松（呼吸感强） | 弹性（按需伸缩） |
| **accent bar** | 1px绿线 | 3px纯绿单线 | 3px绿线+浅绿底 | 绿色渐变bar |
| **卡片风格** | 无边框无背景 | 浅灰底微线边框 | 浅绿底绿色左边框 | 绿色tag标签+白底 |
| **动画** | 0.3s极简淡入 | 0.45s fade-up | 0.6s柔和fade-up | 0.5s弹入scale |
| **适合场景** | 制度宣导、合规报告 | 工作汇报、季度总结 | 培训课件、知识分享 | 团建活动、创新提案 |

### 用途→风格自动匹配

| 用途 | 推荐风格 | 内容密度 |
|------|---------|---------|
| 工作汇报 | 商业办公风 | 紧凑 |
| 季度总结 | 严肃风 | 紧凑 |
| 培训课件 | 温柔风 | 标准 |
| 知识分享 | 温柔风 | 宽松 |
| 制度宣导 | 严肃风 | 紧凑 |
| 创新提案 | 活泼风 | 弹性 |
| 团建活动 | 活泼风 | 宽松 |
| 客户路演 | 商业办公风 | 标准 |

---

## 视口适配规则

以下规则适用于每张幻灯片：

- 画布锁定16:9，使用 `.deck-shell` + `.deck` 双层封装
- `.deck-shell` 声明 `container-type: size; container-name: deck;`
- 幻灯片内所有尺寸使用 `cqw`/`cqh`（容器查询单位），**严禁**使用 `vw`/`vh`
- 所有字号和间距使用 `clamp()` 函数，**严禁裸固定** px/rem（允许作为 `clamp()` 边界值）
- **字号 clamp() 禁止使用 `min(cqw, cqh)` 模式**（16:9 容器内 `cqh` 恒小于 `cqw`，`min()` 恒取 `cqh`，cqw 项成为死代码，字号无法随宽度自适应。应直接使用 `cqw`，如 `clamp(1.2rem, 1.15cqw, 1.8rem)`）
- `.slide-body` 必须设置 `min-height: 0`（`.slide` 使用 `grid-template-rows: auto 1fr auto` 时，`1fr` 行子元素默认 `min-height: auto` 会导致内容撑开溢出）
- 内容容器需 `max-height` 约束
- 图片：`max-height: min(50cqh, 400px)`
- 必须包含 `prefers-reduced-motion` 支持
- 禁止直接否定CSS函数（如 `-clamp()`），需用 `calc(-1 * clamp(...))`
- **滚动条隐藏** — `.deck` 容器必须隐藏滚动条（保留滚动翻页功能）：
  ```css
  .deck { scrollbar-width: none; -ms-overflow-style: none; }
  .deck::-webkit-scrollbar { display: none; }
  ```

**当生成或编辑时，审计所有 `clamp()`、`min()`、`max()` 和裸长度值，将 `vw`/`vh` 替换为 `cqw`/`cqh`。唯一例外是 `.deck-shell` 自身正确使用 `vw`/`vh`。**

### 间距层级（Spacing Scale）

所有间距使用 `cqw` + `clamp()`，配合 `margin:0` 重置（见 BASE STYLES），防止浏览器默认 margin + flex gap 叠加导致间距翻倍。

| Token | 值 | 用途 |
|-------|-----|------|
| `--header-body-gap` | `clamp(0.4rem, 1cqw, 1rem)` | 标题行与正文区间距 |
| `--content-gap` | `clamp(1rem, 2cqw, 2rem)` | 模块与模块之间间距 |
| `--element-gap` | `clamp(0.5rem, 1cqw, 1.2rem)` | 模块内元素间距 |
| `--section-gap` | `clamp(1.2rem, 2.5cqw, 2.5rem)` | 章节/大板块间间距 |

### Compact 密度规格（内容密集时使用）

当内容量超过标准容量时（如 Highlight Box ≥3框、Feature Grid ≥6卡片），使用 `data-density="compact"`，配合以下字号/间距：

| 场景 | padding | 标题字号 | 描述字号 | line-height |
|------|---------|---------|---------|-------------|
| Highlight Box (≥3框) | `clamp(0.8rem, 1.2cqw, 1.4rem)` | `--body-size` | `--body-l1` | 1.5 |
| Feature Grid (6卡片) | `clamp(0.8rem, 1.2cqw, 1.2rem)` | `--h3-size` | `--body-l2` | 1.5 |
| Metric Row (2×3) | `clamp(0.6rem, 1cqw, 1rem)` | `--stat-size` | `--small-size` | 1.4 |

### 内容密度上限

| 幻灯片类型 | 推荐内容量 | 最大内容量（不得超出） |
|-----------|-----------|-------------------|
| 封面页 | 1主标题 + 1副标题 + 标签语 | 1主标题 + 1副标题 + 标签语 + 1行日期/部门 |
| 内容页 | 1标题 + 5-8要点 或 1标题 + 3-4段落 | 1标题 + 10要点（必须分2栏） 或 1标题 + 5段落 |
| 数据页 | 1标题 + 4-6 KPI卡片 | 1标题 + 8 KPI卡片（必须2x4网格） |
| 对比页 | 1标题 + 左右各4-6要点 | 1标题 + 左右各7要点 |
| 流程页 | 1标题 + 4-6步骤（2×2/2×3网格） | 1标题 + 8步骤（必须2行排列） |
| 引用页 | 1引用（≤4行）+ 出处 | 1引用（≤5行）+ 出处 + 1行解读 |
| 表格页 | 1标题 + 6-10行表格 | 1标题 + ≤12行表格 |
| 文字密集页 | 1标题 + 6-10条要点（分2栏） | 1标题 + ≤14条要点（必须2栏或3栏） |

**原则：优先填满页面再拆分。视觉填充率55%-80%是目标区间，宁多勿少。内容略多可通过分栏、收紧行距、缩小字号适配，不必急于拆分。只有当内容确实无法通过排版适配且视觉填充率超85%时才拆分。**

### 空白治理快速流程（优先执行）

当页面看起来“空”时，必须按以下顺序处理（不可跳步）：

1. **先判定是否不合格**：
   - 下方空白 > 1/3 或右侧空白 > 1/3
   - 任一方向空白 > 40%
2. **先调排版参数，不先拆页**：
   - 正文 `line-height` 每次 +0.1（上限 1.8）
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

## Phase 0：检测模式

确定用户需求：

- **Mode A：新建演示** — 从零创建，进入Phase 1
- **Mode B：PPT转换** — 转换.pptx文件，进入Phase 4
- **Mode C：优化已有** — 读取并增强现有HTML演示

### Mode C 修改规则

增强现有演示时，视口适配是最大风险：

1. 添加内容前：计算现有元素数量，对照密度上限
2. 添加图片：必须有 `max-height: min(50cqh, 400px)`，超限则拆分
3. 添加文字：单页最多8-10要点，超限则拆分为续页
4. 先做空白治理（行距→密度→带文字填充），再考虑拆页
5. 修改后验证：`.slide` 有 `overflow: hidden`，新元素使用 `clamp()`，内容适配1280x720
6. 体量复检：删除重复样式与无效节点，避免优化后HTML膨胀

---

## Phase 1：需求澄清（新建演示）

**一次 AskUserQuestion 提出全部问题：**

- **用途**：工作汇报 / 培训课件 / 宣讲路演 / 制度宣导
- **风格**：商业办公风（推荐）/ 严肃风 / 温柔风 / 活泼风
- **页数**：短篇5-10 / 中篇10-20 / 长篇20+
- **内容**：全部就绪 / 粗略大纲 / 仅有主题
- **内联编辑**：是（推荐，支持浏览器内编辑+导出）/ 否

根据用途自动匹配风格和密度（见"用途→风格自动匹配"表）。记住编辑选项——决定Phase 3是否包含编辑代码。有内容则请用户分享。

收到内容后，额外提取以下两项信息（用户未主动提供则询问）：
- **叙事锚点** — 本系统/模块与竞品或上一版本的核心差异是什么？（1句话，无则记"无"）
- **验证证据** — 关键模块是否有落地验证或预期价值？（1句话，无则记"待补充"）

这两项信息将填入版式规划表的 `Anchor` 列，驱动每页开头的"为什么"钩子。

### 图片评估（如果提供了图片）

逐张查看图片，评估可用性/概念/主色调，与用户共同设计大纲，通过 AskUserQuestion 确认后进入 Phase 2。无图片直接进 Phase 2。

---

## Phase 2：风格确认

确认 Phase 1 选择的风格。如需更换，参考"四种风格定义"表格。所有风格共享：白底、品牌绿主色、固定LOGO、Noto Sans SC + Manrope字体。

---

## Phase 3：生成演示

使用Phase 1的内容和Phase 2的风格生成完整演示。

**生成前，必须读取以下支持文件：**

- [STYLE_PRESETS.md](STYLE_PRESETS.md) — 四风格色值、Canvas CSS、自适应字号体系
- [viewport-base.css](viewport-base.css) — 必须包含的响应式CSS
- [html-template.md](html-template.md) — HTML架构和JS功能
- [animation-patterns.md](animation-patterns.md) — 四风格动效参考
- [references/layouts.md](references/layouts.md) — 版式骨架库（直接粘贴使用）
- [references/typography-rules.md](references/typography-rules.md) — 完整字号体系、行距标准、比例约束
- [references/module-styles.md](references/module-styles.md) — 七种新模块样式CSS实现、场景触发器
- [references/layout-rules.md](references/layout-rules.md) — 微调规则、行数格式、线条填充、竖线对齐、多模块缩减
- [references/page-templates.md](references/page-templates.md) — 必备结构、10页/14页编排模板

**关键要求：**

- 单一自包含HTML文件，所有CSS/JS内联
- 包含viewport-base.css完整内容到 `<style>` 块
- 包含STYLE_PRESETS.md中对应风格的Canvas CSS
- 字体：Noto Sans SC + Manrope（Google Fonts），**严禁**系统字体
- 所有尺寸使用cqw/cqh + clamp()，**严禁裸固定** px/rem（允许在 `clamp()`/`min()`/`max()` 中作为上下限边界值）
- 每个section需要清晰的 `/* === 段落名称 === */` 注释
- **LOGO 使用 base64 图片 + 中英文文字组合**（html-template.md 已内置），禁止纯文字无图版
- **Metric Row 数字展示**：禁止 border-top 全宽横线，使用短装饰线 + 卡内多行填充，详见 [references/module-styles.md](references/module-styles.md)

### 自适应字号策略（速查）

**字号体系**（CSS 变量速查，完整规则 → [references/typography-rules.md](references/typography-rules.md)）：

| 变量 | cqw值 | 用途 |
|------|------|------|
| --hero-size | 6.4 | 封面页标题 |
| --section-title-size | 5.2 | 章节分隔/结尾页标题 |
| --stat-size | 2.85 | 大数字/KPI |
| --content-title-size | 2.6 | 内容页标题（冻结） |
| --h2-size | 2.35 | 模块标题(h3升级) |
| --subtitle-size | 2.0 | 模块标题/大号强调 |
| --body-l1 | 1.40 | 描述/解释/注释（标准描述字号） |
| --small-size | 0.90 | 注释/标签 |

**核心规则**：
- 模块/卡片描述字号标准为 `--body-l1`（1.40cqw），注释同字号。**严禁将 `--subtitle-size` 作为描述字号使用**（`--subtitle-size` 仅用于模块标题/大号强调）
- Pipeline步卡标题 ≥ `--subtitle-size`，描述 ≥ `--body-size`，行距 ≥ 1.6
- 无左侧栏2模块页面（Text-Heavy、Highlight Box、Comparison Dual等）的描述/列表字号 ≥ `--body-l1`，行距 ≥ 2.0
- 封面页标题 `var(--hero-size)` 6.4cqw（`.h-hero`），章节分隔/结尾页标题 `var(--section-title-size)` 5.2cqw
- 目录页非标题 `--subtitle-size`，封面/结尾非标题 `--h2-size`
- `.h-hero` 仅限封面页，内容页严禁使用
- 中文行距：标题 1.5，正文 1.6-1.85，严禁 2.5+
- 字号比例硬约束、大标题分档、图文协调等完整规则 → [references/typography-rules.md](references/typography-rules.md)

### 底板样式速查表（P0级强制）

> 完整规则 → [references/layout-rules.md](references/layout-rules.md)「底板样式规范」

| 页面类型 | 底板样式 | 实现方式 |
|---------|---------|---------|
| **封面页** | 左白右绿 | `grid-template-columns:7fr 4fr`，左侧白色标题，右侧品牌绿关键词 |
| **章节分隔页** | 纯白底板 | 标题居中，品牌绿色标题 + brand-rule |
| **结尾页** | 左白右绿 | 同封面：左侧白色感谢语，右侧品牌绿核心价值 |
| **内容页** | 纯白底板 | 标准 slide-body 布局 |

### 版式选择规则

1. 从 [references/layouts.md](references/layouts.md) 选择版式骨架，直接粘贴替换文案
2. **不要从零写幻灯片**——使用预定义骨架
3. 遵守 [references/layout-lock.md](references/layout-lock.md) 的版式多样性约束：
   - **禁止相邻2页使用同种版式**（相邻页强制不同版式，间隔≥1页才能复用同种版式）
   - 禁止连续3页使用同种版式结构
   - ≥8页需≥6种不同版式
   - 每3-4页插入1个呼吸页（章节分隔/大引用/数据大字报）
4. **版式规划表前置强制**（必须在生成任何HTML代码前执行）：
   - 生成代码前，**必须先输出版式规划表并等待用户确认**
   - 规划表至少包含：`页码 / 版式名称 / 结构特征 / 同结构计数 / 是否使用新版式 / 选用理由 / Anchor`
   - `Anchor` 列填入 Phase 1 提取的叙事锚点：每页用 1 句话说明"为什么讲这个"（如"传统硬编码无法动态编排 → A2A 协议标准化"）。无锚点标记"无"，待补充标记"待补充"
   - **自检清单**（输出规划表后必须执行，任一不通过不得进入代码生成）：
     - [ ] 无相邻2页同版式
     - [ ] 竖线2列模块计数 ≤ 3页
     - [ ] KPI Hero ≤ 3页
     - [ ] Pipeline ≤ 3页
     - [ ] Table/Data ≤ 3页
     - [ ] 新7种版式使用种类：≥3种（≥8页）或 ≥5种（≥12页）
     - [ ] 版式种类总数 ≥ 6种（8-12页）或 ≥ 8种（13-20页）
     - [ ] 无连续3页同版式
     - [ ] ≥3模块页均使用≥2行排布
     - [ ] 无同时使用横线和竖线模块样式的页面
5. **结构去重**（核心规则，防止AI倾向性地反复使用同一结构）：
   - **竖线2列模块结构**（Text-Heavy/Two Column 的竖线border-left版）在整份PPT中使用次数不得超过 **3页**，即使内容不同也不得超过——因为视觉结构完全相同（标题+2列竖线列表），3页以上必导致版式单调
   - **同结构检测标准**：如果两页的主体区域布局结构相同（如都是"标题+2列等高竖线模块"、都是"标题+4格KPI卡片"），则视为同结构，受配额限制
   - **同结构上限**：任何一种结构在整个PPT中使用不得超过3页
6. **新版式强制配额**（打破竖线模块依赖）：
   - ≥8页PPT：Highlight Box / Metric Row / Feature Grid / Chart Bar / Chart Donut / Node Diagram / Split Layout 七种新版式中至少使用 **3种**
   - ≥12页PPT：七种新版式至少使用 **5种**，且 Highlight Box + Metric Row + Feature Grid 三种基础版式每种至少1页
   - 适用场景：Metric Row 替代 KPI Hero 展示数字、Feature Grid 替代竖线模块展示功能、Highlight Box 替代竖线模块展示要点、Chart Bar/Donut 替代文字列表展示数据、Node Diagram 替代 Feature Grid 展示关系、Split Layout 处理5模块排布
7. **版式替换策略**（遇到竖线模块超额时的优先替换方案）：
   - 竖线模块 → Feature Grid（同类内容用图标+文字卡片展示）
   - 竖线模块 → Highlight Box（要点强调用高亮框展示）
   - KPI Hero → Metric Row（数字展示改用无框色线版）
   - 文字列表数据 → Chart Bar / Chart H-Bar（数据对比改用图表）
   - 文字列表占比 → Chart Donut（占比构成改用环形图）
   - Feature Grid层级关系 → Node Diagram（层级/连接关系改用节点图）
   - 5模块强行塞入 → Split Layout（1+4/2+3/左大右4）
8. **动态计数器机制**（生成时实时追踪）：
   - 每页末用注释记录：`<!-- 当前版式: [版式名] / 竖线2列:N / KPI Hero:N / Pipeline:N / Table:N / Chart:N / Node:N / Split:N / 版式种类:N -->`
   - 关键计数器：竖线2列、KPI Hero、Pipeline、Table/Data、Chart（Bar/H-Bar/Donut）、Node Diagram、Split Layout
   - **任一计数器触顶时，必须在注释中给出警告，并在下一页强制切换版式**
   - **前5页不可省略此注释，每页末尾必须有版式计数注释**

9. **叙事锚点规则（Anchor钩子句）**（每页开头必须有"为什么"钩子，P0级强制规则）：
   - **所有内容页**（不含封面/章节分隔/结尾页）的 `slide-body` 开头必须加入 1 行"为什么"钩子，再展示事实——这是每页的内容起点
   - 钩子来自规划表的 `Anchor` 列，使用标准的 **"从/传统/过去 [痛点] → 系统/平台/方案 [解决方案]"** 对比句式
   - 钩子句格式：`<p class="reveal" style="font-size:var(--body-l1);color:var(--text-secondary);line-height:var(--line-height-body);">从[痛点]到[解决方案]，...</p>`
   - 示例：
     ```
     // 好——有钩子
     "传统 Agent 间通过 REST 硬编码调用，无法动态编排 → A2A 协议实现标准化 Agent 发现与任务路由"
     // 好——有钩子
     "从手工Excel权限表到系统化集中管控，平台规模增长300%..."
     // 好——有钩子
     "从Java单体到Python全栈，我们采用前后端分离架构..."
     // 差——纯事实罗列
     "70+ API 端点、16 个模型、3 种协议"
     ```
   - 如果 Anchor 为"无"，则描述"本页模块要解决什么问题"
   - 如果 Anchor 为"待补充"，则描述"预期价值或设计目标"
   - **固化规则**：每页内容区第1行必须为Anchor钩子句，连续2+页以纯名词短语开头（无"为什么"钩子）→ 不合格，必须修复

### ≤3模块竖向排版+侧面绿色块规则（写死）

**当一页只有3个及以下内容模块（卡片/bordered-block/green-card/step-card等）时，必须遵守以下规则：**

1. **禁止横向排列**：3个及以下模块不得使用 grid-3 或横向flex排列（**例外**：2模块竖向排列出现内容溢出时，强制横向排布）
2. **必须竖向排版**：所有模块纵向堆叠，从上到下依次排列
3. **必须加侧面绿色块**：页面采用左右两栏布局（比例 3fr 8fr 或 4fr 7fr），左栏为浅绿底色侧边块，右栏为内容模块竖向堆叠
4. **侧面绿色块必须有文字**：绿色侧边块内必须包含可阅读文字（关键要点/核心数据/总结引用），不得为空色块（空色块=空白）
5. **侧面绿色块样式**：`background: var(--sidebar-bg); padding: clamp(1rem, 2cqw, 2rem); display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;`（色块内文字上下左右居中）
6. **2模块+左侧栏：模块1无竖线**：当页面只有2个模块+左侧栏时，模块1前面不加竖线装饰（无 border-left），仅模块2起可加竖线
7. **右栏模块交替背景色**：3个竖向堆叠的模块必须交替使用背景色填充，形成视觉节奏——
   - 第1个模块：透明背景（默认）
   - 第2个模块：`background: var(--brand-green-ultra)`（极浅绿底，rgba(0,167,88,0.06)）
   - 第3个模块：透明背景（默认）
   - 交替规则：奇数位透明，偶数位极浅绿底；如果模块数>3，继续交替（4=浅绿底，5=透明……）
   - 实施方式：在偶数位模块的 `style` 中添加 `background: var(--brand-green-ultra); border-radius: var(--corner-radius);`
8. **右栏容器居中 + 紧凑间距**：右栏容器使用 `display:flex;flex-direction:column;justify-content:center;gap:clamp(0.3rem,0.6cqw,0.8rem);`，与左栏同步垂直居中。禁止使用 `justify-content:space-between`（会导致钩子句与模块拉开、整体无法居中）
9. **封面页/结尾页豁免**：仅封面页和结尾页可豁免此规则

**侧边块溢出优化规则**（内容溢出时启用）：

当右栏模块内容溢出时，按以下顺序降级字号与间距：

- **模块标题** → `font-size:var(--body-size)`（从 h3-size 降1.5级），`line-height:1.5`
- **模块描述** → `font-size:var(--body-l1)`（从 body-size 降1级），`line-height:1.5`
- **侧边栏标题** → `font-size:var(--body-size)`（从 h3-size 降1.5级）
- **侧边栏列表** → `font-size:var(--body-l2)`（从 body-l1 降1级）
- **模块内距** → 收窄28%：`padding:clamp(0.5rem,0.8cqw,1rem) clamp(0.7rem,1.2cqw,1.4rem)`
- **模块内 gap** → 标题与描述间距 `clamp(0.1rem,0.2cqw,0.3rem)`

**章节分隔页右侧绿色色块填充规则**：

章节分隔页（Section Divider）虽不适用"≤3模块竖向排版"规则，但**必须遵守绿色色块填充规则**：

**色块位置自适应判断**（关键规则）：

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
   - **色块内文字行距**：遵循下文“统一规则（避免重复）”，固定为 `line-height: 1.5`
   - **左栏文字必须垂直+水平居中**：左栏 `justify-content:center; align-items:center`，使文字视觉重心与右侧色块的垂直中轴对齐，brand-rule水平居中。严禁使用 `justify-content:flex-start` 或 `align-items:flex-start`

3. **上下布局（色块在下方）**：
   - 采用上下两栏布局（上方标题区 + 下方色块区）
   - 下方色块全宽填充：`grid-template-rows: auto 1fr` 或 `flex: 1`
   - 下方色块样式：`background: var(--brand-green); padding: clamp(1.5rem, 3cqw, 3rem); width: 100%;`
   - **必须使用品牌绿色（#00A758）**

4. **色块内容**：可包含章节要点预览（3-4条）、核心数据、引用金句、或章节关键词标签云
5. **色块内必须有文字**：不得为空色块（空色块=空白）

**章节分隔页 HTML骨架**详见 [references/layouts.md](references/layouts.md) Layout 2。关键要点：
- 左右布局：内部 grid 容器必须加 `grid-row:1/-1; height:100%`（跨满 slide 三行），否则负边距无法接底
- 左栏 `justify-content:center` 垂直居中，右栏绿色块负边距接顶接底
- 上下布局：内部 flex 容器加 `grid-row:1/-1`，下方色块 `flex:1` 全宽填充

### 绿蓝双色系统（NON-NEGOTIABLE）

**品牌绿（#00A758）为主色，辅助蓝（#024097）为强调色**。奇数位绿、偶数位蓝，逐位置指定，打破均匀感。

辅助蓝色系变量（已在 STYLE_PRESETS.md 定义）：`--accent-navy: #024097` / `--accent-navy-dark: #02306f` / `--accent-navy-soft: #e8edf6` / `--accent-navy-ultra: rgba(2,64,151,0.06)`

**绿蓝交替速查表**（每页独立计数，奇绿偶蓝）：

| 应用场景 | 奇数位 | 偶数位 | 禁止 |
|---------|-------|-------|------|
| KPI / Metric 数字 | `color: var(--brand-green)` | `color: var(--accent-navy)` | text-primary / text-secondary |
| Pipeline Tag 背景 | `background: var(--brand-green)` | `background: var(--accent-navy)` | 全绿 |
| 竖线 border-left（行间） | `3px solid var(--brand-green)` | `3px solid var(--accent-navy)` | 同行混色 |
| ≤3模块竖排竖线 | `3px solid var(--brand-green)` | `3px solid var(--accent-navy)` + `background: var(--brand-green-ultra)` | 横排 |
| Feature Grid 图标圆背景 | `var(--brand-green-soft)` / `var(--brand-green-dark)` 字 | `var(--accent-navy-soft)` / `var(--accent-navy-dark)` 字 | 全绿 |
| Highlight Box 版本 | 绿版：客户/产品类信息 | 蓝版：数据/合规/监管类信息 | 全绿 |
| Metric Row 短装饰线+数字 | 浅绿底(`brand-green-ultra`) + 绿短线(`brand-green`) + 绿数字 | 浅蓝底(`accent-navy-ultra`) + 蓝短线(`accent-navy`) + 蓝数字 | 全绿/禁止border-top |
| Pill Tag | `--brand-green-soft` 底 + `--brand-green-dark` 字 | `--accent-navy-soft` 底 + `--accent-navy-dark` 字 | 彩色 |

**生成后自检**：搜索所有 KPI/数字/Tag 中的 `color: var(--text-primary)` 或 `text-secondary`，如有则替换为 `accent-navy`。

**严禁渐变色（NON-NEGOTIABLE）**：禁止 `linear-gradient`/`radial-gradient`，禁止渐变字体（`background-clip:text + gradient`），禁止毛玻璃/阴影卡片/彩色渐变背景，所有颜色均为纯色。**唯一例外**：`conic-gradient` 用于 Chart Donut（环形图）扇区颜色分区——每个扇区是独立纯色块，相邻扇区颜色不同，这不是渐变效果。

### 七种新模块样式（速查）

> 完整 CSS 实现、布局变体、图表参数 → [references/module-styles.md](references/module-styles.md)

| # | 样式 | 核心特征 | 典型场景 |
|---|------|---------|---------|
| 1 | **Highlight Box** | border-left 3px + 浅底，绿蓝双版 | 要点强调 |
| 2 | **Metric Row** | 无框，顶部2px色线 + 大数字 | 轻量数字展示 |
| 3 | **Feature Grid** | 图标圆 + 标题 + 描述，2x2/3横排/5横排 | 功能特性介绍 |
| 4 | **Chart Bar** | 纯CSS柱状图，绿蓝交替 | 3-6组数据对比 |
| 5 | **Chart H-Bar** | 水平条形图 | 4-6项排名对比 |
| 6 | **Chart Donut** | conic-gradient 环形图 | 3-6段占比 |
| 7 | **Node Diagram** | 自适应圆形节点(min-width+aspect-ratio:1) + SVG连线，支持横向/纵向双变体 | 组织架构/系统关系 |

**附加版式**：Split Layout（Layout 21，5模块分割）和 Comparison Dual（Layout 22，PART标签版双栏对比），详见 [references/layouts.md](references/layouts.md)。

### 新版式使用场景触发器（速查）

> 完整触发条件表 → [references/module-styles.md](references/module-styles.md)

| 内容类型 | 必须使用的版式 | 触发条件 |
|---------|--------------|----------|
| 4+数字指标 | Metric Row | 纯数字+标签，无图 |
| 3-4功能特性 | Feature Grid | 有图标/编号+短描述 |
| 2-4条要点 | Highlight Box | 客户/产品/数据/合规类 |
| 3-6组数据对比 | Chart Bar / H-Bar | 纯数值，有量级差异 |
| 3-6段占比 | Chart Donut | 展示构成比例 |
| 组织架构/关系 | Node Diagram | 有层级/连接关系 |
| **5个模块** | **Split Layout** | 有主次层级差异 |

**规则**：竖线2列模块达3页上限 → 必须用触发器替代版式；KPI Hero 达2页 → 必须用 Metric Row。≥8页用≥3种新版式，≥12页用≥5种。5模块必须用 Split Layout。

### 通用版式微调规则（速查）

> 完整规则（间距控制/居中/均衡/拉伸/行距等）→ [references/layout-rules.md](references/layout-rules.md)

核心约束：
- **header-body间距**：`.slide` 的 `row-gap` 用 `var(--header-body-gap)`（= `var(--content-gap)`，约2cqw），禁止用 `var(--section-gap)`
- **钩子句间距**：`.slide-body` 的 `gap` 用 `var(--element-gap)`（≈1cqw），钩子句加 `.hook-sentence` 类
- **色块对侧居中**：有色块时对侧文字 `justify-content:center`
- **brand-rule水平居中**：容器必须 `align-items:center`
- **双栏内容均衡**：两栏差异 ≤20%
- **多排模块间距**：排间距 > 同行间距，末行贴近底部
- **竖线对齐**：同行等长等宽对齐，行间绿蓝交替
- **混合样式间距**：不同样式区之间用 `var(--section-gap)`
- **竖线模块≥4个**：<4个必须改用无框装饰
- **底板样式规范**：封面/尾页用左白右绿(7fr:4fr)，章节分隔页纯白底板标题居中，内容页纯白
- **禁止横线竖线混用**：同一页面禁止同时出现 border-top 和 border-left 装饰，必须用纯背景卡片替换其中一种
- **上下混合模块间距**：不同模块样式上下排列时，下方模块容器加 `margin-top: var(--content-gap)`（2cqw）

### 模块行数与解释格式规则（速查，P0级）

> 完整规则 → [references/layout-rules.md](references/layout-rules.md)

| 模块数 | 行数 | 解释句数 | 最少字数 | 行距 |
|-------|------|---------|---------|------|
| 1 | ≥8 | ≤5 | ≥120 | 1.85 |
| 2（+左侧栏） | 3-5 | ≤5 | ≥60 | 1.85 |
| 3（+左侧栏） | ≥5 | ≤5 | ≥80 | 1.7 |
| 4+ | 3-5 | ≤3 | ≥50 | 1.6 |

固化：短标签（4字短语）不作为描述；首句必完整句；描述用 `--body-l1`（严禁用 `--subtitle-size` 作为描述字号）。

### 线条布局浅色填充规则（速查，P1级）

> 完整色值明细与禁止场景 → [references/layout-rules.md](references/layout-rules.md)

| 线条 | 填充 | CSS |
|------|------|-----|
| border-left 绿线 | 极浅绿底 | `bg: var(--brand-green-ultra)` |
| border-left 蓝线 | 极浅蓝底 | `bg: var(--accent-navy-ultra)` |
| border-top 绿线 | 极浅绿底 | 同上 |
| border-top 蓝线 | 极浅蓝底 | 同上 |

实施范围：Metric Row / Highlight Box / Two Column / Pipeline / Summary Closing 等所有线装饰布局。禁止场景：dense模式、≤3模块交替背景、Feature Grid卡片。

### 样式使用数量硬约束（P0级强制规则）

**任何单一版式/样式在整个deck中使用不得超过3页（图标页除外）。**

| 约束项 | 限制值 |
|-------|--------|
| 任何单一版式/样式使用页数 | **≤ 3 页** |
| 竖线样式(border-left)页面数 | **≤ 3 页**（图标页除外） |
| 横线装饰(accent bar/brand-rule/border-top)页面数 | **≤ 3 页** |
| 同一页面内的横线条数 | **≤ 1 行** |

**豁免**：表格（`.data-table` / `thead th` / `tr`）中的 `border-top`/`border-bottom` 属于表格结构线，不计入横线装饰限制。表格页可正常使用表头、行分隔线等表格结构线。

**不满足上述条件时，必须选用其他替代样式**：

| 原样式 | 替代样式 | CSS 实现 |
|-------|---------|---------|
| `.brand-rule` 标题横线（无横线的封面/结尾页不计入） | 品牌绿小方块标记 | `<span class="brand-dot" style="display:inline-block;width:clamp(6px,0.6cqw,10px);height:clamp(6px,0.6cqw,10px);background:var(--brand-green);border-radius:1px;vertical-align:middle;margin-right:clamp(4px,0.4cqw,8px);"></span>` |
| `.brand-rule` 标题横线 | 空分隔（仅加大标题与正文间距） | 删除 `.brand-rule` 元素，通过 `margin-bottom` 补偿间距 |
| Metric Row / Tech Stack `border-top` 卡组顶线 | `border-left` 竖线 + 浅底填充 | `border-left:2px solid var(--brand-green);background:var(--brand-green-ultra);border-radius:var(--corner-radius);padding:clamp(0.5rem,1cqw,1rem);` |
| Summary Closing 总结卡顶线 | 无顶线，仅浅底填充 | `background:var(--brand-green-ultra);border-radius:var(--corner-radius);padding:clamp(0.8rem,1.5cqw,1.5rem);` |
| 底部补充块横线（执行引擎/流式输出等） | `border-left` 竖线 | `border-left:2px solid var(--color);background:var(--color-ultra);border-radius:0 var(--corner-radius) var(--corner-radius) 0;padding:clamp(0.6rem,1.2cqw,1.2rem);` |

**横线只允许在这 3 种场景出现**：
1. **封面页** `.brand-rule` 标题装饰横线
2. **Summary Closing 结尾总结页** `.brand-rule` + 总结卡顶线
3. **章节分隔页** 可使用1条 `.brand-rule` 横线

**除上述场景外，其余页面优先使用竖线/brand-dot/浅色填充等替代装饰。**
- 标题下方的 `.brand-rule` 分隔横线
- Metric Row 指标卡的 `border-top` 顶线
- Tech Stack 技术栈卡的 `border-top` 顶线
- 底部补充块的 `border-top` 横线
- Summary 总结卡的 `border-top` 顶线（仅在 Summary Closing 页允许）

### 竖线装饰对齐与文字规则（速查，P1级）

> 完整对齐维度表与混合样式规则 → [references/layout-rules.md](references/layout-rules.md)

核心：同页面内竖线 `border-left-width`/`padding-left` 必须统一；同行竖线严格左对齐+等高；竖线右侧文字 `text-align:left`；行间可混用装饰但同行必须对齐。

### 多模块页面缩减规则（速查，P1级）

> 完整缩减细节 → [references/layout-rules.md](references/layout-rules.md)

4+模块时可缩减至3-5行/模块，优先 grid 多列布局。Big Quote/Section Divider/Closing 不适用此规则。

### 模块质量要求（每个模块必须 ≥2行信息，P1级强制规则）

**每个内容模块的文本信息量不得少于2行可阅读内容。**

| 模块类型 | 必须包含 | 最少信息量 |
|---------|---------|-----------|
| Feature Grid卡片 | 图标(奇绿偶蓝) + 标题(h3) + 描述(≥20字) | 2行（标题+≥1句说明） |
| Highlight Box | 左侧色线(绿蓝交替) + 标题 + 正文描述(≥30字) | 2行（主题+细节） |
| Metric Row | 顶线(奇绿偶蓝) + 大数字 + 指标名称 + 副说明 | 3行（数字+名+副） |
| Pipeline步骤 | 编号圆圈 + 步骤名 + 步骤说明(≥15字) | 2行（步骤名+说明） |
| Comparison对比 | 方案标签 + 方案标题 + ≥3个要点 | 4行（标签+标题+3条） |
| **竖线模块（提升，P1级）** | 左侧竖线 + h3标题(≥4字) + ≥3行正文(≥50字) | **≥4行（标题+≥3行正文）** |
| 表格每行 | 指标名 + ≥2个数据列 | 1行表头+≥2行数据 |

**固化规则**：
- 仅标题+1行描述的卡片不合格，必须展开描述至≥2行
- Feature Grid单个卡片内部使用 `flex;flex-direction:column;gap:clamp(0.1rem,0.3cqw,0.3rem)` 布局，确保标题与描述纵向排列
- Pipeline步骤卡片说明文字必须≥15字，不能只有步骤名
- Pipeline步卡标题字号 ≥ `--subtitle-size`（2.0cqw），描述字号 ≥ `--body-size`（compact下1.25cqw），行距 ≥ 1.6

**模块容器弹性填充规则（通用）**：
所有内容模块容器（不限竖线/非竖线）必须遵守以下弹性规则：
- 在 flex 行/列中的模块：加 `flex:1;display:flex;flex-direction:column;justify-content:center;`
- 在 grid 单元格中的模块：grid子项加 `flex:1;display:flex;flex-direction:column;justify-content:center;` 使其内容可垂直居中
- 无左侧栏2模块页面（Text-Heavy、Highlight Box、Comparison Dual等）：每个模块容器严格执行上述弹性填充，且描述/列表字号 ≥ `--body-l1`（1.40cqw），行距 ≥ 2.0
- 例外：纯文字/引用/图表类模块不强制弹性填充

### 卡片式占比强制约束（P0级硬约束）

**卡片式布局（带边框/背景的卡片页）不得超过总页数的40%，无框版式必须≥60%。**

卡片式版式列表：KPI Hero、Image Grid、Pipeline/Process、Comparison、Table/Data、Feature Grid、Split Layout
无框版式列表：Hero Cover、Section Divider、Big Quote、Text-Heavy、Closing、Highlight Box、Metric Row、Chart Bar、Chart H-Bar、Chart Donut、Node Diagram、Comparison Dual

**强制规则**：
1. 生成前规划表必须计算卡片页比例，超过40%时必须替换部分卡片页为无框版式
2. **连续2页以上出现相同结构的圆角卡片框框=违规**
3. 每2-3页卡片页后，必须接1页无框纯文字/大引用/章节分隔页
4. Phase 5.5 门禁3：卡片式布局 ≤ 40%，否则禁止交付

### 内容密度自适应

- **内容少时**：核心数字放大至80pt（`font-size: clamp(4rem, 8cqw, 8rem)`）放在右下角，与左上标题形成对角呼应
- **内容多时**：删除所有非必要标签背景和边框，仅保留品牌绿左边框作为最小视觉锚点，保持极简

**KPI Hero 双行规范**（6-8个指标时）：

- 排列为 2行×3列 或 2行×4列，每行作为独立视觉单元
- 行间必须添加视觉分隔：`border-top: 1px solid var(--divider)` 分割线 **或** 第二行整体加 `background: var(--bg-secondary)`
- 可在每行左侧添加行标签（如"基础指标"/"协议支持"），字号 `var(--small-size)`，颜色 `var(--brand-green)`，左对齐
- 双行KPI仍遵循绿蓝交替速查表（全局顺序：第1个绿→第2个蓝→第3个绿……，不按行重置）
- 超过8个KPI改用 Metric Row（无框色线版），避免卡片密度过高

### 空间与字数门禁（精简整合，强制执行）

**空间锚点**：
- 纯白页面禁止：任何内容页必须有至少1个品牌绿色元素（绿线/绿底块/绿标题/绿数字）
- 严肃风禁止“大面积纯白 + 细线 + 小字号”的稀疏极简画面

**字数门禁（除封面/章节分隔/结尾）**：
- 内容页/对比页：100-600字
- 数据页（单行4个）：**120-600字**（仅4列数字约80字，必须加底部填充物使之≥120字）
- 数据页（双行6-8个）：120-600字
- 流程页：80-600字

**空白判定门禁**：
- 空白定义：无文字区域即空白（色块无文字、装饰线都算空白）
- 任一方向空白 > 40%：该页不合格

**模块数量→版式选择决策树（NON-NEGOTIABLE）**：

根据模块数量和信息类型，从下表选择版式变体（完整版见 [references/layouts.md](references/layouts.md) I节）：

| 模块数 | 信息类型 | 首选版式 | 备选版式 |
|-------|---------|---------|----------|
| 2 | 要点对比 | Comparison Dual(PART标签版) | Highlight Box 2框 |
| 2 | 要点强调 | Highlight Box 2框横排 | 左绿侧边+2竖排 |
| 2 | 数字指标 | Metric Row 2列 | KPI Hero 2卡 |
| 2 | 图文混排 | Two Column 左文右图 | — |
| 3 | 功能/特性 | Feature Grid 3横排 | Highlight Box 3竖排 |
| 3 | 关系展示 | Node Diagram 3节点 | — |
| 3 | 要点强调 | Highlight Box 3竖排+侧边块 | — |
| 3 | 层级差异 | Split 品字型(1上2下) | — |
| 3 | 数字指标 | Metric Row 3列 | — |
| 4 | 编号/功能 | Feature Grid 2x2编号卡 | Feature Grid 2x2图标卡 |
| 4 | 数字指标 | Metric Row 2×2列 | KPI Hero 2×2卡 |
| 4 | 混合内容 | Metric+Highlight Mix | Split 2+2上下 |
| 4 | 主次分明 | Split 1+3(左大右小) | — |
| 4 | 数据对比 | Chart Bar 4组 | Chart H-Bar 4组 |
| 4 | 排名/进度 | Chart H-Bar 4组 | — |
| **5** | **有1个核心** | **Split 1+4** | — |
| **5** | **两层结构** | **Split 2+3** | — |
| **5** | **编号列表** | **Feature Grid 5横排(compact)** | **Split 1+4** |
| **5** | **占比/构成** | **Chart Donut 5段** | — |
| **5** | **主次+网格** | **Split 左大右4** | — |
| 6 | 功能/特性 | Feature Grid 2x3 | Feature Grid 3×2 |
| 6 | 数字指标 | Metric Row 2x3 | KPI Hero 2x3 |
| 6 | 占比/构成 | Chart Donut 6段 | — |
| 7+ | 密集功能 | Feature Grid 2x4(dense) | Text-Heavy 双栏 |

**规则**：
- **≥3模块禁止单行排布**：任何页面内容模块≥3时不得使用单行排布。3模块必须分2行（如上2下1品字型），4模块用2×2网格，5模块用 Split Layout（1+4/2+3），6模块用 2×3 或 3×2 网格。_例外_：Feature Grid 3横排、图表类（Chart Bar/Donut/H-Bar）可维持单行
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
- **装饰方向一致性（新增，P1级）**：同一页内禁止横线装饰和竖线装饰混用。
  - Metric Row 使用 `border-top` 横线 → 底部填充只能使用横线装饰（`border-top` 色块、纯背景色块、无框数据表），**禁止 `border-left` 竖线**
  - 竖线类版式（Highlight Box / Two Column / Comparison 使用 `border-left`）→ 底部填充只能使用竖线装饰，禁止 `border-top` 横线
  - 具体方案：Metric Row 底部填充改为 `border-top: 2px solid var(--brand-green)` + `background: var(--brand-green-ultra)` 的横线色块，或纯 `background` 色块，禁止使用 `border-left`
- **所有内容页**（封面/结尾除外）：任意模块数≤3且非竖向堆叠的页，必须检查底部空白；超标则执行垂直拉伸填充；模块数≤2且字数<200字时按"内容量不足直接重构"处理

**修复顺序（必须按序）**：
1. 调排版：`line-height` +0.1（最高1.8），必要时提高内容密度（relaxed→normal→compact）
2. 垂直拉伸：按上述拉伸规则处理
3. 加内容：补充说明句、要点解释、或带文字callout（只加色块无效）
4. 重构版式：双栏/竖排/通栏总结；仍不达标则与相邻页合并

### 页面节奏模板（速查）

> 完整 10页/14页 编排模板 → [references/page-templates.md](references/page-templates.md)

**必备页面结构**：≥8页时封面后第2页必须为目录页（Feature Grid 卡片式，**禁止竖线样式**）。≤7页可豁免。

**禁止小短句独占页面**：内容页不得仅1-2句短语；仅 Section Divider / Big Quote / Closing 允许短文字独占。

推荐节奏：每3-4页插入呼吸页，相邻页版式不同，卡片页后接无框页。

### LOGO水印（每页必须，NON-NEGOTIABLE）

**LOGO是品牌VI的硬性要求，缺失LOGO的页面等同于品牌违规。** 以下三种方式必须全部执行：

1. **JS自动添加**：`SlidePresentation.addSlideFooters()` 方法会在每页底部自动添加LOGO（base64图片）+ 页码
2. **生成后强制验证**：生成完成后，必须逐页目视确认LOGO存在且位置一致；缺失则必须在交付前修复
3. **备选手动嵌入**：如果JS方案失效，必须在每个 `<section class="slide">` 内手动嵌入完整LOGO HTML，完整代码见 [references/layouts.md](references/layouts.md) "页脚与LOGO"节。

**LOGO品牌标识规则（NON-NEGOTIABLE）**：
- 不使用通用图标/占位图（如绿叶、地球、抽象图形等）作为LOGO
- 必须使用 `assets/logo.png` 的 base64 图片 + 中英文文字组合（详见 html-template.md 的 `addSlideFooters()`）
- **标准组合格式**：`[LOGO图片] [中宏保险 / MANULIFE-SINOCHEM] [页码]`
- 禁止在LOGO区域使用任意外部图片引用
- 此标准实现已内置在 html-template.md 模板中，无需手动编写

> **验证 base64 有效性（每次修改 assets/logo.png 后必须执行）**：
> 1. 检查 base64 是否以 `iVBORw0KGgo` 开头（PNG 正确文件头）
> 2. 检查 base64 是否以 `JRU5ErkJggg==` 或 `L5CYII=` 等 IEND 标记结尾
> 3. 将 base64 解码后与原始 PNG 文件对比大小（`base64 -d | wc -c`）
> 4. 嵌入后在浏览器中逐页确认图片渲染正常
> 5. **图片显示异常时，检查 base64 数据是否损坏或截断**

### 页码（每页底部右侧）

右下角显示 `01 / 12` 格式页码，使用Manrope等宽数字，1px品牌绿分割线。

---

---

## Phase 4：PPT转换

转换PowerPoint文件时：

1. **提取内容** — 运行 `python scripts/extract-pptx.py <input.pptx> <output_dir>`（需要 `pip install python-pptx`）
2. **确认** — 展示提取的幻灯片标题、内容摘要和图片数量
3. **风格选择** — 进入Phase 2确认风格
4. **生成HTML** — 转换为选定风格，保留所有文字、图片、幻灯片顺序和演讲者备注（作为HTML注释）

---

## Phase 5：交付

1. **清理** — 删除 `.claude-design/slide-previews/`（如果存在）
2. **打开** — 在浏览器中打开HTML文件
3. **总结** — 告知用户：
   - 文件位置、风格名称、幻灯片数量
   - 导航方式：方向键、空格、滚轮/滑动、点击导航点
   - 自定义方式：`:root` CSS变量改颜色、字体链接换排版、`.reveal` 类控制动画
   - 内联编辑：鼠标悬停左上角或按E键进入编辑模式，点击文字编辑，Ctrl+S保存

---

## Phase 5.5：质量自检（交付前强制执行，不可跳过）

交付前，按 [references/checklist.md](references/checklist.md) 逐项自检（P0-P3全部条目）。以下四项为**强制通过门禁**，任何一项不通过则禁止交付：

| 门禁 | 验证内容 | 失败处理 |
|------|---------|---------|
| **门禁1 LOGO** | 每页底部左下角均有 LOGO（base64 图片 + "中宏保险" + "MANULIFE-SINOCHEM" 图文组合），位置统一无偏移 | JS失效时手动嵌入，详见 layouts.md 页脚节 |
| **门禁2 色值** | 底板 `#ffffff`，主色 `#00A758`，无非品牌色板色值 | 搜索所有硬编码色值逐个替换 |
| **门禁3 反AI** | 卡片式布局 ≤ 总页数40%，无连续3页同结构，穿插无框页 | 调整版式分配后重新生成 |
| **门禁4 无重叠** | 1280x720视口下无文字/图片/LOGO重叠，无元素溢出边界 | 拆分内容到新页，禁止靠缩小字号硬塞 |

**版式多样性自检（同时执行）**：列出所有幻灯片版式类型，确认满足 [references/layout-lock.md](references/layout-lock.md) 硬约束（无连续3页同版式 / ≥8页有≥6种版式 / 每3-4页有呼吸页）。不满足则调整后重新生成。

**门禁5 — 叙事与结构**：
- 目录页检查（≥8页时封面后第2页必须有目录页，≤7页豁免）
- 无小短句独占页（章节分隔/大引用/结尾除外）
- 检查每个内容页的开始句是否是"为什么"钩子（对比/问题→方案/定位陈述）
- 连续 2+ 页以纯名词短语开头（无"为什么"钩子）→ **FAILED**
- 通过条件：至少 70% 的内容页开头有"为什么"钩子
- 失败处理：为不通过页面重写开头，在事实前加上 1 行"为什么"钩子，使用规划表 Anchor 列的值

**门禁6 — 版式计数注释**：
- 每页末尾必须包含版式计数注释（格式：`<!-- 当前版式: XXX / 竖线2列:N / KPI Hero:N / Pipeline:N / Table:N / 版式种类:N -->`）
- 缺失注释的页面 → 重新生成添加
- 通过条件：100% 页面（含封面/过渡/结尾）都有注释

**门禁7 — 标题断行美观**：
- **单行优先原则（新增，最高优先级）**：
  - ≤10个中文字符的内容页标题，**禁止**手动加 `<br>` 强制分两行。如"平台核心功能模块"（7字）、"平台建设里程碑"（7字）、"平台运营关键指标"（8字）、"新旧平台能力对比"（8字）等，保持单行
  - 封面页标题（`var(--hero-size)` 6.4cqw）仅当 ≥12字时才分两行
  - 中英混排标题如 "三级审批与SLA保障"（9字）、"部署架构与DevOps"（8字）——一行排得下，禁止 `<br>`
  - 仅当标题 ≥11字且行宽确实不够时，才在语义边界插入 `<br>`
  - 中文标题字数包括标点（如"三级审批与SLA保障"=9字）
- 检查每页 `h1`/`h2`/`h3` 标题的换行情况
- 禁止任何标题出现单字行（如"审计与合规体"+"系"→单字"系"行为不合格）
- 两行标题字数差必须≤3字（禁止一行满一行空的不均匀断行）
- 断点必须在语义边界（中文短语边界 / 中英混排边界 / 标点后），禁止在词中断裂
- 标题超过两行必须精简（≤2行）
- 通过条件：100% 标题满足上述规则
- 失败处理：如果标题≤10字但被强制分两行，移除 `<br>` 恢复单行；如果≥11字确实需要分两行，在语义边界插入 `<br>` 手动断行

### 生成后自检清单（15项快速验证）

在提交前逐项核查，全部通过方可交付：

**CSS 正确性**
- □ 1. CSS 顶部有 `* { margin:0; padding:0; box-sizing:border-box; }` 通用重置
- □ 2. 所有字号使用 `cqw + clamp()`，无裸 px/rem
- □ 3. `.deck` 已隐藏滚动条（`scrollbar-width: none` + `::-webkit-scrollbar { display: none }`）
- □ 4. 内容页无 `border-top`（仅封面/章节分隔/结尾可用）
- □ 5. 竖线模块 ≤3页（超出的已替换为 Feature Grid / 纯文字 / 左绿侧边栏）

**布局正确性**
- □ 6. 1280×720 最小视口下无内容溢出
- □ 7. 相邻页无重复版式
- □ 8. 内容页模块数 ≥2（封面/过渡/结尾除外）
- □ 9. 卡片式布局 ≤ 总页数 × 40%
- □ 10. 有框/无框页交替排布

**品牌规范**
- □ 11. LOGO 显示正常（文字版 或 经验证的 base64 PNG）
- □ 12. 颜色奇绿偶蓝交替
- □ 13. 左白右绿结尾页文字居中

**功能完整性**
- □ 14. 键盘翻页（↑↓/PageUp/PageDown）、触摸翻页、导航点均可用
- □ 15. 每页末尾有版式计数注释

### 常见质量缺陷与修复（Troubleshooting）

| # | 缺陷 | 来源 | 修复方案 |
|---|------|------|---------|
| 1 | **缺少Anchor钩子句** | 内容页开头的"为什么"钩子缺失 | 每页第1行必须加"从...到..."锚点句 |
| 2 | **缺少版式注释** | 页面末尾计数注释缺失，常见于前5页 | 每页末尾加 `<!-- 当前版式: ... -->` |
| 3 | **相邻页版式重复** | 相邻2页使用了相同版式 | 检查规划表，强制不同版式交替 |
| 4 | **模块描述少于2行** | 部分卡片仅标题+1行描述 | 展开描述至≥20字，≥2行信息 |
| 5 | **≤3模块横向排列** | 3个及以下模块未用竖向+左绿侧边 | 改为竖向 + 左侧绿边块(3fr:8fr) |
| 6 | **竖线2列超过3页** | 累计超标，常见于长篇PPT | 用 Highlight Box 或 Feature Grid 替换超出的页 |
| 7 | **颜色非绿蓝交替** | 偶见全绿或随机切换颜色 | 强制奇绿偶蓝规则，逐项检查 |
| 8 | **字体未用cqw** | 偶见px/rem固定值 | 替换为 cqw + clamp() |
| 9 | **卡片式占比>40%** | 容易超标，特别是Feature Grid+Table组合 | 用无框版式替换部分卡片页 |
| 10 | **页脚缺失/LOGO错位** | JS未加载或slide-footer冲突 | 检查 `addSlideFooters()` 调用 |
| 11 | **缺少目录页** | ≥8页PPT无目录页 | 封面后第2页补目录页（Feature Grid 卡片式，禁止竖线样式） |
| 12 | **小短句独占页面** | 内容页仅1-2行短文字 | 合并到相邻页或扩展为完整内容页 |
| 13 | **≥3模块单行排布** | 4-6个模块排为一行（如4指标一行、4流程卡一行） | 改为2×2/2×3网格，禁用 `repeat(4,1fr)`/单行flex |
| 14 | **横线竖线同页混用** | 同一页面同时出现 border-top 和 border-left 模块样式 | 将其中一种改为纯背景卡片，或改为同一线方向 |

---

## Phase 5.6：体量优化（交付前执行）

在不破坏视觉与交互的前提下，必须进行体量压缩：

1. **样式去重**：合并重复内联样式，优先抽为共享 class；删除未使用CSS
2. **脚本去重**：删除无调用函数、重复监听器、冗余状态变量
3. **资源控制**：
   - 优先复用单一LOGO资源（避免多处重复base64）
   - 图片先压缩再嵌入，避免无损大图直接内联
4. **结构瘦身**：删除无语义空容器、重复注释、无效占位节点
5. **交付指标**（建议）：
   - 无图片场景：HTML优先控制在 600KB 内
   - 有图片场景：优先控制在 2.5MB 内（单图尽量 < 300KB）

> 体量优化后必须回跑 Phase 5.5 四项门禁，确保“轻量化”不引入回归。

---

## Phase 6：分享与导出（可选）

交付后询问用户是否需要分享演示文稿。选项：

- **部署到URL** — `bash scripts/deploy.sh <path>`（Vercel 免费托管，任何设备可访问）
- **导出PPTX** — `bash scripts/export-pptx.sh <path> [output.pptx]`（可选 `--compact` 加速）
- **导出PDF** — `bash scripts/export-pdf.sh <path> [output.pdf]`（静态快照，不含动画）
- **不需要** — 直接交付 HTML 文件

> 首次运行 PPTX/PDF 需下载 Chromium（~150MB）。各脚本的详细说明、限制与注意事项见各脚本文件注释头。

---

## 支持文件

| 文件 | 用途 | 何时读取 |
|------|------|---------|
| [STYLE_PRESETS.md](STYLE_PRESETS.md) | 四风格色值、Canvas CSS、自适应字号体系 | Phase 2-3（风格确认与生成） |
| [viewport-base.css](viewport-base.css) | 必须包含的响应式CSS | Phase 3（生成） |
| [html-template.md](html-template.md) | HTML架构、JS功能、代码质量标准 | Phase 3（生成） |
| [animation-patterns.md](animation-patterns.md) | 四风格动效参考 | Phase 3（生成） |
| [references/layouts.md](references/layouts.md) | 18种版式骨架库（含封面变体/结尾变体/混合页/LOGO备用代码，直接粘贴） | Phase 3（版式选择） |
| [references/typography-rules.md](references/typography-rules.md) | 完整字号体系、行距标准、比例约束、大标题分档、图文协调 | Phase 3（字号排版） |
| [references/module-styles.md](references/module-styles.md) | 七种新模块样式CSS实现、Feature Grid布局变体、场景触发器 | Phase 3（样式选择） |
| [references/layout-rules.md](references/layout-rules.md) | 微调规则、模块行数格式、线条浅色填充、竖线对齐、多模块缩减 | Phase 3（排版） |
| [references/page-templates.md](references/page-templates.md) | 必备页面结构、小短句禁止规则、10页/14页编排模板 | Phase 3（版式编排） |
| [references/layout-lock.md](references/layout-lock.md) | 版式多样性硬约束 | Phase 5.5（校验） |
| [references/checklist.md](references/checklist.md) | P0-P3质量自检清单 | Phase 5.5（自检） |
| [scripts/extract-pptx.py](scripts/extract-pptx.py) | PPT内容提取脚本 | Phase 4（转换） |
| [scripts/deploy.sh](scripts/deploy.sh) | 部署到Vercel | Phase 6A（部署） |
| [scripts/export-pptx.sh](scripts/export-pptx.sh) | 导出为可编辑PPTX | Phase 6B（PPTX导出） |
| [scripts/export-pdf.sh](scripts/export-pdf.sh) | 导出为PDF | Phase 6C（PDF导出） |
