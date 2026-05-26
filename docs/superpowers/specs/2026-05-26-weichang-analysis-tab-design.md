# 2015-2025伟长真题分析 Tab 设计方案

**日期**：2026-05-26
**项目**：苏E好学 - 2026新六年级暑秋课程介绍页
**状态**：已批准

---

## 目标

在现有3个一级 Tab 的基础上，增加第4个 Tab「2015-2025伟长真题分析」。该 Tab 内部包含二级切换，展示 Excel 数据中的「原题汇总」表格和「题型分析」统计图表。

## 现有架构

- `build.js` 读取 `src/sections/*.html` 拼接成 `index.html`
- 现有 Tab：机构介绍（tab1）、课程大纲（tab2）、课表与师资（tab3）
- 样式集中管理在 `style.css`
- 品牌色：蓝 `#4D6DB3`、金 `#ECC83F`

## 新增内容

### 文件变更

| 文件 | 操作 | 说明 |
|---|---|---|
| `build.js` | 修改 | 增加 tab4 组装逻辑与导航栏按钮 |
| `style.css` | 修改 | 增加二级按钮样式与图表网格样式 |
| `src/sections/tab4-weichang.html` | 新建 | Tab 外层容器 + 二级按钮 |
| `src/sections/tab4-questions.html` | 新建 | 原题汇总数据表格 |
| `src/sections/tab4-charts.html` | 新建 | 题型分析三张图表 |
| `output/*.png` | 新建 | 已生成的统计图表 |

### 交互设计

- 一级 Tab 切换：复用现有 `showTab()`，新增索引 3
- 二级 Tab 切换：新增 `showSubTab(index)`，作用域限定在 `#tab-3` 内，仅控制内部两个子区域显隐
- 二级按钮样式：复用 `.tab-btn` 但缩小尺寸（font-size: 18px, padding 减少）

### 数据表格

- 从 `历年试卷分析/伟长真题分析.xlsx` 第一 sheet「历年题目汇总」提取数据
- 列：年份、题号、模块、知识点、难度
- 生成静态 HTML `<table class="data-table">`

### 图表展示

- 图表1：`output/chart_module_stats.png`（各模块题目数量柱状图）
- 图表2：`output/chart_difficulty_pie.png`（难度分布饼图）
- 图表3：`output/chart_module_difficulty_stack.png`（模块难度堆叠柱状图）
- 布局：三栏网格（`three-col`），图片宽度 100%

## 原子化保证

- `tab1-tab3` 的 section 文件零修改
- `tab1-tab3` 的组装逻辑零修改
- `showTab()` 函数零修改，仅新增一个按钮和一个 section
- 二级切换 JS 独立，不污染全局作用域

## 构建步骤

1. 生成数据表格 HTML
2. 创建 section 文件
3. 修改 `build.js`
4. 执行 `node build.js`
5. 验证新 Tab 与二级切换正常
