"""一次性脚本：生成 16 篇官方库 JSON。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "data" / "posts"
POSTS_DIR.mkdir(parents=True, exist_ok=True)

POSTS = [
    {
        "id": "D-01",
        "display_name": "穿搭分享·学生平价OOTD",
        "track": "穿搭分享",
        "category": "美妆穿搭",
        "substyle_name": "学生平价 OOTD 清单体",
        "content_type": "图文",
        "content_type_hint": "图文适合 OOTD 清单与旁注种草；系统比例课建议看视频",
        "blogger_type": "小个子/学生党穿搭博主（多图 OOTD + 清单旁注）",
        "beginner_friendly_reason": "手机对镜即可拍；清单体结构固定，照模板填空即可周更",
        "target_audience": "爱打扮、预算有限的学生和打工人",
        "match_keywords": ["学生", "平价", "穿搭", "小个子", "通勤", "审美"],
        "difficulty": "低",
        "growth_speed": "快",
        "post": """标题：158小个子｜5套早春通勤穿搭，同事追着问链接！

小个子姐妹看过来！这5套都是我亲测显高10cm的搭配公式👇

Look1：高腰直筒裤+短针织，三七分立马拉长比例；
Look2：同色系套装，视觉延伸不截断；
Look3：V领+A字裙，脖子长了腿也长了；
Look4：小白鞋+九分裤，清爽利落不压身高；
Look5：腰带一系，腰线出来气质翻倍。

全部单品200元以内，学生党/打工人都能抄作业。收藏这篇，下周穿搭不用愁！""",
    },
    {
        "id": "D-02",
        "display_name": "穿搭分享·一套一公式",
        "track": "穿搭分享",
        "category": "美妆穿搭",
        "substyle_name": "一套一公式旁注体",
        "content_type": "图文",
        "content_type_hint": "图文每套图旁一句比例公式；完整理论课更适合视频",
        "blogger_type": "小个子显高博主（OOTD + 旁注公式）",
        "beginner_friendly_reason": "一套图配一句公式，复制成本低",
        "target_audience": "150-165cm 想显高显瘦的姐妹",
        "match_keywords": ["小个子", "显高", "穿搭", "公式", "审美"],
        "difficulty": "低",
        "growth_speed": "中",
        "post": """标题：160cm｜3套显高公式，亲测有效！

同样身高160，为什么有人显165有人显155？差别就在这3个公式👇

Look1 通勤：短上衣+高腰裤=三七分，视觉腿长立刻+5cm；
Look2 约会：V领+收腰裙，脖子线条拉长不显壮；
Look3 周末：同色系上下装，不被腰线截断。

每套我只写一句公式，照着抄就不会出错。小个子姐妹收藏！""",
    },
    {
        "id": "D-03",
        "display_name": "穿搭分享·通勤场景",
        "track": "穿搭分享",
        "category": "美妆穿搭",
        "substyle_name": "通勤场景 OOTD 体",
        "content_type": "图文",
        "content_type_hint": "图文适合场景化 OOTD + 单品说明",
        "blogger_type": "实习/通勤穿搭博主",
        "beginner_friendly_reason": "场景明确，用户知道什么时候发什么",
        "target_audience": "实习、上班、面试的职场新人",
        "match_keywords": ["通勤", "实习", "上班", "穿搭", "上班族"],
        "difficulty": "中",
        "growth_speed": "中",
        "post": """标题：实习生一周通勤穿搭｜4套平价不出错

实习第一周不知道穿什么？这4套我穿去公司零翻车👇

周一正式：白衬衫+九分西裤，利落不刻板；
周三会议：针织开衫+半裙，温柔专业；
周五 casual：条纹衫+直筒牛仔裤，松弛但不随便；
面试日：藏青套装+低跟乐福，稳重加分。

单品均300内，打工人衣柜里大概率都有。收藏抄作业！""",
    },
    {
        "id": "D-04",
        "display_name": "穿搭分享·风格单品种草",
        "track": "穿搭分享",
        "category": "美妆穿搭",
        "substyle_name": "风格向单品种草体",
        "content_type": "图文",
        "content_type_hint": "图文适合双品对比、设计款旁注种草",
        "blogger_type": "轻熟/设计款穿搭博主（Outfitcheck）",
        "beginner_friendly_reason": "单品深挖可持续系列更新",
        "target_audience": "有审美、初职轻熟人群",
        "match_keywords": ["风格", "种草", "审美", "轻熟", "接广告"],
        "difficulty": "中",
        "growth_speed": "慢",
        "post": """标题：165 Outfitcheck｜左平价右设计，哪套更通勤？

同样预算500，左边基础款 vs 右边设计款，上班你会选哪套？

左：优衣库针织+ZARA半裙，安全牌不出错；
右：小众设计衬衫+垂感西裤，质感升级一档。

我的结论：日常周三选左，重要会议选右。店名价格都标图上了，自行种草～""",
    },
    {
        "id": "G-01",
        "display_name": "干货教程·0粉起号",
        "track": "干货教程",
        "category": "自媒体运营",
        "substyle_name": "0 粉起号步骤体",
        "content_type": "图文",
        "content_type_hint": "图文适合步骤清单；案例演示可配视频",
        "blogger_type": "起号干货博主（步骤清晰、清单体）",
        "beginner_friendly_reason": "结构固定，照模板填空即可产出",
        "target_audience": "完全新手、0粉想起号的创作者",
        "match_keywords": ["起号", "0粉", "自媒体", "副业", "涨粉"],
        "difficulty": "中",
        "growth_speed": "中",
        "post": """标题：别再瞎忙了！大厂运营教你3招搞定小红书起号

如果你也是0粉新手博主，听我一句劝，起号千万别一上来就发硬广。

第一步：先用「爆款搜索法」找出自己赛道的3个对标账号；
第二步：然后利用「标题公式」去拆解他们的前10篇高赞笔记；
第三步：最后按「填空模板」批量产出10条及格线以上的内容。

坚持21天，你会发现账号从0到1真的没那么难。评论区扣「起号」，我把模板发你。""",
    },
    {
        "id": "G-02",
        "display_name": "干货教程·标题公式",
        "track": "干货教程",
        "category": "自媒体运营",
        "substyle_name": "标题公式清单体",
        "content_type": "图文",
        "content_type_hint": "图文适合公式清单收藏",
        "blogger_type": "运营干货博主（标题方法论）",
        "beginner_friendly_reason": "会写内容但标题弱的人可直接套用",
        "target_audience": "有内容但不会写标题的新手",
        "match_keywords": ["标题", "公式", "爆款", "写作", "分析"],
        "difficulty": "低",
        "growth_speed": "快",
        "post": """标题：5个爆款标题公式，0粉也能写出高点击

标题决定了80%的打开率！分享我常用的5个公式👇

公式1：数字+人群+痛点（例：3招让大学生也能月更30条）
公式2：千万别+错误做法（例：千万别这样写小红书标题）
公式3：身份+教你+数字招（例：运营教你3招搞定起号）
公式4：结果倒推（例：靠这5个标题我涨粉1万）
公式5：提问式（例：25岁做自媒体晚了吗？）

每个公式我都附了1个填空例子，收藏直接套！""",
    },
    {
        "id": "G-03",
        "display_name": "干货教程·避坑清单",
        "track": "干货教程",
        "category": "自媒体运营",
        "substyle_name": "避坑清单体",
        "content_type": "图文",
        "content_type_hint": "图文适合错误vs正确对比清单",
        "blogger_type": "自媒体避坑博主",
        "beginner_friendly_reason": "反差钩子强，新手共鸣高",
        "target_audience": "怕走弯路的新手博主",
        "match_keywords": ["避坑", "起号", "副业", "分析"],
        "difficulty": "低",
        "growth_speed": "中",
        "post": """标题：起号千万别做这5件事！我踩过的坑你别再踩

做博主3个月，这5个雷我全踩过，帮你省时间👇

❌ 雷区1：没有对标就乱发 → ✅ 先找3个同赛道账号
❌ 雷区2：标题自嗨 → ✅ 用搜索框验证用户需求
❌ 雷区3：日更低质内容 → ✅ 周更3条及格线以上
❌ 雷区4：不做首图 → ✅ 统一封面风格
❌ 雷区5：不发完就删 → ✅ 给笔记至少72小时曝光

收藏这篇，起号少绕半年弯路！""",
    },
    {
        "id": "G-04",
        "display_name": "干货教程·赛道定位",
        "track": "干货教程",
        "category": "自媒体运营",
        "substyle_name": "赛道定位/选题体",
        "content_type": "图文",
        "content_type_hint": "图文适合自测清单与判断标准",
        "blogger_type": "选题/定位顾问型博主",
        "beginner_friendly_reason": "解决「不知道发什么」的核心焦虑",
        "target_audience": "不知道选什么赛道的人",
        "match_keywords": ["赛道", "选题", "定位", "迷茫", "分析"],
        "difficulty": "中",
        "growth_speed": "慢",
        "post": """标题：不知道发什么？4个问题帮你定赛道

很多人不是不会写，是不知道写什么。自测这4问👇

1. 你愿意免费聊3小时的话题是什么？
2. 朋友常问你哪类问题？
3. 你能坚持产出50条而不腻的方向？
4. 小红书搜索下拉词里，哪个你有表达优势？

4问里能重合2个以上，就是值得试的赛道。评论区留下你的答案，我帮你看！""",
    },
    {
        "id": "E-01",
        "display_name": "情绪共鸣·年龄焦虑",
        "track": "情绪共鸣",
        "category": "个人成长",
        "substyle_name": "年龄阶段焦虑体",
        "content_type": "图文",
        "content_type_hint": "图文适合短叙事与提问式标题",
        "blogger_type": "成长类博主（年龄/阶段焦虑）",
        "beginner_friendly_reason": "真诚表达即可，门槛低",
        "target_audience": "20-30岁迷茫期年轻人",
        "match_keywords": ["焦虑", "年龄", "迷茫", "学生", "转行"],
        "difficulty": "低",
        "growth_speed": "中",
        "post": """标题：25岁还没找到方向，正常吗？

刷朋友圈看到同龄人晒offer、晒结婚、晒旅行，突然问自己：我是不是落后了？

其实25岁迷茫的人远比你想的多。你不是不够努力，是选择太多反而 paralysis。

今天想告诉同样焦虑的你：慢一点没关系，但别停下来。

#个人成长 #25岁 #焦虑""",
    },
    {
        "id": "E-02",
        "display_name": "情绪共鸣·破防叙事",
        "track": "情绪共鸣",
        "category": "个人成长",
        "substyle_name": "破防叙事体",
        "content_type": "图文",
        "content_type_hint": "图文适合短叙事与金句共鸣",
        "blogger_type": "成长类博主（真实脆弱、金句、共情）",
        "beginner_friendly_reason": "不需要硬核技能，真诚表达即可",
        "target_audience": "善于感受、愿意分享心路历程的人",
        "match_keywords": ["情绪", "破防", "成长", "表达", "记录生活"],
        "difficulty": "低",
        "growth_speed": "中",
        "post": """标题：25岁还没找到方向，正常吗？

昨天刷到一条笔记，突然破防了。

「看着同龄人都在发光，只有自己在原地踏步。」——这句话我存了整整一年。

其实不是你不够努力，是你一直在用别人的地图找自己的路。

今天想告诉同样焦虑的你：慢一点没关系，但别停下来。我们一起，慢慢变好吧。

#个人成长 #焦虑 #25岁""",
    },
    {
        "id": "E-03",
        "display_name": "情绪共鸣·写给同类人",
        "track": "情绪共鸣",
        "category": "个人成长",
        "substyle_name": "写给同类人体",
        "content_type": "图文",
        "content_type_hint": "图文适合身份点名 + 共情信件体",
        "blogger_type": "细分人群共情博主",
        "beginner_friendly_reason": "结构清晰：点名→我想告诉你→收尾",
        "target_audience": "有明确身份标签的细分人群",
        "match_keywords": ["写给", "同类", "情绪", "表达", "转行"],
        "difficulty": "低",
        "growth_speed": "中",
        "post": """标题：写给同样在大四迷茫的你

如果你也在纠结考研、就业、还是转行，这条是写给你的。

我想告诉你：你不需要现在就有标准答案。大多数人都是边走边看清的。

允许自己试错，允许慢半拍。你已经在路上了，这就够了。

#大四 #迷茫 #个人成长""",
    },
    {
        "id": "E-04",
        "display_name": "情绪共鸣·反内卷",
        "track": "情绪共鸣",
        "category": "个人成长",
        "substyle_name": "慢节奏/反内卷体",
        "content_type": "图文",
        "content_type_hint": "图文适合反常识观点 + 温柔收尾",
        "blogger_type": "反内卷/松弛感博主",
        "beginner_friendly_reason": "观点鲜明，互动评论多",
        "target_audience": "厌倦攀比、想要松弛感的人",
        "match_keywords": ["内卷", "慢", "松弛", "记录生活", "情绪"],
        "difficulty": "低",
        "growth_speed": "慢",
        "post": """标题：慢一点没关系，你不必和任何人比

最近总被「同龄人」绑架？刷到别人进步就焦虑？

其实每个人时间表不同。有人22岁毕业，有人25岁才找到方向，都不丢人。

今天想对自己说也对你说：不必用别人的速度，丈量你的价值。

#反内卷 #松弛感 #个人成长""",
    },
    {
        "id": "S-01",
        "display_name": "技能学习·剪辑入门",
        "track": "技能学习",
        "category": "技能成长",
        "substyle_name": "剪辑入门功能体",
        "content_type": "图文",
        "content_type_hint": "图文适合功能清单与步骤截图",
        "blogger_type": "剪辑/教程博主（步骤拆解）",
        "beginner_friendly_reason": "学会一项技能就能持续产出系列",
        "target_audience": "vlog新手、想提升成片质感的人",
        "match_keywords": ["剪辑", "剪映", "vlog", "拍摄剪辑", "视频"],
        "difficulty": "中",
        "growth_speed": "中",
        "post": """标题：剪映小白必看｜3个功能让你的 vlog 质感翻倍

学剪辑第一周，我只练了这3个功能，成片质感立刻不一样：

① 智能抠像——不会绿幕也能换背景；
② 曲线变速——告别无聊匀速画面；
③ 自动字幕+花字模板——省掉80%排版时间。

每条功能我都附了操作截图，跟着做5分钟就能上手。
收藏这篇，下次剪 vlog 直接套用！""",
    },
    {
        "id": "S-02",
        "display_name": "技能学习·学习路径",
        "track": "技能学习",
        "category": "技能成长",
        "substyle_name": "学习路径周计划体",
        "content_type": "图文",
        "content_type_hint": "图文适合时间轴与周计划清单",
        "blogger_type": "系统学习型博主",
        "beginner_friendly_reason": "路径清晰，可持续系列更新",
        "target_audience": "想系统学一项技能的人",
        "match_keywords": ["学习", "计划", "路径", "21天", "成长"],
        "difficulty": "中",
        "growth_speed": "慢",
        "post": """标题：自学剪辑21天计划｜第一周我只练这3件事

Day1-2：熟悉界面，剪一条30秒 vlog；
Day3-4：练转场+字幕，统一字体风格；
Day5-7：练BGM卡点，导出1080P。

第一周目标不是炫技，是「能稳定产出一条能看的视频」。第二周再学调色。

收藏按周打卡，别贪多！""",
    },
    {
        "id": "S-03",
        "display_name": "技能学习·AI办公",
        "track": "技能学习",
        "category": "技能成长",
        "substyle_name": "AI 工具办公体",
        "content_type": "图文",
        "content_type_hint": "图文适合场景+步骤+省时说明",
        "blogger_type": "AI效率/办公博主",
        "beginner_friendly_reason": "场景贴近打工人，易模仿",
        "target_audience": "办公/学习效率党",
        "match_keywords": ["AI", "办公", "效率", "副业", "分析"],
        "difficulty": "低",
        "growth_speed": "快",
        "post": """标题：打工人AI办公｜3步用ChatGPT做周报，省1小时

每周五写周报痛苦？试试这3步👇

Step1：把本周工作要点丢给AI，要求「STAR法则」；
Step2：让它生成3条数据化成果句；
Step3：你只做润色和排版。

我从2小时缩到20分钟。学生党写实习周报同样适用！

#AI办公 #效率 #打工人""",
    },
    {
        "id": "S-04",
        "display_name": "技能学习·英语方法",
        "track": "技能学习",
        "category": "技能成长",
        "substyle_name": "语言学习方法论体",
        "content_type": "图文",
        "content_type_hint": "图文适合方法清单与避坑",
        "blogger_type": "语言学习干货博主",
        "beginner_friendly_reason": "方法论可长期复用",
        "target_audience": "英语/考级学习人群",
        "match_keywords": ["英语", "四级", "学习", "方法", "学生"],
        "difficulty": "中",
        "growth_speed": "慢",
        "post": """标题：四级备考｜3个方法让我从380到520

不是天赋型选手，靠方法逆袭👇

方法1：每天20分钟精听，比刷100道选择题有用；
方法2：作文只背5个万能句型，考场上能套；
方法3：真题错题本，只复习错因不写流水账。

坚持6周，分数真的会变。学生党收藏！""",
    },
]

index = [
    {"id": p["id"], "display_name": p["display_name"], "track": p["track"]}
    for p in POSTS
]
with (ROOT / "data" / "index.json").open("w", encoding="utf-8") as f:
    json.dump(index, f, ensure_ascii=False, indent=2)

for p in POSTS:
    with (POSTS_DIR / f"{p['id']}.json").open("w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)

print(f"Created {len(POSTS)} posts in {POSTS_DIR}")
