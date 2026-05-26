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
