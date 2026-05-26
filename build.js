/**
 * 苏E好学 - 页面构建脚本
 * 将 src/sections/ 下的各模块拼接成最终的 index.html
 * 用法：node build.js
 */

const fs = require('fs');
const path = require('path');

const BASE_DIR = __dirname;
const SRC_DIR = path.join(BASE_DIR, 'src', 'sections');

function read(file) {
  return fs.readFileSync(path.join(SRC_DIR, file), 'utf8');
}

// ===== 组装 Tab 1：机构实力 =====
const tab1 = `
      <!-- ===== TAB 1: 机构介绍 ===== -->
      <section class="tab-content active" id="tab-0">
        ${read('tab1-hero.html')}
        <div class="two-col">
          ${read('tab1-research.html')}
          <div style="display: flex; flex-direction: column; gap: 24px;">
            ${read('tab1-systems.html')}
            ${read('tab1-partners.html')}
          </div>
        </div>
        ${read('tab1-stats.html')}
        ${read('tab1-honors.html')}
      </section>
`;

// ===== 组装 Tab 2：课程大纲 =====
const tab2 = `
      <!-- ===== TAB 2: 课程大纲 ===== -->
      <section class="tab-content" id="tab-1">
        ${read('tab2-hero.html')}
        ${read('tab2-schedule.html')}
        <div class="card" style="margin-bottom: 12px;">
          <div style="display: flex; gap: 12px; margin-bottom: 20px; justify-content: center;">
            <button class="sub-tab-btn active" onclick="showSubTab2(0)">暑假大纲</button>
            <button class="sub-tab-btn" onclick="showSubTab2(1)">秋季大纲</button>
            <button class="sub-tab-btn" onclick="showSubTab2(2)">知识点覆盖度</button>
          </div>
        </div>
        <div id="tab2-sub-container">
          <div class="sub-content active" id="sub2-0">
            ${read('tab2-summer.html')}
          </div>
          <div class="sub-content" id="sub2-1">
            ${read('tab2-autumn.html')}
          </div>
          <div class="sub-content" id="sub2-2">
            ${read('tab2-coverage.html')}
          </div>
        </div>
      </section>
`;

// ===== 组装 Tab 3：班级信息 =====
const tab3 = `
      <!-- ===== TAB 3: 班级信息 ===== -->
      <section class="tab-content" id="tab-2">
        ${read('tab3-campuses.html')}
        ${read('tab3-calendars.html')}
        ${read('tab3-schedule.html')}
        ${read('tab3-teachers.html')}
      </section>
`;

// ===== 组装 Tab 4：2015-2025伟长真题分析 =====
const tab4 = `
      <!-- ===== TAB 4: 2015-2025伟长真题分析 ===== -->
      <section class="tab-content" id="tab-3">
        <div class="card" style="margin-bottom: 12px;">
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

// ===== 页面框架 =====
const html = `<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>苏E好学 - 26年暑秋课程</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;600;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div id="canvas-wrap">
    <div id="canvas">
      <!-- Header -->
      <header>
        <div class="header-logo">
          <img src="logo.png" alt="苏E好学">
          <span class="header-title">苏E好学 | 26年暑秋课程</span>
        </div>
        <div class="header-sub">培优培尖 · 择校竞赛</div>
      </header>

      <!-- Tab Nav -->
      <nav class="tab-nav">
        <button class="tab-btn active" onclick="showTab(0)">机构介绍</button>
        <button class="tab-btn" onclick="showTab(1)">课程大纲</button>
        <button class="tab-btn" onclick="showTab(2)">班级信息</button>
        <button class="tab-btn" onclick="showTab(3)">2015-2025伟长真题分析</button>
      </nav>

${tab1}
${tab2}
${tab3}
${tab4}
    </div>
    <!-- 联系我们浮动卡片 -->
    <aside class="contact-float">
      <div class="contact-label" onclick="toggleContact()">联系我们</div>
      <div class="contact-content" id="contact-panel">
        <div class="qr-wrap">
          <img src="苏E好学二维码.jpg" alt="苏E好学">
          <span class="qr-name">苏E好学</span>
        </div>
        <div class="qr-wrap">
          <img src="小E同学二维码.jpg" alt="小E同学">
          <span class="qr-name">小E同学</span>
        </div>
      </div>
    </aside>
  </div>

  <script>
    // Page layout: natural full-width, no fixed canvas scaling
    function fitCanvas() {
      // No-op: content flows naturally to fill the viewport
    }

    // Tab Switching
    function showTab(index) {
      const tabs = document.querySelectorAll('.tab-btn');
      const contents = document.querySelectorAll('.tab-content');
      tabs.forEach((t, i) => t.classList.toggle('active', i === index));
      contents.forEach((c, i) => c.classList.toggle('active', i === index));
    }

    // Sub-tab switching (inside Tab 4)
    function showSubTab(index) {
      const container = document.getElementById('tab4-sub-container');
      if (!container) return;
      const buttons = container.parentElement.querySelectorAll('.sub-tab-btn');
      const contents = container.querySelectorAll('.sub-content');
      buttons.forEach((b, i) => b.classList.toggle('active', i === index));
      contents.forEach((c, i) => c.classList.toggle('active', i === index));
      if (index === 1 && typeof window._tab4ChartsInit === 'function') {
        setTimeout(window._tab4ChartsInit, 50);
      }
    }

    // Sub-tab switching (inside Tab 2)
    function showSubTab2(index) {
      const container = document.getElementById('tab2-sub-container');
      if (!container) return;
      const buttons = container.parentElement.querySelectorAll('.sub-tab-btn');
      const contents = container.querySelectorAll('.sub-content');
      buttons.forEach((b, i) => b.classList.toggle('active', i === index));
      contents.forEach((c, i) => c.classList.toggle('active', i === index));
      if (index === 2 && typeof window._tab2CoverageInit === 'function') {
        setTimeout(window._tab2CoverageInit, 50);
      }
    }

    // Keyboard nav
    document.addEventListener('keydown', function(e) {
      const tabs = document.querySelectorAll('.tab-btn');
      let current = Array.from(tabs).findIndex(t => t.classList.contains('active'));
      if (e.key === 'ArrowRight' && current < tabs.length - 1) showTab(current + 1);
      if (e.key === 'ArrowLeft' && current > 0) showTab(current - 1);
    });

    // Contact sidebar toggle
    function toggleContact() {
      const panel = document.getElementById('contact-panel');
      panel.classList.toggle('open');
    }
  </script>
</body>
</html>
`;

fs.writeFileSync(path.join(BASE_DIR, 'index.html'), html, 'utf8');
console.log('Build complete: index.html generated.');
