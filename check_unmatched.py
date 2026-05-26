import pandas as pd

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

xls = pd.ExcelFile('D:/For直播/历年试卷分析/伟长真题分析.xlsx')
sheet = xls.sheet_names[0]
df = pd.read_excel(xls, sheet_name=sheet)
df.columns = ['年份', '题号', '模块', '知识点', '难度']

for _, row in df.iterrows():
    topic = str(row['知识点'])
    matched = False
    for course_topic in all_course_topics:
        if course_topic in topic or topic in course_topic:
            matched = True
            break
    if not matched:
        print(f"[{row['模块']}] {topic}")
