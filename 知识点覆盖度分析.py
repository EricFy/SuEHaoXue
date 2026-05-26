import pandas as pd

# ==================== 课程大纲知识点 ====================

# 暑假大纲知识点
summer_topics = [
    "数形结合",
    "分数裂项",
    "归纳递推",
    "整数裂项",
    "通项归纳",
    "弦图",
    "特殊图形",
    "正多边形",
    "图解行程",
    "St图",
    "vt图",
    "柳卡图",
    "多次相遇",
    "追及问题",
    "立体图形",
    "空间想象",
    "展开图",
    "三视图",
    "体积运算",
    "表面积运算",
    "切片法",
    "标数法",
    "染色计数",
    "经典应用题",
    "和差倍问题",
    "盈亏问题",
    "平均数问题",
    "鸡兔同笼",
    "牛吃草",
    "经济问题",
    "利润",
    "成本",
    "售价",
    "税率",
    "分段计费",
    "方案选择",
    "纳税问题",
    "工程问题",
    "合作工程",
    "工作效率",
    "方程法",
    "进位制",
    "整除特征",
]

# 秋季大纲知识点
autumn_topics = [
    "圆柱",
    "圆锥",
    "水中浸物",
    "完全浸没",
    "不完全浸没",
    "旋转",
    "轨迹",
    "点动成线",
    "线扫成面",
    "面转成体",
    "绳子扫面积",
    "图形旋转",
    "抽屉原理",
    "最不利原则",
    "变速问题",
    "比例法",
    "环形跑道",
    "操作问题",
    "统筹问题",
    "整体思想",
    "反面考虑",
    "排除法",
    "算两次",
    "等量关系",
    "分数应用题",
    "比例应用题",
    "百分数应用题",
    "复合图形",
    "周长",
    "面积",
    "比例模型",
    "数论综合",
    "整除特征",
    "余数性质",
    "质数",
    "合数",
    "因数",
    "倍数",
    "同余问题",
    "剩余问题",
]

# 合并暑假和秋季知识点
all_course_topics = summer_topics + autumn_topics

print("=" * 70)
print("课程大纲知识点统计")
print("=" * 70)
print(f"暑假知识点数量: {len(summer_topics)}")
print(f"秋季知识点数量: {len(autumn_topics)}")
print(f"总计知识点数量: {len(all_course_topics)}")
print()

# ==================== 原题汇总知识点 ====================

# 从Excel读取原题数据
df = pd.read_excel("历年试卷分析/伟长真题分析.xlsx", sheet_name="完整题目数据")
original_topics = df["知识点"].tolist()

print("=" * 70)
print("原题汇总知识点统计")
print("=" * 70)
print(f"题目总数: {len(original_topics)}")
print(f"知识点总数: {len(set(original_topics))}")
print()

# ==================== 知识点匹配分析 ====================

# 统计匹配情况
match_results = []
matched_original_topics = set()

for original_topic in original_topics:
    original_topic = str(original_topic)
    matched = False
    matched_course_topic = None
    
    for course_topic in all_course_topics:
        if course_topic in original_topic or original_topic in course_topic:
            matched = True
            matched_course_topic = course_topic
            matched_original_topics.add(original_topic)
            break
    
    match_results.append({
        "原题知识点": original_topic,
        "是否匹配": matched,
        "匹配的课程知识点": matched_course_topic
    })

# 创建结果DataFrame
result_df = pd.DataFrame(match_results)

# 统计匹配率
total_questions = len(result_df)
matched_questions = result_df["是否匹配"].sum()
match_rate = (matched_questions / total_questions) * 100

# 按模块统计匹配情况
df["是否匹配"] = result_df["是否匹配"]
module_match_stats = df.groupby("模块").agg(
    题目总数=("题号", "count"),
    匹配数量=("是否匹配", "sum"),
    匹配率=("是否匹配", lambda x: (x.sum() / len(x)) * 100)
).reset_index()

# ==================== 输出结果 ====================

print("=" * 70)
print("知识点覆盖度分析结果")
print("=" * 70)
print(f"题目总数: {total_questions}")
print(f"匹配题目数: {matched_questions}")
print(f"知识点覆盖度: {match_rate:.2f}%")
print()

print("=" * 70)
print("按模块统计匹配情况")
print("=" * 70)
print(module_match_stats.to_string(index=False))
print()

print("=" * 70)
print("未匹配的原题知识点")
print("=" * 70)
unmatched_topics = result_df[~result_df["是否匹配"]]["原题知识点"].unique()
for topic in unmatched_topics:
    print(f"  - {topic}")
print()

# ==================== 写入Excel报告 ====================
output_path = "知识点覆盖度分析报告.xlsx"
with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    # 匹配详情
    result_df.to_excel(writer, sheet_name="匹配详情", index=False)
    
    # 模块统计
    module_match_stats.to_excel(writer, sheet_name="模块统计", index=False)
    
    # 课程大纲知识点清单
    summer_df = pd.DataFrame({"暑假知识点": summer_topics})
    autumn_df = pd.DataFrame({"秋季知识点": autumn_topics})
    summer_df.to_excel(writer, sheet_name="暑假大纲知识点", index=False)
    autumn_df.to_excel(writer, sheet_name="秋季大纲知识点", index=False)

print(f"分析报告已生成：{output_path}")
