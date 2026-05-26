# 2015-2025伟长真题分析 Tab Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a fourth tab "2015-2025伟长真题分析" with internal sub-tabs for "原题汇总" (data table) and "题型分析" (charts).

**Architecture:** Extend the existing build.js section-assembly pattern. Create two new section files for the sub-contents, modify build.js to assemble the full tab4 with sub-tab buttons and JS, and add minimal CSS for sub-tab buttons and chart layout.

**Tech Stack:** HTML/CSS/JS (vanilla), Node.js build script, Python (for Excel-to-HTML generation).

---

### Task 1: Generate 原题汇总 Data Table HTML from Excel

**Files:**
- Create: `src/sections/tab4-questions.html`
- Script: `generate_table.py`

- [ ] **Step 1: Write Python script to generate HTML table**

```python
import pandas as pd

xls = pd.ExcelFile('D:/For直播/历年试卷分析/伟长真题分析.xlsx')
sheet = xls.sheet_names[0]
df = pd.read_excel(xls, sheet_name=sheet)

df.columns = ['年份', '题号', '模块', '知识点', '难度']

html = '<div class="sub-content active" id="sub-0">\n'
html += '  <div class="card">\n'
html += '    <div class="card-title">原题汇总</div>\n'
html += '    <div style="overflow-x: auto;">\n'
html += '    <table class="data-table">\n'
html += '      <tr><th>年份</th><th>题号</th><th>模块</th><th>知识点</th><th>难度</th></tr>\n'

for _, row in df.iterrows():
    html += f'      <tr><td>{int(row["年份"])}</td><td>{int(row["题号"])}</td><td>{row["模块"]}</td><td>{row["知识点"]}</td><td>{row["难度"]}</td></tr>\n'

html += '    </table>\n'
html += '    </div>\n'
html += '  </div>\n'
html += '</div>\n'

with open('D:/For直播/src/sections/tab4-questions.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Generated tab4-questions.html')
```

- [ ] **Step 2: Run the script**

Run: `python generate_table.py`
Expected: `Generated tab4-questions.html`

- [ ] **Step 3: Verify the output file exists**

Run: `ls src/sections/tab4-questions.html`

---

### Task 2: Create 题型分析 Charts Section

**Files:**
- Create: `src/sections/tab4-charts.html`

- [ ] **Step 1: Write chart section HTML**

```html
<div class="sub-content" id="sub-1">
  <div class="card">
    <div class="card-title">题型分析</div>
    <div class="chart-grid">
      <div class="chart-item">
        <img src="output/chart_module_stats.png" alt="各模块题目数量统计">
      </div>
      <div class="chart-item">
        <img src="output/chart_difficulty_pie.png" alt="难度分布统计">
      </div>
      <div class="chart-item">
        <img src="output/chart_module_difficulty_stack.png" alt="各模块难度分布">
      </div>
    </div>
  </div>
</div>
```

Save to `src/sections/tab4-charts.html`

---

### Task 3: Modify build.js to Add Tab4 Assembly and Sub-Tab JS

**Files:**
- Modify: `build.js`

- [ ] **Step 1: Add tab4 assembly block after tab3**

Insert after the `tab3` const block (around line 55):

```javascript
// ===== 组装 Tab 4：2015-2025伟长真题分析 =====
const tab4 = `
      <!-- ===== TAB 4: 2015-2025伟长真题分析 ===== -->
      <section class="tab-content" id="tab-3">
        <div class="card" style="margin-bottom: 0;">
          <div style="display: flex; gap: 12px; margin-bottom: 20px; justify-content: center;">
            <button class="sub-tab-btn active" onclick="showSubTab(0)">原题汇总</button>
            <button class="sub-tab-btn" onclick="showSubTab(1)">题型分析</button>
          </div>
        </div>
        <div id="tab4-sub-container">
          ${read('tab4-questions.html')}
          ${read('tab4-charts.html')}
        </div>
      </section>
`;
```

- [ ] **Step 2: Add tab4 to the HTML template body**

After `${tab3}` in the template string, add `${tab4}` on a new line.

- [ ] **Step 3: Add 4th navigation button**

In the `<nav class="tab-nav">` section, after the 3rd button, add:

```html
        <button class="tab-btn" onclick="showTab(3)">2015-2025伟长真题分析</button>
```

- [ ] **Step 4: Add showSubTab function to the script block**

Inside the `<script>` tag, after the keyboard nav code, add:

```javascript
    // Sub-tab switching (inside Tab 4)
    function showSubTab(index) {
      const container = document.getElementById('tab4-sub-container');
      if (!container) return;
      const buttons = container.parentElement.querySelectorAll('.sub-tab-btn');
      const contents = container.querySelectorAll('.sub-content');
      buttons.forEach((b, i) => b.classList.toggle('active', i === index));
      contents.forEach((c, i) => c.classList.toggle('active', i === index));
    }
```

- [ ] **Step 5: Update keyboard nav to handle 4 tabs**

Change the keyboard nav code from `tabs.length - 1` check to ensure it works with 4 tabs (it already does since it uses `tabs.length`). No change needed, but verify it exists.

---

### Task 4: Add CSS for Sub-Tab Buttons and Chart Grid

**Files:**
- Modify: `style.css`

- [ ] **Step 1: Append sub-tab button styles at end of file**

```css
/* ===== Sub-tab buttons (inside Tab 4) ===== */
.sub-tab-btn {
  height: 42px;
  padding: 0 28px;
  border: none;
  border-radius: 10px;
  font-size: 18px;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.25s ease;
  background: var(--border);
  color: var(--text-secondary);
}

.sub-tab-btn:hover {
  background: #CBD5E1;
  color: var(--text);
}

.sub-tab-btn.active {
  background: var(--blue);
  color: #fff;
  box-shadow: 0 3px 12px rgba(77,109,179,0.3);
}

/* ===== Chart Grid ===== */
.chart-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  margin-top: 16px;
}

.chart-item img {
  width: 100%;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
}

/* Sub-content toggle */
#tab4-sub-container .sub-content {
  display: none;
}

#tab4-sub-container .sub-content.active {
  display: block;
  animation: fadeIn 0.35s ease;
}
```

---

### Task 5: Build and Verify

**Files:**
- Modify: `index.html` (auto-generated)

- [ ] **Step 1: Run build script**

Run: `node build.js`
Expected: `Build complete: index.html generated.`

- [ ] **Step 2: Verify index.html contains new tab**

Run: `grep -n "2015-2025伟长真题分析" index.html`
Expected: matching line with the new tab button

- [ ] **Step 3: Verify index.html contains showSubTab function**

Run: `grep -n "showSubTab" index.html`
Expected: matching line with the function definition

- [ ] **Step 4: Verify index.html contains tab4 data table**

Run: `grep -n "tab4-questions" index.html || grep -c "<tr><td>2015</td>" index.html`
Expected: many matches for data rows

---

## Self-Review Checklist

1. **Spec coverage:** All requirements covered — new tab, sub-tabs, data table, charts, atomicity.
2. **Placeholder scan:** No TBD/TODO. All code blocks are complete.
3. **Type consistency:** `showSubTab` is a new function, doesn't conflict with existing code.
