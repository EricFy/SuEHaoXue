# 苏E好学 - 新六年级暑秋课程介绍页

16:9 固定画布展示页面，适合直播/投影场景。

---

## 文件结构

```
D:/For直播/
├── index.html          # 构建产物（由 build.js 自动生成，不要手动修改）
├── style.css           # 全局样式（独立，所有UI样式在此）
├── build.js            # 构建脚本（把 src/sections/ 拼接成 index.html）
├── logo.png            # 品牌Logo
├── img_teacher.png     # 教师照片合图
├── img_info.png        # 二维码/信息合图
├── README.md           # 本文件
└── src/
    └── sections/       # 各模块HTML片段（修改这些文件）
        ├── tab1-research.html   # Tab1 - 教学教研
        ├── tab1-stats.html      # Tab1 - 历年成绩
        ├── tab1-partners.html   # Tab1 - 合作机构
        ├── tab1-systems.html    # Tab1 - 三大培养体系
        ├── tab1-qrcodes.html    # Tab1 - 二维码
        ├── tab2-hero.html       # Tab2 - 蓝色Banner（含机构介绍）
        ├── tab2-summer.html     # Tab2 - 暑假大纲
        ├── tab2-autumn.html     # Tab2 - 秋季大纲
        ├── tab2-schedule.html   # Tab2 - 课程安排
        ├── tab3-schedule.html   # Tab3 - 暑假课表
        ├── tab3-teachers.html   # Tab3 - 教师介绍
        └── tab3-campuses.html   # Tab3 - 三大校区
```

---

## 修改指南

### 1. 改文字内容

找到对应的 `src/sections/*.html` 文件，直接编辑。例如：
- 改历年成绩 → 编辑 `src/sections/tab1-stats.html`
- 改暑假大纲 → 编辑 `src/sections/tab2-summer.html`
- 改老师介绍 → 编辑 `src/sections/tab3-teachers.html`

**不要直接修改 `index.html`**，它会被构建脚本覆盖。

### 2. 改样式

编辑 `style.css`。所有UI样式集中在这里，模块片段中**没有**内联样式（除少量inline style用于特定布局）。

### 3. 构建

修改完片段后，执行：

```bash
node build.js
```

这会重新生成 `index.html`。

---

## 各模块说明

| 文件 | Tab | 内容 |
|------|-----|------|
| `tab1-hero.html`    | 机构实力 | 蓝色Hero Banner（机构介绍） |
| `tab1-research.html` | 机构实力 | 教学教研 + 自研教辅系列 |
| `tab1-stats.html` | 机构实力 | 历年成绩 + 统计数字 |
| `tab1-partners.html` | 机构实力 | 合作机构列表 |
| `tab1-systems.html` | 机构实力 | 三大培养体系卡片 |
| `tab1-qrcodes.html` | 机构实力 | 扫码咨询二维码 |
| `tab2-hero.html` | 课程大纲 | 蓝色Banner（含机构介绍文字） |
| `tab2-summer.html` | 课程大纲 | 暑假15次课大纲表格 |
| `tab2-autumn.html` | 课程大纲 | 秋季18次课大纲表格 |
| `tab2-schedule.html` | 课程大纲 | 课程安排（暑期/秋季/班级类型） |
| `tab3-schedule.html` | 课表与师资 | 暑假课表（班级/老师/校区/时间） |
| `tab3-teachers.html` | 课表与师资 | 三位老师卡片（照片+介绍） |
| `tab3-campuses.html` | 课表与师资 | 三大校区信息 |

---

## 品牌规范

- **品牌名**：统一使用"苏E好学"
- **品牌蓝**：`#4D6DB3`
- **品牌金**：`#ECC83F`
- **Logo**：`logo.png`
