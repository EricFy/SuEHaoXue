import pandas as pd
import openpyxl

print("测试 pandas:", pd.__version__)
print("测试 openpyxl:", openpyxl.__version__)

# 简单测试
data = [("测试", 1, "模块A", "知识点A", "★★★☆☆")]
df = pd.DataFrame(data, columns=["年份","题号","模块","知识点","难度"])
print("DataFrame 创建成功:")
print(df)

output_path = "test_output.xlsx"
with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="测试", index=False)
print(f"✅ Excel 文件已生成：{output_path}")
