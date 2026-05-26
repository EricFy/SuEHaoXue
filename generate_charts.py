import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import os

# 尝试设置中文字体
font_candidates = ['Microsoft YaHei', 'SimHei', 'WenQuanYi Micro Hei', 'Noto Sans CJK SC', 'PingFang SC']
font_found = False
for font in font_candidates:
    try:
        plt.rcParams['font.family'] = font
        plt.rcParams['axes.unicode_minus'] = False
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, '测试', fontsize=12)
        plt.close(fig)
        print(f'Font set to: {font}')
        font_found = True
        break
    except Exception:
        continue

if not font_found:
    print('Warning: No suitable Chinese font found.')

# 品牌色
BLUE = '#4D6DB3'
GOLD = '#ECC83F'
BLUE_DARK = '#3B5A96'
COLORS = [BLUE, GOLD, '#16A34A', '#F97316', '#8B5CF6', '#EF4444', '#06B6D4']

os.makedirs('D:/For直播/output', exist_ok=True)

xls = pd.ExcelFile('D:/For直播/历年试卷分析/伟长真题分析.xlsx')
sheet_names = xls.sheet_names
print('Sheets:', sheet_names)

# Sheet 2 (index 1): 模块统计
df_module = pd.read_excel(xls, sheet_name=sheet_names[1])
print('Module stats columns:', df_module.columns.tolist())
print(df_module)

fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(df_module.iloc[:, 0], df_module.iloc[:, 1],
       color=COLORS[:len(df_module)], edgecolor='white', linewidth=1.2)
ax.set_title('各模块题目数量统计', fontsize=20, fontweight='bold', color=BLUE)
ax.set_xlabel('模块', fontsize=14, color='#4A5568')
ax.set_ylabel('数量', fontsize=14, color='#4A5568')
ax.tick_params(colors='#4A5568')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#E2E8F0')
ax.spines['bottom'].set_color('#E2E8F0')
for spine in ax.spines.values():
    spine.set_linewidth(1.5)
for i, v in enumerate(df_module.iloc[:, 1]):
    ax.text(i, v + 1, str(v), ha='center', va='bottom', fontsize=13, fontweight='bold', color=BLUE)
fig.tight_layout()
fig.savefig('D:/For直播/output/chart_module_stats.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close(fig)
print('Saved chart_module_stats.png')

# Sheet 3 (index 2): 难度统计
df_diff = pd.read_excel(xls, sheet_name=sheet_names[2])
print('Difficulty stats columns:', df_diff.columns.tolist())
print(df_diff)

fig, ax = plt.subplots(figsize=(8, 8))
colors_pie = [BLUE, GOLD, BLUE_DARK, '#16A34A', '#F97316']
wedges, texts, autotexts = ax.pie(df_diff.iloc[:, 1], labels=df_diff.iloc[:, 0], autopct='%1.1f%%',
                                   colors=colors_pie[:len(df_diff)], startangle=90,
                                   textprops={'fontsize': 14, 'color': '#4A5568'},
                                   wedgeprops={'edgecolor': 'white', 'linewidth': 2})
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(13)
ax.set_title('难度分布统计', fontsize=20, fontweight='bold', color=BLUE)
fig.tight_layout()
fig.savefig('D:/For直播/output/chart_difficulty_pie.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close(fig)
print('Saved chart_difficulty_pie.png')

# Sheet 4 (index 3): 模块难度交叉统计
df_cross = pd.read_excel(xls, sheet_name=sheet_names[3])
print('Cross stats columns:', df_cross.columns.tolist())
print(df_cross)

fig, ax = plt.subplots(figsize=(12, 7))
x = range(len(df_cross))
width = 0.6
categories = df_cross.columns[1:]
bar_colors = [BLUE, GOLD, BLUE_DARK, '#16A34A', '#F97316']
bottom = [0] * len(df_cross)

for idx, cat in enumerate(categories):
    values = df_cross[cat].tolist()
    ax.bar(x, values, width, label=cat, bottom=bottom,
           color=bar_colors[idx % len(bar_colors)], edgecolor='white', linewidth=1)
    bottom = [b + v for b, v in zip(bottom, values)]

ax.set_xticks(x)
ax.set_xticklabels(df_cross.iloc[:, 0], fontsize=13)
ax.set_title('各模块难度分布', fontsize=20, fontweight='bold', color=BLUE)
ax.set_xlabel('模块', fontsize=14, color='#4A5568')
ax.set_ylabel('题目数量', fontsize=14, color='#4A5568')
ax.tick_params(colors='#4A5568')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#E2E8F0')
ax.spines['bottom'].set_color('#E2E8F0')
ax.legend(title='难度', fontsize=12, title_fontsize=13, frameon=False)
fig.tight_layout()
fig.savefig('D:/For直播/output/chart_module_difficulty_stack.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close(fig)
print('Saved chart_module_difficulty_stack.png')

print('All charts generated successfully.')
