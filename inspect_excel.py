import pandas as pd

xls = pd.ExcelFile('D:/For直播/历年试卷分析/伟长真题分析.xlsx')
print('Sheets:', xls.sheet_names)
for sheet in xls.sheet_names:
    df = pd.read_excel(xls, sheet_name=sheet)
    print(f'\n--- Sheet: {sheet} ---')
    print(df.head(20).to_string(index=False))
    print(f'Shape: {df.shape}')
