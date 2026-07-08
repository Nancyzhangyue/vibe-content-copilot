# -*- coding: utf-8 -*-
"""Write S-04.json — 英语口语七步法。"""
import json
from pathlib import Path

post_body = (
    "标题：个人认为目前最有效的口语暴涨法（干货版）\n\n"
    "从 23 年开始自己记录英语口语笔记，再到现在，我已经整理了上万字的笔记，"
    "3000+ 条词汇和短语，10w+ 同行小伙伴，真的感谢大家支持。\n"
    "今天分享我自己这几年总结出来的英语口语学习法！\n\n"
    "很多年前学新概念的时候，书里有一段教程写得非常好，可惜很多人没能真正理解：\n"
    "Nothing should be spoken before it has been heard —— 听到的再说\n"
    "Nothing should be spoken before it has been spoken —— 说过的再读\n"
    "Nothing should be written before it has been read —— 读过的再写\n\n"
    "发现没有，其实最有效的路径就是我们经常说的「听-说-读-写」："
    "先听，就像一个不会说话的 baby 一样先听别人说什么；"
    "再说出你听到的；然后阅读，深入学习这段话的单词和语法；"
    "学会了之后再自己写出来。\n\n"
    "——\n\n"
    "【在此基础上 · 我的七步法】\n"
    "每次选取一个英语段落作为材料，用七步法逐步吃透它：\n\n"
    "① 听：跟着音频盲听，了解大意\n"
    "② 说：带着英文字幕跟读音频，跟不上可以调慢语速练习\n"
    "③ 读：对照中英字幕精读，弄明白每句话的意思\n"
    "④ 写：学习关键词，写下来例句和拓展表达\n\n"
    "反复重复上述步骤直到熟练，再进入接下来的练习——\n\n"
    "⑤ 初级练习：对照文字进行中英互译\n"
    "⑥ 中级练习：听写关键词，或直接听写、背诵全文\n"
    "⑦ 高级练习：用所学内容回答模拟场景练习题\n\n"
    "【坚持之后你会感到的变化】\n"
    "刚开始可能会觉得听不懂，说得磕磕巴巴。\n"
    "一段时间后会发现单词变得「眼熟」，很多句子也能很快地顺下来。\n"
    "然后你会感觉表达更加准确——"
    "比如以前只会用 good 描述所有事物，现在能用更准确的词描述它到底好在哪里。\n"
    "再后来你能连续说十几秒的句子，逐步加长到半分钟、一分钟的长段落，"
    "这个时候你会感到口语质的变化。\n\n"
    "我把自己几年来学过的内容，按照「七步法」整理成了 Daily English Podcast 系列。"
    "如果也想试试这套方法，可以在笔记下方或主页一起加入！"
    "希望大家新的一年都能口语 up！\n\n"
    "#每日英语 #英语地道表达 #英语口语 #英语单词 #英语学习打卡 #实用英语"
)

# Fix the New Concept quote - user had a typo in second line. Standard is:
# Nothing should be read before it has been spoken (说过的再读)
# Let me fix in post - I had wrong duplicate "spoken" in my draft

post_body = post_body.replace(
    "Nothing should be spoken before it has been spoken —— 说过的再读",
    "Nothing should be read before it has been spoken —— 说过的再读",
)

data = {
    "id": "S-04",
    "display_name": "技能学习·英语方法",
    "track": "技能学习",
    "category": "技能成长",
    "substyle_name": "语言学习方法论体",
    "content_type": "图文",
    "content_type_hint": "图文适合方法论+步骤清单；七步法细节若在原帖图片中，入库须把步骤文字一并录入",
    "blogger_type": "英语口语干货博主（听说法+七步练习体系）",
    "beginner_friendly_reason": "七步路径清晰，每步可执行，适合自学口语打卡",
    "target_audience": "想系统练口语、备考或日常英语提升的学习者",
    "match_keywords": [
        "英语",
        "口语",
        "学习",
        "方法",
        "学生",
        "四级",
        "打卡",
        "成长",
    ],
    "difficulty": "中",
    "growth_speed": "慢",
    "post": post_body,
}

path = Path(__file__).resolve().parent.parent / "data" / "posts" / "S-04.json"
with path.open("w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("OK", path)
