---
name: frontend-slides
description: 企业级PPT生成技能——白绿品牌风格，支持严肃/商业办公/温柔/活泼四种风格切换，智能自适应排版，适用于汇报、培训、宣讲、制度宣导等全办公场景。当用户需要制作演示文稿、转换PPT、或创建演讲幻灯片时使用。
---

# 企业级PPT生成技能

生成零依赖、单文件HTML演示文稿，严格遵循企业品牌VI体系，支持四种风格切换与智能自适应排版。

## 品牌硬约束（7条 NON-NEGOTIABLE）

以下规则在任何风格、任何场景下均不可违反：

1. **16:9纯白底板** — 页面固定16:9宽屏比例，整体采用纯白色底板（#ffffff），严禁深色背景、渐变底色
2. **品牌绿主色调** — 全程以企业专属绿色（#00A758）作为品牌主色调，搭配浅绿（#e6f5ed）、浅灰（#f5f6f8）、深灰（#5a6b60）、黑色（#0f1a13）作为辅助色，严禁高饱和杂色、花哨渐变、撞色配色
3. **固定LOGO位置** — 每一页必须在固定统一位置放置公司LOGO，LOGO尺寸、摆放位置全程保持不变，不得随意改动、偏移或省略
4. **商务无衬线字体** — 全篇统一使用商务简约无衬线字体（Noto Sans SC + Manrope），禁止艺术字、手写体、卡通花体及各类特效装饰字体
5. **字号行距布局自适应** — 标题字号、正文字号、行间距、段间距、页面边距与模块布局不设置固定数值，需根据每页文案内容多少智能自适应调节，做到层级分明、不拥挤、不空洞
6. **四风格仅差异于细节** — 严肃/商业办公/温柔/活泼四种风格仅在圆角弧度、装饰元素、留白松紧、版式细节做差异化区分，不得更改底色、主色、LOGO规范
7. **文字配色规范** — 大标题可用品牌绿，小标题、正文统一用深灰或黑色，禁止彩色文字杂乱堆砌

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
6. **版式多样** — 禁止连续3页使用同种版式，每3-4页插入呼吸页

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

**当生成或编辑时，审计所有 `clamp()`、`min()`、`max()` 和裸长度值，将 `vw`/`vh` 替换为 `cqw`/`cqh`。唯一例外是 `.deck-shell` 自身正确使用 `vw`/`vh`。**

### 内容密度上限

| 幻灯片类型 | 推荐内容量 | 最大内容量（不得超出） |
|-----------|-----------|-------------------|
| 封面页 | 1主标题 + 1副标题 + 标签语 | 1主标题 + 1副标题 + 标签语 + 1行日期/部门 |
| 内容页 | 1标题 + 5-8要点 或 1标题 + 3-4段落 | 1标题 + 10要点（必须分2栏） 或 1标题 + 5段落 |
| 数据页 | 1标题 + 4-6 KPI卡片 | 1标题 + 8 KPI卡片（必须2x4网格） |
| 对比页 | 1标题 + 左右各4-6要点 | 1标题 + 左右各7要点 |
| 流程页 | 1标题 + 4-6步骤 | 1标题 + 8步骤（必须2行排列） |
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

**关键要求：**

- 单一自包含HTML文件，所有CSS/JS内联
- 包含viewport-base.css完整内容到 `<style>` 块
- 包含STYLE_PRESETS.md中对应风格的Canvas CSS
- 字体：Noto Sans SC + Manrope（Google Fonts），**严禁**系统字体
- 所有尺寸使用cqw/cqh + clamp()，**严禁裸固定** px/rem（允许在 `clamp()`/`min()`/`max()` 中作为上下限边界值）
- 每个section需要清晰的 `/* === 段落名称 === */` 注释

### 自适应字号策略

**字号体系（写死，所有风格共用，实际CSS值以 viewport-base.css 和 STYLE_PRESETS.md 为准）**：

| 变量 | 值 | 等效视觉参考 |
|------|-----|------------|
| --stat-size | clamp(2.5rem, 2.85cqw, 5.5rem) | ≈79px 大数字/KPI |
| --content-title-size | clamp(2.2rem, 2.6cqw, 4.5rem) | ≈72px 内容页标题（冻结） |
| --title-size | clamp(2.1rem, 2.5cqw, 4.2rem) | ≈69px 基础标题参考值 |
| --h2-size | clamp(1.9rem, 2.35cqw, 3.7rem) | ≈65px 二级标题 |
| --h3-size | clamp(1.75rem, 2.15cqw, 3.4rem) | ≈59px 三级标题（模块标题改用--h2-size） |
| --subtitle-size | clamp(1.6rem, 2.0cqw, 3.2rem) | ≈55px 副标题/强调 |
| --body-size | clamp(1.4rem, 1.75cqw, 2.8rem) | ≈48px 正文 |
| --body-l1 | clamp(1.1rem, 1.40cqw, 2.2rem) | ≈39px 一级正文 |
| --body-l2 | clamp(0.95rem, 1.05cqw, 1.6rem) | ≈29px 二级正文 |
| --small-size | clamp(0.85rem, 0.90cqw, 1.35rem) | ≈25px 注释/标签 |

**中文行距标准（NON-NEGOTIABLE）**：
- --line-height-title: **1.5**（标题紧凑，中文方块字视觉面积大，不宜过松）
- --line-height-body: **1.7**（正文标准，中文排版黄金区间1.6-1.8）
- --line-height-tight: **1.6**（紧凑排版，列表/表格内使用）
- 严肃风(紧凑): body=1.6, tight=1.5
- 温柔风(宽松): body=1.85, tight=1.7
- 严禁使用2.5以上的行距，中文2.5+会导致行间空白过大、页面溢出

**字号比例硬约束**：
- 相邻字号层级cqw差值不超过1.0，确保平滑过渡无断崖
- 标题字号 / 正文字号比例必须在 **1.5~2.5倍** 之间，禁止出现3倍以上悬殊差距
- 正文最小不得小于0.9rem（约14.4px），禁止出现难以阅读的细小文字；--small-size（注释/标签）最低允许0.85rem
- font-weight 禁止使用200/300（极细体），正文最低400，标题最低500
- 任何字号不得在1280px视口下渲染为小于14px的物理像素
- 字号必须使用预定义CSS变量（--title-size/--h2-size/--h3-size/--subtitle-size/--body-size/--body-l1/--body-l2/--small-size/--stat-size），禁止直接写clamp()或固定px值
- **严禁在内容页使用.h-hero类（6.4cqw≈82px），.h-hero仅限封面页使用**
- **内容页标题必须使用 `--title-size` 变量（见上表），严禁使用 `.h-hero` 类**

**内容页非封面标题字号规则（NON-NEGOTIABLE）**：
- 所有非封面页标题（含内容页h2、章节分隔页h2、结尾页h2等）使用 `--content-title-size`（2.6cqw，冻结不变）
- 章节分隔页标题保持 `5.2cqw` 不变
- 封面页标题保持 `6.4cqw` 不变
- 结尾页标题保持 `5.2cqw` 不变
- h3标题保持 `--h3-size`（已+2.5级）

**模块内容字号规则（NON-NEGOTIABLE）**：

**内容页字号分配**：

| 元素 | 字号变量 | cqw值 | 说明 |
|------|---------|------|------|
| 页面标题 | `--content-title-size` | 2.6cqw | 冻结不变 |
| 模块标题(h3) | `--h2-size` | 2.35cqw | 比原h3大1级 |
| 模块描述/解释 | `--subtitle-size` | 2.0cqw | 注释同字号 |
| 模块注释 | `--subtitle-size` | 2.0cqw | 与解释同字号，颜色不变 |
| 钩子句 | `--body-l1` | 1.40cqw | 不变 |
| 模块图标 | 适量变大 | — | 比默认大1-2cqw |

- **模块注释字号 = 解释字号**（`--subtitle-size`），颜色不变（注释保持 `var(--text-secondary)` 或 `var(--brand-green-dark)` 等原色）
- **≤3模块页面**和**4+模块页面**统一使用上述字号，不再区分模块数量的字号策略
- **例外**：hook句子保持 `--body-l1` 不变，标签栏文字保持 `--small-size` 不变
- h3标题本身升级为 `--h2-size`（2.35cqw），与原h3拉开层级
- 仅模块内的 `p`/`span`/`li` 等描述性文字受此规则影响

**目录页字号规则**：
- 标题：`--content-title-size`（2.6cqw）
- 非标题文字：`--subtitle-size`（2.0cqw，+2.5级）

**封面/结尾/章节分隔页字号规则**：
- 标题：6.4cqw（封面）/ 5.2cqw（章节分隔/结尾）
- 非标题文字：`--h2-size`（2.35cqw，=内容页注释+2级）
- 章节分隔页标题在左侧白板区域内垂直居中

**封面页标题字号规范**（最高优先级，NON-NEGOTIABLE）：

| 页面类型 | 标题字号 | 说明 |
|---------|---------|------|
| **封面页标题** | `6.4cqw` | 最大字号，视觉焦点，使用 `.h-hero` 类 |

**规则**：
1. 封面页标题**必须**使用 `6.4cqw`，对应 CSS 类 `.h-hero`
2. **严禁**在封面页使用 2.1cqw 或更小的内容页字号
3. 如果封面页标题是中文短标题（≤8字），直接用 6.4cqw，不要套用内容页分档表

**章节分隔页 vs 结尾页标题字号**：

| 页面类型 | 标题字号 | 说明 |
|---------|---------|------|
| 章节分隔页标题 | `5.2cqw` | **比封面页小2号**，保持层级差异 |
| 结尾页标题 | `5.2cqw` | 与章节分隔页同级 |

**规则**：章节分隔页/结尾页必须降级至 5.2cqw，严禁使用 5.8cqw 或 6.4cqw。

**内容页中文大标题分档**（仅适用于内容页，封面页/章节分隔页/结尾页不适用）：

| 标题形态 | 推荐字号 | 适用场景 |
|---------| ---------|---------|
| 1行，≤8个中文字符 | `2.1cqw` | 内容页标题 |
| 2行，每行≤8个中文字符 | `1.85cqw` | 内容页长标题 |
| 2行，任一行9-12个中文字符 | `1.65cqw` | 内容页超长标题 |
| 3行或更长 | 优先改写标题；不得已时用 `1.4cqw` | 内容页多行标题 |

**规则**：此表**仅适用于内容页**，封面页必须用 6.4cqw，章节分隔页必须用 5.2cqw。

**正文字号自适应规则**：

- 内容少（≤4条要点）：正文偏大，留白充足，用浅绿底色块填充空间
- 内容标准（5-8条要点）：正文标准，留白均衡
- 内容多（9-10条要点）：正文偏小，分栏排列，行距收紧
- 内容密集（11-14条要点）：正文最小，必须2-3栏排列，删除装饰仅保留绿左边框

**图片与文字字号协调规则**：

| 场景 | 规则 | 示例 |
|------|------|------|
| 图片 + 说明文字 | 说明文字字号 ≥ 图片标题字号 - 1级 | 图片标题用 --body-size，说明文字最小 --body-l1 |
| 图片 + 段落文字 | 段落文字字号 ≥ 图片相关文字 - 1级 | 图片旁边正文用 --body-size，其他文字最小 --body-l1 |
| 多图排版 | 所有文字字号不得小于最小图片说明 - 1级 | 最小图片说明用 --body-l1，全页文字最小 --body-l2 |

**规则**：
1. 图片相关文字（标题/说明/标注）是视觉锚点，其他文字不得与其产生过大字号落差
2. 字号层级差值最大为 1 级（如 body-size → body-l1 可以，body-size → small-size 不行）
3. 确保图文混排时的视觉平衡，避免文字“配不上”图片
4. 如果页面无图片，此规则不适用

**行间距**：标题 `line-height: 1.4-1.5`，正文 `line-height: 1.6-1.85`，根据内容密度微调。中文方块字视觉面积大于英文同字号，行距超过1.9会导致行间空白失控、内容溢出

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
8. **封面页/结尾页豁免**：仅封面页和结尾页可豁免此规则

**章节分隔页右侧绿色色块填充规则**：

章节分隔页（Section Divider）虽不适用"≤3模块竖向排版"规则，但**必须遵守绿色色块填充规则**：

**色块位置自适应判断**（关键规则）：

1. **判断左侧文字区域宽度**：
   - 左侧文字版（标题+描述）宽度 < PPT宽度的50% → **色块放下方**（上下布局）
   - 左侧文字版宽度 ≥ PPT宽度的50% → **色块放右侧**（左右布局）

2. **左右布局（色块在右侧）**：
   - 采用左右两栏布局（比例 7fr 4fr 或 8fr 3fr）
   - **内部容器必须跨满 slide 全高**：`.slide` 的 CSS grid 为 `auto 1fr auto`（三行），章节分隔页的唯一子容器默认只占第一行——必须加 `grid-row:1/-1; height:100%` 强制跨满三行，否则负边距无法接底
   - **右侧色块必须从页面顶部边缘延伸到底部边缘**：由于 `.slide` 自带 `padding`，仅靠 `height: 100%` 无法填满色块上下空白——必须使用**负边距突破 slide padding**。`margin-bottom` 必须与 `.slide` 的 `padding-bottom` 一致，统一使用 `--footer-height` 变量：
     ```
     margin-top: calc(-1 * var(--slide-padding));
     margin-right: calc(-1 * var(--slide-padding));
     margin-bottom: calc(-1 * (var(--slide-padding) + var(--footer-height)));
     ```
   - 禁止右侧色块只占一小块高度（如只占50%高度=违规）
   - 右侧色块样式：`background: var(--brand-green); margin-top: calc(-1 * var(--slide-padding)); margin-right: calc(-1 * var(--slide-padding)); margin-bottom: calc(-1 * (var(--slide-padding) + var(--footer-height))); padding: clamp(1.5rem, 3cqw, 3rem); display: flex; flex-direction: column; justify-content: center;`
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
| Metric Row 顶线+数字 | `border-top: 2px solid var(--brand-green)` | `border-top: 2px solid var(--accent-navy)` | 全绿 |
| Pill Tag | `--brand-green-soft` 底 + `--brand-green-dark` 字 | `--accent-navy-soft` 底 + `--accent-navy-dark` 字 | 彩色 |

**生成后自检**：搜索所有 KPI/数字/Tag 中的 `color: var(--text-primary)` 或 `text-secondary`，如有则替换为 `accent-navy`。

**严禁渐变色（NON-NEGOTIABLE）**：禁止 `linear-gradient`/`radial-gradient`，禁止渐变字体（`background-clip:text + gradient`），禁止毛玻璃/阴影卡片/彩色渐变背景，所有颜色均为纯色。**唯一例外**：`conic-gradient` 用于 Chart Donut（环形图）扇区颜色分区——每个扇区是独立纯色块，相邻扇区颜色不同，这不是渐变效果。

### 七种新模块样式

除原有12种版式外，还有7种新模块样式（Layout 13-22），其中 Layout 13-16 已有骨架，Layout 17-22 为新增图表/关系/分割/对比样式，共计22种版式变体：

1. **Highlight Box（高亮框）**：`border-left:3px` + 极浅底色的信息强调框，绿蓝双版——
   - 绿色版：`border-left: 3px solid var(--brand-green); background: var(--brand-green-ultra);` → 用于客户/产品类信息
   - 蓝色版：`border-left: 3px solid var(--accent-navy); background: var(--accent-navy-ultra);` → 用于数据/合规/监管类信息
   - 内部文字：绿色版 `color: var(--brand-green-dark); font-weight: 500`，蓝色版 `color: var(--accent-navy-dark); font-weight: 500`
   - 圆角：右侧两角 `border-radius: 0 var(--corner-radius) var(--corner-radius) 0`

2. **Metric Row（无框大数字横排）**：比 KPI Hero 更轻量的数字展示——
   - 无卡片边框，仅顶部2px色线 + 大数字 + 标签 + 副标签
   - 色线绿蓝交替：奇数位 `border-top: 2px solid var(--brand-green)`，偶数位 `border-top: 2px solid var(--accent-navy)`
   - 数字颜色跟随色线：奇数 `color: var(--brand-green)`，偶数 `color: var(--accent-navy)`
   - 数字字号：`font-size: clamp(1.2rem, 2.3cqw, 2.7rem); font-weight: 800`
   - 布局：`display:grid; grid-template-columns:repeat(4,1fr); gap:clamp(0.5rem,1cqw,1.5rem);`

3. **Feature Grid（图标+文字卡片）**：左图标+右文字的功能展示卡片——
   - 图标圆：`width/height: clamp(36px,3.6cqw,52px); border-radius:10px; display:flex; align-items:center; justify-content:center;`
   - 图标圆颜色交替：奇数 `background:var(--brand-green-soft); color:var(--brand-green-dark)`，偶数 `background:var(--accent-navy-soft); color:var(--accent-navy-dark)`
   - 卡片：`background:var(--bg-secondary); border:1px solid var(--divider); border-radius:var(--corner-radius); padding:clamp(0.9rem,1.6cqw,1.8rem); display:flex; gap:clamp(0.6rem,1cqw,1.2rem); align-items:flex-start;`
   - 布局变体（按卡片数量选择）：

| 卡片数量 | grid布局 | 图标尺寸 | 内距调整 | 描述字号 |
|--------|---------|---------|---------|---------|
| 3个 | `repeat(3,1fr)` 横排 | `clamp(36px,3.6cqw,52px)` | 标准 | `var(--small-size)` |
| 4个 | `1fr 1fr`（2x2） | `clamp(36px,3.6cqw,52px)` | 标准 | `var(--small-size)` |
| **5个** | **`repeat(5,1fr)` 横排（`data-density="compact"`）** | **`clamp(28px,2.8cqw,40px)`** | **`clamp(0.6rem,1cqw,1.2rem)`** | **`var(--body-l2)`** |
| 6个 | `1fr 1fr`（2x3，`data-density="compact"`）| `clamp(32px,3.2cqw,46px)` | `clamp(0.7rem,1.2cqw,1.4rem)` | `var(--body-l2)` |
| 8个 | `1fr 1fr`（2x4，`data-density="compact" data-content-amount="dense"`）| `clamp(28px,2.8cqw,40px)` | `clamp(0.6rem,1cqw,1.2rem)` | `var(--body-l2)` |

4. **Chart Bar（纯CSS柱状图）** — Layout 17：垂直柱状图，用于3-6组数据对比——
   - 柱体绿蓝交替（奇绿偶蓝），高度用百分比表示数据比例
   - 容器：`display:flex; align-items:flex-end; gap:clamp(1rem,2cqw,2rem);`
   - 柱体：`max-width:clamp(40px,6cqw,80px); border-radius:var(--corner-radius) var(--corner-radius) 0 0;`
   - 柱顶数值标注 + 底部标签（`var(--small-size)`）+ 底部趋势色块（仅 `border-top` 横线，禁止竖线）

5. **Chart Horizontal Bar（水平条形图）** — Layout 18：用于4-6项排名/进度对比——
   - 条形绿蓝交替，`width:X%` 表示数据比例
   - 行结构：`display:flex; align-items:center; gap:clamp(0.5rem,1cqw,1rem);`
   - 标签区固定宽度 `clamp(60px,10cqw,120px)`，条形高度 `clamp(20px,3cqh,36px)`
   - 百分比数值右对齐，颜色跟随条形色

6. **Chart Donut（环形图/饼图）** — Layout 19：纯CSS `conic-gradient` 实现，用于3-6段占比展示——
   - 色板循环：`--brand-green` → `--accent-navy` → `--brand-green-dark` → `--accent-navy-dark` → `--text-secondary`
   - 3段用前3色，4段用前4色，5-6段用全部+复用浅色版
   - 环形孔中心显示总计数字
   - 图例：色块(16px方) + 标签 + 百分比（`font-weight:600`）
   - **特别注意**：conic-gradient 用于扇区颜色分区（纯色块），不是渐变效果。每个扇区是独立纯色，相邻扇区颜色不同——这**不违反**“严禁渐变色”规则

7. **Node Diagram（节点关系图）** — Layout 20：圆形节点+连线，用于组织架构/系统关系——
   - 中心圆：`background:var(--brand-green); color:#fff; width:clamp(80px,12cqw,160px); border-radius:50%;`
   - 下级圆：`background:var(--accent-navy-soft); border:2px solid var(--accent-navy);`（绿蓝交替）
   - 下级圆尺寸：`width:clamp(60px,8cqw,100px); border-radius:50%;`
   - 连线：SVG `<line>` 或 `<path>`，颜色 `var(--divider)`，宽度1px
   - 变体：3节点(1+2)、4节点(1+3)、6节点(无中心2x3)
   - 节点内文字简短(≤4字)，详细说明放图例区

**Split Layout（分割布局）** — Layout 21 和 **Comparison Dual（PART标签版双栏对比）** — Layout 22 是版式骨架变体，详见 [references/layouts.md](references/layouts.md)。Split Layout 填补了5模块排布空白，Comparison Dual 提供比 Comparison 更明确的双栏视觉区分。

### 新版式使用场景触发器（遇到以下内容类型时必须使用）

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
- 当 KPI Hero 计数已达2页上限时，**必须**使用 Metric Row 替代
- ≥8页PPT必须使用≥3种新版式，≥12页PPT必须≥5种新版式都使用
- **5模块页面必须使用 Split Layout（Layout 21），不得强行塞入 Feature Grid 或竖线模块**

> 统一规则（避免重复）：深色块内文字行距固定 1.5；brand-rule 在深色背景必须加 `.on-dark`；同行同色、行间按绿蓝交替。

### 通用版式微调规则

以下规则适用于所有内容页，确保视觉层级分明、节奏舒适：

0. **header-body间距控制**（新增，P1级）：
   - `.slide` 使用 `grid-template-rows: auto 1fr auto` 时，`row-gap` 必须设为 `var(--content-gap)`（约 2cqw），**禁止使用 `var(--section-gap)`（约 4cqw）**，否则标题与正文之间出现大段空白
   - 具体实施：`.slide` CSS 的 `row-gap` 引用 `var(--header-body-gap)`（= `var(--content-gap)`），不要直接写 `var(--section-gap)`
   - 示例：`.slide { display: grid; grid-template-rows: auto 1fr auto; row-gap: var(--header-body-gap); ... }`
   - 四风格密度异常规则：若非 content-gap 不足以区分层级，最多用到 `clamp(0.5rem, 1.5cqw, 1.5rem)`

0.5 **钩子句与正文内容间距控制**（修正，P1级）：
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

1. **色块对侧文字垂直居中**：当页面一侧有色块（浅绿侧边块/深绿分隔块），另一侧的文字内容必须 `justify-content:center` 垂直居中，使文字的垂直中轴与色块的垂直中轴对齐。严禁文字顶部对齐后留出大片底部空白
2. **brand-rule水平居中强制**：任何包含 `.brand-rule` 的 `flex-direction:column` 容器，必须同时声明 `align-items:center`。brand-rule为 `inline-flex`，仅靠 `justify-content:center` 只能垂直居中，无法水平居中——遗漏 `align-items:center` 会导致绿条+灰尾装饰线整体偏左，视觉失衡
3. **双栏内容密度均衡**：左右双栏布局时，两栏内容量（要点数/段落数）差异不得超过20%。若一侧内容明显偏少（导致悬空留白），应①补充callout块 ②调整段落长度 ③改用竖向堆叠版式（Highlight Box/Pipeline）。差异超20%的页面必须重构
4. **多排模块行间距增大+末行贴近底部**：同一页面出现≥2排模块时，必须遵守——
   - **排间距 > 同行内模块间距**：`row-gap: var(--section-gap); column-gap: var(--content-gap);`，禁止行列间距相同
   - **末行贴近页面底部**：多排模块的容器使用 `display:flex; flex-direction:column; justify-content:space-between`，使最后一行内容自动贴近页面底部。禁止末行与页面底边之间留出大面积空白
5. **竖线对齐+等长+行间颜色交替**：模块使用 `border-left` 竖线时，必须遵守以下子规则——
   - **对齐与等长**：同一行内所有模块的竖线必须严格左对齐（相同 `border-left-width` + 相同 `padding-left`），使用 `align-items:stretch` 让同行模块等高，竖线从模块顶部延伸至底部
   - **行内统一色**：同一行所有模块竖线使用同一颜色，禁止同行混色
   - **行间颜色交替**：奇数行绿、偶数行蓝，详见"绿蓝交替速查表"
6. **混合展示方式间距增大**：当同一页使用≥2种模块展示方式（如无框文字+竖线框、卡片+绿线分割等），**不同样式区域之间的间距必须使用 `var(--section-gap)`**（而非 `var(--content-gap)`），确保视觉层级分明
7. **Timeline横线动态定位**：时间线节点横线必须 `top:50%; transform:translateY(-50%)` 穿过圆点中心；圆点尺寸用 `clamp(8px,1cqw,14px)`；slide-body 用 `justify-content:center` 保持垂直居中

8. **竖线模块数量下限（新增，P1级）**：同一页内使用 `border-left` 竖线装饰的模块（Highlight Box 框、Two Column 竖线栏、Comparison 竖线对比栏等），单个页面的竖线模块数量**不得少于4个**：
   - 竖线模块 < 4个 → 必然导致底部大面积空白或填充困难，必须改用无框装饰方案
   - 替代方案：使用纯背景色块（`background: var(--brand-green-ultra)`）替代竖线，或改用 Feature Grid 卡片式布局
   - 竖线模块内部必须有 h3 标题 + ≥3 行/≥50 字正文描述（见"模块质量要求"），禁止空竖线框
   - 竖线模块自身使用 `flex:1;display:flex;flex-direction:column;justify-content:center;` 使内容垂直居中，避免顶部对齐底部空白

### 模块行数与解释格式规则（P0级强制规则，覆盖所有内容页）

**模块行数要求**：

| 模块数量 | 每模块行数 | 每模块解释句数上限 | 每模块最少字数 | 模块内行距(line-height) |
|---------|-----------|-----------------|-------------|----------------------|
| 1 个模块 | ≥8 行 | ≤5 句 | ≥120 字 | 1.85（宽松） |
| 2 个模块（+左侧栏） | 3-5 行 | ≤5 句 | ≥60 字 | 1.85（宽松） |
| 3 个模块（+左侧栏） | ≥5 行 | ≤5 句 | ≥80 字 | 1.7（标准） |
| 4+ 个模块 | 3-5 行 | ≤3 句 | ≥50 字 | 1.6（紧凑） |

**解释文字格式规则**：
- 解释文字每行不超过30个字（超长句必须拆分）
- 段落不宜过长，最好不超过一行，可拆分为多个短句
- ≤3模块：每模块解释文字不超过5句
- 4+模块：每模块解释文字不超过3句
- 模块内数字无最大位数限制（大数字正常展示）

**≤2模块（+左侧栏）的固化规则**：
- 模块内容（标题+解释+注释）控制在3-5行
- 模块1前面不加竖线装饰（仅模块2起可有竖线）
- 竖向排列出现内容溢出时，强制横向排布

**≤3模块的填充策略**（已达行数要求但不足70%视觉填充率时）：
- 使用“垂直拉伸”（flex容器撑满），而非继续加文字
- 模块内的 `<p>` 使用 `flex:1;display:flex;align-items:center;` 纵向拉伸

**所有模块的通用固化规则**：
- 禁止将短标签（“灵活高效”、“集成便捷”等4字短语）作为完整描述
- 每个模块的第一个 `<p>` 必须是完整句，不得以项目符号/图标开头
- 描述性文字字号统一使用 `--subtitle-size`，注释同字号

### 线条布局浅色填充规则（P1级强制规则）

**使用 `border-left` 或 `border-top` 装饰的布局容器，其主容器必须添加对应颜色的浅色背景填充。**

| 线条类型 | 填充方案 | CSS |
|---------|---------|-----|
| `border-left` 竖线（品牌绿） | 极浅绿底 | `background: var(--brand-green-ultra); border-radius: 0 var(--corner-radius) var(--corner-radius) 0;` |
| `border-left` 竖线（辅助蓝） | 极浅蓝底 | `background: var(--accent-navy-ultra); border-radius: 0 var(--corner-radius) var(--corner-radius) 0;` |
| `border-top` 顶线（品牌绿） | 极浅绿底 | `background: var(--brand-green-ultra); border-radius: var(--corner-radius);` |
| `border-top` 顶线（辅助蓝） | 极浅蓝底 | `background: var(--accent-navy-ultra); border-radius: var(--corner-radius);` |

**实施范围**（必须对所有线装饰布局应用，包括但不限于）：
- Metric Row 的每个指标列（顶线 + 浅底填充）
- Highlight Box 的每个框（竖线 + 浅底填充）
- Text-Heavy 双栏竖线模块的每个竖线容器
- Pipeline 流程卡的边框/背景
- Summary Closing 的顶线总结卡
- 竖线双栏（Two Column）的每个竖线文字列

**禁止实施场景**：
- 纯白色卡片的 `border-left` 作为数据密度高时的最小装饰（`data-content-amount="dense"` 时豁免）
- 模块偶数位交替背景色（`≤3模块竖向排版+侧面绿色块` 规则的奇透偶浅绿已覆盖，不重复添加）
- Feature Grid 卡片已有 `--bg-secondary` 边框背景，不额外添加

**色值明细**：
- `--brand-green-ultra: rgba(0,167,88,0.06)` — 极浅绿，用于品牌绿线的填充
- `--accent-navy-ultra: rgba(2,64,151,0.06)` — 极浅蓝，用于辅助蓝线的填充
- 禁止使用高透明度（opacity < 0.05 不可见，> 0.15 喧宾夺主）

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

### 竖线装饰对齐与文字规则（P1级强制规则）

**使用 `border-left` 竖线装饰的布局容器，同一行/同一列内的所有竖线必须严格保持对齐。**

| 对齐维度 | 强制规则 | CSS 实施 |
|---------|---------|---------|
| **水平位置** | 同一列内所有模块的 `border-left` 竖线必须位于相同的水平起始位置 | 相同 `border-left-width`（统一 2px 或 3px）+ 相同 `padding-left` 值 |
| **垂直位置** | 同一行内所有模块的竖线必须从模块顶部延伸至底部 | 容器使用 `align-items:stretch`（flex）或隐式等高（grid），使模块等高 |
| **行间对齐** | 跨行的竖线容器，各行之间的竖线水平位置必须一致 | 使用 `grid` 布局统一列宽，避免 flex + wrap 导致竖线错位 |
| **文字对齐** | 竖线右边的文字必须靠左对齐 | `text-align: left`，禁止 `text-align: center` |

**实施方式**：
- 同一页面内，同类竖线容器的 `border-left-width` 必须统一（不能有的 2px 有的 3px）
- 同一页面内，同类竖线容器的 `padding-left` 必须统一（不能有的 1rem 有的 1.2rem）
- 竖线容器使用相同的 `border-radius` 值（竖线风格的统一为 `0 var(--corner-radius) var(--corner-radius) 0`）
- **不同行/不同列的竖线容器**可混用不同装饰样式（如一行用竖线、另一行用浅底填充无竖线），但**同一行内**的所有竖线必须对齐

**混合样式规则**：一个页面可以混合使用竖线装饰和其他样式（如纯浅底填充、卡组顶线的替代样式），但：
- 竖线装饰的容器必须保持对齐（遵守上述对齐规则）
- 非竖线容器不需要与竖线容器对齐
- 混合样式适用于页面底部补充块、标题区域装饰等

### 多模块页面缩减规则（P1级强制规则）

**当单个页面内的独立模块数量（不计标题和钩子句）超过 4 个时，模块内容及字号可以缩减至 3-5 行/模块。**

| 模块数量 | 每模块行数 | 每模块最少字数 | 解释句数 | 字号策略 |
|---------|-----------|--------------|---------|---------|
| 1 个模块 | ≥8 行 | ≥120 字 | ≤5 句 | 模块标题 `--h2-size`，描述/注释 `--subtitle-size` |
| 2 个模块（+左侧栏） | 3-5 行 | ≥60 字 | ≤5 句 | 模块标题 `--h2-size`，描述/注释 `--subtitle-size` |
| 3 个模块（+左侧栏） | ≥5 行 | ≥80 字 | ≤5 句 | 模块标题 `--h2-size`，描述/注释 `--subtitle-size` |
| 4+ 个模块 | 3-5 行 | ≥50 字 | ≤3 句 | 模块标题 `--h2-size`，描述/注释 `--subtitle-size` |

**缩减规则细节**：
- 模块数量计算：页面内独立的内容卡片、竖线框、指标卡、步骤框等，每个算 1 个模块
- 不计入模块的：页面标题、钩子句、图例区、底部补充块
- 4+ 模块时，模块描述文字可使用 `font-size:var(--body-l1)` 替代升级字号
- 4+ 模块时，模块内部间距可缩减至 `gap:clamp(0.1rem,0.2cqw,0.3rem)`
- 模块数目超过 4 个时优先使用 grid 多列布局（2 列或 3 列），减少单列堆叠高度

**非缩减场景**：
- Big Quote 呼吸页、Section Divider 章节页、Closing 结尾页不适用此规则（这些页面的"模块"定义不同）
- 表格行不计入模块数量
- 底部补充块不计入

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
- Pipeline步骤卡片的说明文字必须≥15字，不能只有步骤名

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
| 4 | 数字指标 | Metric Row 4列 | KPI Hero 4卡 |
| 4 | 混合内容 | Metric+Highlight Mix | Split 2+2上下 |
| 4 | 主次分明 | Split 1+3(左大右小) | — |
| 4 | 数据对比 | Chart Bar 4组 | Chart H-Bar 4组 |
| 4 | 排名/进度 | Chart H-Bar 4组 | — |
| **5** | **有1个核心** | **Split 1+4** | — |
| **5** | **两层结构** | **Split 2+3** | — |
| **5** | **编号列表** | **Feature Grid 5横排(compact)** | **Split 1+4** |
| **5** | **占比/构成** | **Chart Donut 5段** | — |
| **5** | **主次+网格** | **Split 左大右4** | — |
| 6 | 功能/特性 | Feature Grid 2x3 | — |
| 6 | 数字指标 | Metric Row 2x3 | KPI Hero 2x3 |
| 6 | 占比/构成 | Chart Donut 6段 | — |
| 7+ | 密集功能 | Feature Grid 2x4(dense) | Text-Heavy 双栏 |

**规则**：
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

### 页面节奏模板（推荐）

**必备页面结构（NON-NEGOTIABLE）**：
- **目录页**：页数≥8页时，封面后第2页**必须**为目录页（Table of Contents），列出全部分节标题，让听众预览整体结构
- 目录页版式：使用 **Feature Grid 2x2/2x3** 或 **竖线双栏** 排布章节标题，每项配简短描述（≤15字），禁止仅罗列标题的纯文字列表
- 页数≤7页时可不设目录页，封面后直接进入内容
- **禁止无目录的8页以上长文档**——缺乏目录导致听众无法把握全局结构

**禁止小短句独占页面（NON-NEGOTIABLE）**：
- **任何内容页不得仅由1-2句短语组成**——如果一页只有标题+1-2行短文字（如"我们要追求卓越"之类的空洞短句），这是违规
- 唯一允许独占一页的短文字是：章节分隔页（Section Divider）、大引用页（Big Quote）、结尾页（Closing）——这三种页面的设计目的就是短文字+强视觉
- 其他所有页面必须满足字数门禁（≥100字）和模块最低行数要求（1模块≥8行，2模块3-5行，3模块≥5行，4+模块3-5行）
- **违规修复**：短句页合并到相邻内容页，或扩展为完整内容页（补充模块/数据/论述）

以下模板展示合适的页面版式编排节奏，供生成时参考：

**10页模板**：

| 页 | 版式 | 用途 | Anchor |
|---|------|------|--------|
| 1 | Side Accent Cover | 封面 | — |
| 2 | Feature Grid（2x2） | 目录页·章节概览 | — |
| 3 | Metric Row（3列） | 核心数据抛出 | 从A到B |
| 4 | Feature Grid（2x2） | 功能全景 | 从A到B |
| 5 | Section Divider | 章节过渡 | — |
| 6 | Two Column / Highlight Box | 详细内容 | 从A到B |
| 7 | Pipeline（单组） | 流程讲解 | 从A到B |
| 8 | Section Divider | 章节过渡 | — |
| 9 | Metric Row / Highlight Box | 数据/要点 | 从A到B |
| 10 | Summary Closing | 结尾总结 | — |

**14页模板**：

| 页 | 版式 | 用途 | Anchor |
|---|------|------|--------|
| 1 | Side Accent Cover | 封面 | — |
| 2 | Feature Grid（2x3） | 目录页·全章概览 | — |
| 3 | Section Divider（上下） | 章节过渡 | — |
| 4 | Metric Row（2x3） | 核心数据 | 从手工Excel到系统化 |
| 5 | Feature Grid（2x3） | 技术栈选型 | 从单体到全栈 |
| 6 | Timeline | 演进历程 | 从v1.0到v2.0 |
| 7 | Section Divider（左右） | 章节过渡 | — |
| 8 | Two Column（竖线双栏） | 申请审批流程 | 从纸质到在线 |
| 9 | Highlight Box（3竖排+侧边） | 三级审批链 | 从单点到分权制衡 |
| 10 | Feature Grid（2x2） | 自动开通回收 | 从人工到自动化 |
| 11 | Section Divider（左右） | 章节过渡 | — |
| 12 | Comparison | 双轨认证 | 从静态密码到多因素 |
| 13 | Highlight Box（2x2） | 审计合规 | 从手工日志到智能分析 |
| 14 | Pipeline（双组） | 部署架构 | 从开发到生产 |
| 15 | Summary Closing | 结尾 | — |

### LOGO水印（每页必须，NON-NEGOTIABLE）

**LOGO是品牌VI的硬性要求，缺失LOGO的页面等同于品牌违规。** 以下三种方式必须全部执行：

1. **JS自动添加**：`SlidePresentation.addSlideFooters()` 方法会在每页底部自动添加LOGO(base64)+公司名+页码
2. **生成后强制验证**：生成完成后，必须逐页目视确认LOGO存在且位置一致；缺失则必须在交付前修复
3. **备选手动嵌入**：如果JS方案失效，必须在每个 `<section class="slide">` 内手动嵌入完整LOGO HTML，完整代码见 [references/layouts.md](references/layouts.md) "页脚与LOGO"节。

**LOGO品牌标识规则（NON-NEGOTIABLE）**：
- 不使用通用图标/占位图（如绿叶、地球、抽象图形等）作为LOGO
- 使用公司全称的品牌化 styled text 标识
- **中宏保险 LOGO标准实现**（text-based，无图片依赖）：
  ```html
  <b style="display:inline-block;vertical-align:middle;">
    <span style="display:block;font-size:clamp(12px,1.6cqw,18px);color:#00A758;font-weight:bold;letter-spacing:2px;">中宏保险</span>
    <span style="display:block;font-size:clamp(6px,0.7cqw,8px);color:#00A758;font-weight:normal;">MANULIFE-SINOCHEM</span>
  </b>
  ```
- 禁止在LOGO区域使用任意外部图片引用或通用base64占位图
- 此 text-based 品牌标识为最终标准实现，不因项目不同而改变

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
| **门禁1 LOGO** | 每页底部左下角均有LOGO（base64 PNG + "中宏保险" + "MANULIFE-SINOCHEM"），位置统一无偏移 | JS失效时手动嵌入，详见 layouts.md 页脚节 |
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
  - 封面页标题（6.4cqw）仅当 ≥12字时才分两行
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
| 11 | **缺少目录页** | ≥8页PPT无目录页 | 封面后第2页补目录页（Feature Grid/竖线双栏） |
| 12 | **小短句独占页面** | 内容页仅1-2行短文字 | 合并到相邻页或扩展为完整内容页 |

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
| [references/layout-lock.md](references/layout-lock.md) | 版式多样性硬约束 | Phase 5.5（校验） |
| [references/checklist.md](references/checklist.md) | P0-P3质量自检清单 | Phase 5.5（自检） |
| [scripts/extract-pptx.py](scripts/extract-pptx.py) | PPT内容提取脚本 | Phase 4（转换） |
| [scripts/deploy.sh](scripts/deploy.sh) | 部署到Vercel | Phase 6A（部署） |
| [scripts/export-pptx.sh](scripts/export-pptx.sh) | 导出为可编辑PPTX | Phase 6B（PPTX导出） |
| [scripts/export-pdf.sh](scripts/export-pdf.sh) | 导出为PDF | Phase 6C（PDF导出） |
