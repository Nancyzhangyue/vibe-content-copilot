"""官方赛道库加载与匹配。"""

from __future__ import annotations

import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
INDEX_PATH = DATA_DIR / "index.json"
POSTS_DIR = DATA_DIR / "posts"


def load_index() -> list[dict]:
    with INDEX_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def load_post(post_id: str) -> dict:
    path = POSTS_DIR / f"{post_id}.json"
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def load_all_posts() -> list[dict]:
    posts = []
    for item in load_index():
        posts.append(load_post(item["id"]))
    return posts


def library_summary() -> str:
    lines = []
    for post in load_all_posts():
        lines.append(
            f"- **{post['display_name']}**（{post['category']}）"
            f"｜子风格：{post['id']} {post['substyle_name']}"
            f"｜内容形态：{post['content_type']}"
            f"｜对标：{post['blogger_type']}"
            f"｜适合：{post['target_audience']}"
            f"｜匹配词：{', '.join(post['match_keywords'])}"
        )
    return "\n".join(lines)


def score_post_for_profile(post: dict, profile: dict) -> int:
    """规则匹配分，演示模式与无 API 时的粗排。"""
    score = 0
    blob = " ".join(
        [
            profile["identity"],
            profile["identity_extra"],
            " ".join(profile["interests"]),
            profile["interest_extra"],
            " ".join(profile["skills"]),
            profile["skill_extra"],
            " ".join(profile["goals"]),
            profile["goal_extra"],
        ]
    ).lower()

    for kw in post.get("match_keywords", []):
        if kw.lower() in blob:
            score += 12

    identity_map = {
        "学生": ["学生", "平价", "校园", "实习", "四级", "备考"],
        "上班族": ["通勤", "打工人", "办公", "职场"],
        "转行": ["转行", "迷茫", "焦虑", "方向"],
        "自由职业": ["副业", "起号", "自媒体", "运营"],
    }
    for hint in identity_map.get(profile["identity"], []):
        if hint in blob or any(hint in k for k in post.get("match_keywords", [])):
            score += 4

    interest_map = {
        "穿搭": ["D-"],
        "美妆": ["D-"],
        "学习成长": ["G-", "S-", "E-"],
        "副业赚钱": ["G-"],
        "情绪表达": ["E-"],
        "Vlog生活": ["S-01", "S-02", "D-"],
    }
    for interest in profile["interests"]:
        prefixes = interest_map.get(interest, [])
        if any(post["id"].startswith(p) for p in prefixes):
            score += 8

    skill_map = {
        "写作能力": ["G-", "E-"],
        "审美能力": ["D-"],
        "表达能力": ["E-", "G-"],
        "拍摄剪辑": ["S-01", "S-02", "D-"],
        "分析能力": ["G-"],
    }
    for skill in profile["skills"]:
        prefixes = skill_map.get(skill, [])
        if any(post["id"].startswith(p) for p in prefixes):
            score += 8

    goal_map = {
        "涨粉": ["G-01", "D-01", "D-02"],
        "接广告": ["D-04", "G-02"],
        "找工作作品集": ["S-", "G-"],
        "记录生活": ["E-", "D-", "S-01"],
    }
    for goal in profile["goals"]:
        ids = goal_map.get(goal, [])
        if any(post["id"].startswith(i.replace("-", "")) or post["id"] == i for i in ids):
            score += 6
        if post["id"] in ids:
            score += 10

    return score


def recommend_top3(profile: dict) -> list[dict]:
    ranked = sorted(
        load_all_posts(),
        key=lambda p: score_post_for_profile(p, profile),
        reverse=True,
    )
    top = ranked[:3]
    max_score = score_post_for_profile(top[0], profile) if top else 1
    for i, post in enumerate(top):
        raw = score_post_for_profile(post, profile)
        post = dict(post)
        post["match_score"] = raw
        post["match_pct"] = min(98, max(62, 70 + raw - (max_score - raw) * 2) - i * 4)
        top[i] = post
    return top
