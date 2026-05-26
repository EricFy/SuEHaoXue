import pandas as pd
import json
import os

# 课程大纲知识点（从暑假/秋季大纲提取）
summer_topics = [
    "数形结合", "分数裂项", "归纳递推", "整数裂项", "通项归纳",
    "弦图", "特殊图形", "正多边形", "图解行程", "St图", "vt图", "柳卡图",
    "多次相遇", "追及问题", "立体图形", "空间想象", "展开图", "三视图",
    "体积运算", "表面积运算", "切片法", "标数法", "染色计数",
    "经典应用题", "和差倍问题", "盈亏问题", "平均数问题", "鸡兔同笼", "牛吃草",
    "经济问题", "利润", "成本", "售价", "税率", "分段计费", "方案选择", "纳税问题",
    "工程问题", "合作工程", "工作效率", "方程法", "进位制", "整除特征",
]

autumn_topics = [
    "圆柱", "圆锥", "水中浸物", "完全浸没", "不完全浸没",
    "旋转", "轨迹", "点动成线", "线扫成面", "面转成体", "绳子扫面积", "图形旋转",
    "抽屉原理", "最不利原则", "变速问题", "比例法", "环形跑道",
    "操作问题", "统筹问题", "整体思想", "反面考虑", "排除法",
    "算两次", "等量关系", "分数应用题", "比例应用题", "百分数应用题",
    "复合图形", "周长", "面积", "比例模型",
    "数论综合", "整除特征", "余数性质", "质数", "合数", "因数", "倍数",
    "同余问题", "剩余问题",
]

all_course_topics = summer_topics + autumn_topics

# 扩展关键词映射：当精确匹配失败时，用这些关键词做模糊匹配
topic_keyword_map = {
    "经济问题": ["经济", "利润", "成本", "售价", "纳税", "税率", "折扣", "优惠", "工资", "方案", "计费", "保险", "理财", "股票"],
    "工程问题": ["工程", "工作效率", "合作", "单独完成"],
    "分段计费": ["计费", "分段", "水费", "电费", "阶梯"],
    "浓度问题": ["浓度", "稀释", "溶质", "溶液"],
    "盈亏问题": ["盈亏"],
    "平均数问题": ["平均数"],
    "鸡兔同笼": ["鸡兔"],
    "牛吃草": ["牛吃草"],
    "和差倍问题": ["和差倍"],
    "比例应用题": ["比例应用"],
    "分数应用题": ["分数应用"],
    "百分数应用题": ["百分数应用", "百分率"],
    "经典应用题": ["应用"],
}

# 读取真题数据
xls = pd.ExcelFile('D:/For直播/历年试卷分析/伟长真题分析.xlsx')
sheet = xls.sheet_names[0]
df = pd.read_excel(xls, sheet_name=sheet)
df.columns = ['年份', '题号', '模块', '知识点', '难度']
original_topics = df['知识点'].astype(str).tolist()
modules = df['模块'].astype(str).tolist()

# 匹配逻辑
matched_count = 0
matched_by_module = {}
module_total = {}

for topic, module in zip(original_topics, modules):
    module_total[module] = module_total.get(module, 0) + 1
    matched = False
    for course_topic in all_course_topics:
        if course_topic in topic or topic in course_topic:
            matched = True
            break
        # 扩展关键词模糊匹配
        if course_topic in topic_keyword_map:
            for kw in topic_keyword_map[course_topic]:
                if kw in topic:
                    matched = True
                    break
            if matched:
                break
    if matched:
        matched_count += 1
        matched_by_module[module] = matched_by_module.get(module, 0) + 1

# 总体统计
total = len(original_topics)
overall_rate = round(matched_count / total * 100, 1)
unmatched_count = total - matched_count

# 模块统计
module_stats = []
for module, total_count in module_total.items():
    match_count = matched_by_module.get(module, 0)
    rate = round(match_count / total_count * 100, 1)
    module_stats.append({
        "module": module,
        "total": int(total_count),
        "matched": int(match_count),
        "rate": rate
    })

# 输出数据供 ECharts 使用
data = {
    "overall": {
        "total": total,
        "matched": matched_count,
        "unmatched": unmatched_count,
        "rate": overall_rate
    },
    "modules": module_stats,
    "summer_count": len(summer_topics),
    "autumn_count": len(autumn_topics),
    "course_total": len(all_course_topics)
}

output_path = 'D:/For直播/src/data/coverage.json'
os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'总体覆盖度: {overall_rate}% ({matched_count}/{total})')
print('模块覆盖度:')
for s in module_stats:
    print(f"  {s['module']}: {s['rate']}% ({s['matched']}/{s['total']})")
print(f'数据已写入: {output_path}')
