# 字号体系与排版规则

> 本文档为 SKILL.md Phase 3 的扩展参考。生成 HTML 幻灯片时，所有字号、行距、字体约束均以此文件为准。
> 
> 与 [viewport-base.css](../viewport-base.css) 和 [STYLE_PRESETS.md](../STYLE_PRESETS.md) 中的 CSS 变量定义配合使用。

---

## 字号体系（写死，所有风格共用）

实际 CSS 值以 `viewport-base.css` 和 `STYLE_PRESETS.md` 为准：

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

---

## 中文行距标准（NON-NEGOTIABLE）

- --line-height-title: **1.5**（标题紧凑，中文方块字视觉面积大，不宜过松）
- --line-height-body: **1.7**（正文标准，中文排版黄金区间1.6-1.8）
- --line-height-tight: **1.6**（紧凑排版，列表/表格内使用）
- 严肃风(紧凑): body=1.6, tight=1.5
- 温柔风(宽松): body=1.85, tight=1.7
- 严禁使用2.5以上的行距，中文2.5+会导致行间空白过大、页面溢出

---

## 字号比例硬约束

- 相邻字号层级cqw差值不超过1.0，确保平滑过渡无断崖
- 标题字号 / 正文字号比例必须在 **1.5~2.5倍** 之间，禁止出现3倍以上悬殊差距
- 正文最小不得小于0.9rem（约14.4px），禁止出现难以阅读的细小文字；--small-size（注释/标签）最低允许0.85rem
- font-weight 禁止使用200/300（极细体），正文最低400，标题最低500
- 任何字号不得在1280px视口下渲染为小于14px的物理像素
- 字号必须使用预定义CSS变量（--title-size/--h2-size/--h3-size/--subtitle-size/--body-size/--body-l1/--body-l2/--small-size/--stat-size），禁止直接写clamp()或固定px值
- **严禁在内容页使用 `.h-hero` 类（`var(--hero-size)`，6.4cqw≈82px），`.h-hero` 仅限封面页使用**
- **内容页标题必须使用 `--title-size` 变量（见上表），严禁使用 `.h-hero` 类**

---

## 内容页非封面标题字号规则（NON-NEGOTIABLE）

- 所有内容页标题使用 `--content-title-size`（2.6cqw，冻结不变）
- 封面页标题使用 `var(--hero-size)`（6.4cqw）
- 章节分隔页标题使用 `var(--section-title-size)`（5.2cqw）
- 结尾页标题使用 `var(--section-title-size)`（5.2cqw）
- h3标题保持 `--h3-size`（已+2.5级）

---

## 模块内容字号规则（NON-NEGOTIABLE）

### 内容页字号分配

| 元素 | 字号变量 | cqw值 | 说明 |
|------|---------|------|------|
| 页面标题 | `--content-title-size` | 2.6cqw | 冻结不变 |
| 模块标题(h3) | `--h2-size` | 2.35cqw | 比原h3大1级 |
| 模块描述/解释 | `--body-l1` | 1.40cqw | 注释同字号，标准描述字号 |
| 模块注释 | `--body-l1` | 1.40cqw | 与描述同字号，颜色不变 |
| 钩子句 | `--body-l1` | 1.40cqw | 不变 |
| 模块图标 | 适量变大 | — | 比默认大1-2cqw |

- **模块注释字号 = 描述字号**（`--body-l1`），颜色不变（注释保持 `var(--text-secondary)` 或 `var(--brand-green-dark)` 等原色）
- **≤3模块页面**和**4+模块页面**统一使用上述字号，不再区分模块数量的字号策略
- **例外**：hook句子保持 `--body-l1` 不变，标签栏文字保持 `--small-size` 不变
- **Pipeline步卡例外**：步卡标题 ≥ `--subtitle-size`（2.0cqw），描述 ≥ `--body-size`（1.75cqw / compact下1.25cqw）
- **无左侧栏2模块页面例外**（Text-Heavy、Highlight Box、Comparison Dual等）：描述/列表字号 ≥ `--body-l1`（1.40cqw），行距 ≥ 2.0
- h3标题本身升级为 `--h2-size`（2.35cqw），与原h3拉开层级
- 仅模块内的 `p`/`span`/`li` 等描述性文字受此规则影响

### 目录页字号规则

- 标题：`--content-title-size`（2.6cqw）
- 非标题文字：`--subtitle-size`（2.0cqw，+2.5级）

### 封面/结尾/章节分隔页字号规则

- 标题：`var(--hero-size)` 6.4cqw（封面）/ `var(--section-title-size)` 5.2cqw（章节分隔/结尾）
- 非标题文字：`--h2-size`（2.35cqw，=内容页注释+2级）
- 章节分隔页标题在左侧白板区域内垂直居中

---

## 封面页标题字号规范（最高优先级，NON-NEGOTIABLE）

| 页面类型 | 标题字号 | 说明 |
|---------|---------|------|
| **封面页标题** | `var(--hero-size)` 6.4cqw | 最大字号，视觉焦点，使用 `.h-hero` 类 |

**规则**：
1. 封面页标题**必须**使用 `var(--hero-size)`（6.4cqw），对应 CSS 类 `.h-hero`
2. **严禁**在封面页使用 `var(--content-title-size)`（2.6cqw）或更小的内容页字号
3. 如果封面页标题是中文短标题（≤8字），直接用 6.4cqw，不要套用内容页分档表

---

## 章节分隔页 vs 结尾页标题字号

| 页面类型 | 标题字号 | 说明 |
|---------|---------|------|
| 章节分隔页标题 | `var(--section-title-size)` 5.2cqw | **比封面页小2号**，保持层级差异 |
| 结尾页标题 | `var(--section-title-size)` 5.2cqw | 与章节分隔页同级 |

**规则**：章节分隔页/结尾页必须使用 `var(--section-title-size)`（5.2cqw），严禁使用 5.8cqw 或 6.4cqw。

---

## 内容页中文大标题分档

> 仅适用于内容页，封面页/章节分隔页/结尾页不适用。

**默认规则**：所有内容页标题统一使用 `--content-title-size`（2.6cqw，冻结不变）。

以下分档为**特殊情况参考**（仅当 2.6cqw 确实导致标题过长时的降级方案）：

| 标题形态 | 推荐字号 | 适用场景 |
|---------| ---------|---------|
| 1行，≤8个中文字符 | `2.6cqw`（--content-title-size） | 内容页标题（默认，冻结） |
| 2行，每行≤8个中文字符 | `2.3cqw` | 内容页长标题 |
| 2行，任一行9-12个中文字符 | `2.0cqw` | 内容页超长标题 |
| 3行或更长 | 优先改写标题；不得已用 `1.7cqw` | 内容页多行标题 |

**规则**：此表**仅适用于内容页**，封面页必须用 `var(--hero-size)`（6.4cqw），章节分隔页必须用 `var(--section-title-size)`（5.2cqw）。优先用 `--content-title-size`（2.6cqw），仅在标题确实过长时按上表降级。

---

## 正文字号自适应规则

- 内容少（≤4条要点）：正文偏大，留白充足，用浅绿底色块填充空间
- 内容标准（5-8条要点）：正文标准，留白均衡
- 内容多（9-10条要点）：正文偏小，分栏排列，行距收紧
- 内容密集（11-14条要点）：正文最小，必须2-3栏排列，删除装饰仅保留绿左边框

---

## 图片与文字字号协调规则

| 场景 | 规则 | 示例 |
|------|------|------|
| 图片 + 说明文字 | 说明文字字号 ≥ 图片标题字号 - 1级 | 图片标题用 --body-size，说明文字最小 --body-l1 |
| 图片 + 段落文字 | 段落文字字号 ≥ 图片相关文字 - 1级 | 图片旁边正文用 --body-size，其他文字最小 --body-l1 |
| 多图排版 | 所有文字字号不得小于最小图片说明 - 1级 | 最小图片说明用 --body-l1，全页文字最小 --body-l2 |

**规则**：
1. 图片相关文字（标题/说明/标注）是视觉锚点，其他文字不得与其产生过大字号落差
2. 字号层级差值最大为 1 级（如 body-size → body-l1 可以，body-size → small-size 不行）
3. 确保图文混排时的视觉平衡，避免文字"配不上"图片
4. 如果页面无图片，此规则不适用

---

## 行间距

标题 `line-height: 1.5`，正文 `line-height: 1.6-1.85`，根据内容密度微调。中文方块字视觉面积大于英文同字号，行距超过1.9会导致行间空白失控、内容溢出。
