# Frontend Slides — 企业版

一款用于 Claude Code 的技能（Skill），基于企业品牌 VI 体系生成 **白绿风格、零依赖、单文件 HTML 演示文稿**。

## 品牌特征

- 纯白底板（#ffffff）+ 品牌绿（#00A758）主色调
- 固定 LOGO 位置 + 中英文品牌标识
- Noto Sans SC + Manrope 商务无衬线字体
- 绿蓝双色交替打破单调（辅助蓝 #024097）
- 支持四种风格：**严肃风** / **商业办公风** / **温柔风** / **活泼风**

## 工作流程

### Mode A：新建演示
1. **Phase 1 需求澄清** — 询问用途、风格偏好、页数、内容就绪状态
2. **Phase 2 风格确认** — 确认四种风格之一
3. **Phase 3 生成演示** — 输出版式规划表 → 生成 HTML → 浏览器预览

### Mode B：PPT 转换
1. 运行 `scripts/extract-pptx.py` 提取内容
2. 确认幻灯片摘要
3. 选择风格生成 HTML

### Mode C：优化已有
读取并增强现有 HTML 演示，遵循内容密度上限和空白治理规则。

## 交付后选项

- 导出 PPTX（截图模式或 DOM 可编辑模式）
- 导出 PDF
- 部署到 Vercel

## 安装方式

```bash
# 将技能目录复制到 Claude Code skills 目录
cp -r ai-slides-skills-main_ZH ~/.claude/skills/
```

完成后在 Claude Code 中使用 `/frontend-slides` 启动。
