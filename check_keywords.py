import pandas as pd

xls = pd.ExcelFile('D:/For直播/历年试卷分析/伟长真题分析.xlsx')
sheet = xls.sheet_names[0]
df = pd.read_excel(xls, sheet_name=sheet)
df.columns = ['年份', '题号', '模块', '知识点', '难度']

keywords = ['工程', '经济', '计费', '利润', '成本', '售价', '纳税', '税率', '浓度', '盈亏']
for kw in keywords:
    matches = df[df['知识点'].astype(str).str.contains(kw, na=False)]
    if len(matches) > 0:
        print(f'\n=== 包含"{kw}"的题目 ({len(matches)}题) ===')
        for _, row in matches.iterrows():
            print(f"  [{row['模块']}] {row['知识点']}")
