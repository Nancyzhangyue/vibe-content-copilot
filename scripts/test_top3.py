# -*- coding: utf-8 -*-
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.profile import format_profile
from core.library import recommend_top3


def show(label, identity, interests, skills, goals, extra=""):
    p = format_profile(identity, extra, interests, "", skills, "", goals, "")
    top3 = recommend_top3(p)
    line = " | ".join(f"{x['id']}({x.get('match_score')})" for x in top3)
    print(f"{label}: {line}")


show("仅学生+涨粉(无兴趣技能)", "学生", [], [], ["涨粉"])
show("学生+穿搭+审美+涨粉", "学生", ["穿搭"], ["审美能力"], ["涨粉"])
show("学生+学习成长+写作+涨粉", "学生", ["学习成长"], ["写作能力"], ["涨粉"])
show("学生+情绪+表达+涨粉", "学生", ["情绪表达"], ["表达能力"], ["涨粉"])
show("转行+学习+分析+涨粉", "转行", ["学习成长", "副业赚钱"], ["分析能力"], ["涨粉"])
