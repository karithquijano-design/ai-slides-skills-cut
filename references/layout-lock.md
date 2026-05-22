# 版式多样性约束（Layout Lock）

防止生成的PPT版式单调、视觉疲劳的硬约束规则。

---

## 硬约束规则

### 规则0：禁止相邻页同版式（最高优先级）

**相邻2页使用同种版式（版式名称或主体结构相同）= 违规。**

这是在规则1（连续3页）基础上更严格的约束，防止任何连续页产生视觉疲劳：
- Slide 1 和 Slide 2 都是 Feature Grid → **违规**
- Slide 3 和 Slide 4 都是 Highlight Box → **违规**
- Slide 5 和 Slide 6 都是 Metric Row → **违规**

**规则**：同一版式必须间隔≥1页才能复用。即使版式名称不同但主体结构相同也计为违规。

### 规则1：禁止连续同版式

**连续3页以上使用同一种版式结构 = 违规。**

判断标准不是"版式名称相同"，而是"主体结构相同"：
- 连续3页都是"标题+4卡片KPI" = 违规
- 连续3页都是"标题+左文右图" = 违规
- 连续3页都是"标题+要点列表" = 违规
- 连续3页都是"标题+2列等高竖线模块" = 违规（最常见的AI重复模式）

**例外**：封面页和结尾页不算在连续计数中。

### 规则1.5：结构去重配额（硬约束）

**同一种结构在整份PPT中使用不得超过3页**——即使内容不同，视觉结构相同即计为同结构。

**高频违规结构检测表**：

| 结构特征 | 包含的版式 | 整份PPT上限 | 替代方案 |
|---------|-----------|-----------|----------|
| 标题+2列等高竖线模块（border-left） | Text-Heavy / Two Column 的竖线版 | **≤3页** | Feature Grid / Highlight Box |
| 标题+N格KPI卡片 | KPI Hero | **≤3页** | Metric Row（无框色线版） |
| 标题+多步骤卡片 | Pipeline/Process | **≤2页** | Timeline / Feature Grid |
| 标题+数据表格 | Table/Data | **≤3页** | Metric Row + Highlight Box |

**新版式强制配额**：

| PPT页数 | Highlight Box | Metric Row | Feature Grid | Chart/Node/Split | Timeline/ColorBlock/IconDash/Progress | DuoStripe/TierStack/TopRibbon/BottomCallout/NestedFrame | **新版式总页数** | 合计最低 |
|--------|-------------|-----------|-------------|-----------------|--------------------------------------|----------------------------------------------------|------------|----------|
| 5-7页 | 可选 | 可选 | 可选 | 可选 | 可选 | 可选 | **≥1页** | ≥1种 |
| 8-11页 | 至少1页 | 至少1页 | 可选 | 至少1种 | 可选 | **至少1种** | **≥3页** | ≥3种 |
| 12页+ | 至少1页 | 至少1页 | 至少1页 | 至少2种 | 至少1种 | **至少2种** | **≥5页** | ≥5种 |

**新版式总页数** = Timeline + ColorBlock + IconDash + Progress + DuoStripe + TierStack + TopRibbon + BottomCallout + NestedFrame 的累计页数。此计数器为 P0 级强制，未达标=规划表不合格。

### 规则2：版式最低多样性

| 页数 | 最低版式种类 | 说明 |
|------|------------|------|
| 5-7页 | ≥4种 | 短篇 |
| 8-12页 | ≥6种 | 中篇 |
| 13-20页 | ≥8种 | 长篇 |
| 20页+ | ≥10种 | 超长篇 |

| 版式种类指 layouts.md 中定义的31种版式（Hero Cover、Section Divider、KPI Hero、Highlight Box、Metric Row、Feature Grid、Chart Bar、Chart H-Bar、Chart Donut、Node Diagram、Split Layout、Comparison Dual、Timeline、Color Block、Icon Dashboard、Progress Track、Duo-Stripe、Tier Stack、Top Ribbon、Bottom Callout、Nested Frame、Table of Contents等）。

### 规则3：呼吸页间隔

**每3-4页内容页必须插入1个呼吸页。**

呼吸页类型（任选其一）：
- Section Divider（章节分隔）
- Big Quote（大引用）
- KPI Hero（数据大字报，仅2-3个指标）
- Closing（结尾页）

呼吸页的作用是让听众的视觉和注意力得到短暂休息，避免连续密集内容造成疲劳。

### 规则4：目录页强制（≥8页）

**页数≥8页时，封面后第2页必须为目录页。**

- 目录页版式：Feature Grid 2x2/2x3
- 每个章节占一格，配简短描述（≤15字）
- 禁止竖线双栏样式（与P0级规则冲突）
- 禁止纯文字列表目录页（缺乏视觉结构）
- 页数≤7页可不设目录页

### 规则5：禁止小短句独占页面

**任何内容页不得仅由1-2句短语组成。**

- 唯一允许短文字独占：章节分隔页、大引用页、结尾页
- 其他所有页面必须满足字数门禁（≥100字）和模块行数要求（1模块≥8行，2模块3-5行，3模块≥5行，4+模块3-5行）
- 违规时合并到相邻页或扩展为完整内容页

### 规则6：横线装饰约束（P0级强制）

- 整份deck中使用横线装饰的页面数 ≤3页
- 横线只允许在封面页和Summary Closing结尾总结页出现
- 内容页禁止 `.brand-rule` 横线或 `border-top` 装饰线
- 替代方案：`.brand-dot` 小方块标记 / `border-left` + 浅底填充

---

## 用途→版式密度映射

不同办公用途对应不同的版式组合和密度偏好：

### 汇报/总结类

**特点**：数据密集、逻辑清晰、节奏快

**推荐版式组合**：
1. Hero Cover
2. KPI Hero（核心数据）
3. Two Column（逐项说明）
4. Table/Data（详细数据）
5. Pipeline（工作流程）
6. Comparison（同比/环比）
7. Section Divider（章节过渡）
8. Closing

**密度**：紧凑(compact)，信息量大，留白精简

### 培训/课件类

**特点**：逻辑渐进、要点明确、节奏平稳

**推荐版式组合**：
1. Hero Cover
2. Section Divider（课程大纲）
3. Two Column（概念引入）
4. Pipeline（操作步骤）
5. KPI Hero（关键指标）
6. Big Quote（核心原则）
7. Comparison（正确vs错误）
8. Image Grid（案例展示）
9. Timeline（发展脉络）
10. Color Block（核心结论）
11. Icon Dashboard（能力一览）
12. Closing

**密度**：标准(normal)或宽松(relaxed)，留白充足便于理解

### 宣讲/路演类

**特点**：视觉冲击、故事线强、节奏有张力

**推荐版式组合**：
1. Hero Cover（强开场）
2. KPI Hero（抛数据）
3. Big Quote（核心观点）
4. Two Column（故事+图）
5. Section Divider（转折）
6. Comparison（方案对比）
7. Image Grid（成果展示）
8. Timeline（发展路径）
9. Color Block（核心结论）
10. Progress Track（达标进度）
11. Closing（行动号召）

**密度**：宽松(relaxed)，留白大，视觉冲击强

### 制度宣导类

**特点**：条目清晰、层级分明、信息密集

**推荐版式组合**：
1. Hero Cover
2. Section Divider（制度分类）
3. Text-Heavy（条款详述）
4. Two Column（规定+说明）
5. Table/Data（标准对比）
6. Pipeline（执行流程）
7. Comparison（旧制vs新制）
8. Closing

**密度**：紧凑(compact)，信息密度高，仅靠绿色左边框区分层级

---

## 版式规划模板

生成前必须填写此表，对齐后再写代码：

| 页码 | 版式 | data-density | 标题/主题 | 选用理由 | 图片槽位 |
|------|------|-------------|----------|---------|---------|
| 01 | Hero Cover | normal | 项目标题 | 开场 | - |
| 02 | Table of Contents | normal | 目录导航 | 全局概览 | - |
| 03 | KPI Hero | compact | 核心数据 | 数据抛出 | - |
| 04 | Two Column | normal | 核心内容 | 图文说明 | img-right |
| 05 | Section Divider | relaxed | 第二部分 | 呼吸过渡 | - |
| 06 | Pipeline | normal | 执行流程 | 步骤讲解 | - |
| 07 | Comparison | normal | 方案对比 | 优劣分析 | - |
| 08 | Big Quote | relaxed | 核心金句 | 观点总结 | - |
| 09 | Closing | relaxed | 感谢 | 收尾 | - |

**自检**：填写完后检查：
- 无连续3行版式相同
- 版式种类满足最低多样性要求
- 呼吸页间隔≤4页内容页
- 图片槽位比例规范（16:10/4:3/3:2/1:1）

---

## 31种版式用途速查

| 版式 | 用途 | 信息密度 | 是否呼吸页 | 同结构上限 |
|------|------|---------|-----------|------------|
| Hero Cover | 开场封面 | 低 | 是（结构上） | 1 |
| Section Divider | 章节过渡 | 极低 | **是** | ≤3 |
| KPI Hero | 数据展示 | 中-高 | 视指标数 | **≤3** |
| Two Column | 图文说明 | 中 | 否 | ≤3 |
| Image Grid | 多图展示 | 中 | 否 | ≤2 |
| Pipeline | 流程步骤 | 中 | 否 | **≤2** |
| Comparison | 对比分析 | 中 | 否 | ≤2 |
| Big Quote | 金句/观点 | 低 | **是** | ≤2 |
| Table/Data | 表格数据 | 高 | 否 | **≤3** |
| Closing | 结尾收束 | 低 | 是（结构上） | 1 |
| Text-Heavy | 条款详述 | 极高 | 否 | ≤3 |
| **Highlight Box** | **要点强调** | **中** | **否** | **无上限（豁免≤3页规则）** |
| **Metric Row** | **无框数字** | **中** | **否** | **无上限（豁免≤3页规则）** |
| **Feature Grid** | **功能展示** | **中** | **否** | **无上限（豁免≤3页规则）** |
| Metric+Highlight Mix | 数字+说明 | 中-高 | 否 | ≤2 |
| **Chart Bar** | **数据对比** | **中** | **否** | **≤2** |
| **Chart H-Bar** | **排名/进度** | **中** | **否** | **≤2** |
| **Chart Donut** | **占比/构成** | **中** | **否** | **≤2** |
| **Node Diagram** | **关系/架构** | **中** | **否** | **≤2** |
| **Split Layout** | **5模块/1+N** | **中-高** | **否** | **≤2** |
| **Comparison Dual** | **PART标签对比** | **中** | **否** | **≤2** |
| **Timeline** | **里程碑/历程** | **中** | **否** | **≤2** |
| **Color Block** | **核心结论** | **低** | **否** | **≤2** |
| **Icon Dashboard** | **平台能力** | **中** | **否** | **≤2** |
| **Progress Track** | **达标率/进度** | **中** | **否** | **≤2** |
| **Duo-Stripe** | **分类+内容** | **中** | **否** | **≤2** |
| **Tier Stack** | **层级递进** | **中** | **否** | **≤2** |
| **Top Ribbon** | **分类标识卡片** | **中** | **否** | **≤2** |
| **Bottom Callout** | **内容+底数据** | **中** | **否** | **≤2** |
| **Nested Frame** | **资质/荣誉/证书** | **低** | **否** | **≤2** |
| **Table of Contents** | **目录导航** | **低** | **否** | **≤1** |

---

## 违规示例

### 违规1：连续同版式
```
01 - KPI Hero
02 - KPI Hero     ← 连续2个KPI，视觉疲劳
03 - KPI Hero     ← 连续3个，违规！
04 - Two Column
```
**修复**：03改为Section Divider或Big Quote，插入呼吸页。

### 违规2：版式种类不足
```
8页deck：6页Two Column + 1页Hero Cover + 1页Closing
版式种类 = 3 < 5（8页最低要求）
```
**修复**：至少加入KPI Hero、Pipeline、Comparison等2种以上版式。

### 违规3：缺少呼吸页
```
01 - Hero Cover
02 - Two Column
03 - Two Column
04 - Two Column
05 - Two Column   ← 连续4页内容页无呼吸，违规！
06 - Pipeline
07 - Comparison
08 - Closing
```
**修复**：04改为Section Divider或Big Quote。

---

## 正确示例（8页汇报）

```
01 - Hero Cover           ← 开场
02 - Table of Contents    ← 目录导航（≥8页强制）
03 - KPI Hero             ← 数据抛出（呼吸感）
04 - Two Column           ← 核心内容
05 - Section Divider      ← 呼吸过渡 ✓
06 - Pipeline             ← 流程讲解
07 - Comparison           ← 对比分析
08 - Big Quote            ← 金句总结（呼吸感）✓
09 - Closing              ← 收尾
```

版式种类 = 7 ≥ 5（满足）
无连续3页同版式（满足）
呼吸页间隔 ≤ 4页（满足）
