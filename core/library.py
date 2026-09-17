"""官方赛道库加载与匹配。"""

from __future__ import annotations

import json
from pathlib import Path

from core.coverage import build_coverage_note, match_strength
from core.feedback import feedback_boost

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
INDEX_PATH = DATA_DIR / "index.json"
POSTS_DIR = DATA_DIR / "posts"

# ── 规则权重（兴趣 / 技能 / 目标同级；身份看时间契合；关键词补充）──
SCORE_INTEREST = 15
SCORE_SKILL = 15
SCORE_GOAL_EXACT = 15
SCORE_GOAL_PREFIX = 12
SCORE_KEYWORD = 5

IDENTITY_TIME_CAPACITY = {
    "学生": "充裕",
    "自由职业": "充裕",
    "上班族": "紧张",
    "转行": "适中",
}

TIME_FIT_SCORE = {
    ("充裕", "低"): 10,
    ("充裕", "中"): 12,
    ("充裕", "高"): 15,
    ("适中", "低"): 12,
    ("适中", "中"): 12,
    ("适中", "高"): 8,
    ("紧张", "低"): 15,
    ("紧张", "中"): 8,
    ("紧张", "高"): 3,
}

INTEREST_MAP = {
    "穿搭": ["D-"],
    "美妆": ["B-", "D-"],
    "学习成长": ["G-", "S-", "E-", "W-"],
    "副业赚钱": ["G-", "W-"],
    "情绪表达": ["E-"],
    "Vlog生活": ["S-01", "S-02", "H-", "F-", "T-"],
    "宠物": ["S-01", "E-", "H-01"],
    "美食探店": ["F-"],
    "家居生活": ["H-"],
    "职场干货": ["W-", "G-", "S-03"],
    "IP文创": ["G-", "E-", "D-04"],
    "健身减脂": ["K-"],
    "旅行攻略": ["T-"],
}

SKILL_MAP = {
    "写作能力": ["G-", "E-", "W-", "T-"],
    "审美能力": ["D-", "B-", "H-"],
    "表达能力": ["E-", "G-", "W-"],
    "拍摄剪辑": ["S-01", "S-02", "D-", "F-", "T-", "K-"],
    "分析能力": ["G-", "W-"],
}

GOAL_MAP = {
    "涨粉": [("G-01", True), ("G-", False), ("B-01", True), ("F-01", True)],
    "接广告": [("D-04", True), ("G-02", True), ("B-01", True), ("F-01", True)],
    "找工作作品集": [("S-", False), ("G-", False), ("W-01", True)],
    "记录生活": [("E-", False), ("S-01", True), ("H-01", True), ("F-01", True), ("T-01", True)],
}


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


def scoring_weights_doc() -> str:
    return (
        f"兴趣命中 +{SCORE_INTEREST}/项｜技能命中 +{SCORE_SKILL}/项｜"
        f"目标命中 +{SCORE_GOAL_EXACT}（精确）/+{SCORE_GOAL_PREFIX}（赛道族）｜"
        f"身份×时间契合 +3～+15｜关键词 +{SCORE_KEYWORD}/词｜用户反馈 ±3～±15"
    )


def library_summary() -> str:
    lines = []
    for post in load_all_posts():
        ti = post.get("time_investment", {})
        lines.append(
            f"- **{post['display_name']}**（{post['category']}）"
            f"｜子风格：{post['id']} {post['substyle_name']}"
            f"｜内容形态：{post['content_type']}"
            f"｜对标：{post['blogger_type']}"
            f"｜适合：{post['target_audience']}"
            f"｜时间：每周 {ti.get('weekly_hours', '?')}h / 投入 {ti.get('level', '?')}"
            f"｜匹配词：{', '.join(post['match_keywords'])}"
        )
    return "\n".join(lines)


def _profile_match_blob(profile: dict) -> str:
    """关键词匹配文本：兴趣、技能、目标及补充说明（不含身份下拉）。"""
    return " ".join(
        [
            " ".join(profile["interests"]),
            profile["interest_extra"],
            " ".join(profile["skills"]),
            profile["skill_extra"],
            " ".join(profile["goals"]),
            profile["goal_extra"],
            profile["identity_extra"],
        ]
    ).lower()


def _identity_time_score(profile: dict, post: dict) -> tuple[int, str]:
    capacity = IDENTITY_TIME_CAPACITY.get(profile["identity"], "适中")
    level = post.get("time_investment", {}).get("level", "中")
    pts = TIME_FIT_SCORE.get((capacity, level), 8)
    capacity_label = {"充裕": "较充裕", "适中": "适中", "紧张": "较紧张"}[capacity]
    note = f"身份「{profile['identity']}」可投入时间{capacity_label}，与该赛道「{level}」时间投入契合（+{pts}）"
    return pts, note


def score_post_with_breakdown(post: dict, profile: dict) -> tuple[int, dict]:
    breakdown: dict = {
        "interest": 0,
        "skill": 0,
        "goal": 0,
        "identity_time": 0,
        "keyword": 0,
        "hits": {
            "interests": [],
            "skills": [],
            "goals": [],
            "keywords": [],
        },
        "identity_time_note": "",
    }
    blob = _profile_match_blob(profile)

    for kw in post.get("match_keywords", []):
        if kw.lower() in blob:
            breakdown["keyword"] += SCORE_KEYWORD
            breakdown["hits"]["keywords"].append(kw)

    for interest in profile["interests"]:
        prefixes = INTEREST_MAP.get(interest, [])
        if any(post["id"].startswith(p) for p in prefixes):
            breakdown["interest"] += SCORE_INTEREST
            breakdown["hits"]["interests"].append(interest)

    for skill in profile["skills"]:
        prefixes = SKILL_MAP.get(skill, [])
        if any(post["id"].startswith(p) for p in prefixes):
            breakdown["skill"] += SCORE_SKILL
            breakdown["hits"]["skills"].append(skill)

    for goal in profile["goals"]:
        entries = GOAL_MAP.get(goal, [])
        matched = False
        for gid, exact in entries:
            if exact and post["id"] == gid:
                breakdown["goal"] += SCORE_GOAL_EXACT
                breakdown["hits"]["goals"].append(goal)
                matched = True
                break
            if not exact and gid.endswith("-") and post["id"].startswith(gid):
                breakdown["goal"] += SCORE_GOAL_PREFIX
                breakdown["hits"]["goals"].append(goal)
                matched = True
                break
        if not matched and goal in blob:
            breakdown["goal"] += SCORE_KEYWORD
            breakdown["hits"]["goals"].append(goal)

    it_score, it_note = _identity_time_score(profile, post)
    breakdown["identity_time"] = it_score
    breakdown["identity_time_note"] = it_note

    total = (
        breakdown["interest"]
        + breakdown["skill"]
        + breakdown["goal"]
        + breakdown["identity_time"]
        + breakdown["keyword"]
    )
    fb = feedback_boost(post["id"])
    breakdown["feedback"] = fb
    total += fb
    breakdown["total"] = total
    return total, breakdown


def score_post_for_profile(post: dict, profile: dict) -> int:
    total, _ = score_post_with_breakdown(post, profile)
    return total


def build_match_reason(profile: dict, post: dict, breakdown: dict) -> str:
    """生成推荐理由：兴趣/目标/补充词 + 覆盖说明（不展示加分与身份时间）。"""
    basis_parts: list[str] = []
    hits = breakdown.get("hits", {})
    if hits.get("interests"):
        basis_parts.append(f"兴趣「{'、'.join(hits['interests'])}」")
    if hits.get("goals"):
        basis_parts.append(f"目标「{'、'.join(dict.fromkeys(hits['goals']))}」")
    if hits.get("keywords"):
        kw_show = "、".join(hits["keywords"][:3])
        basis_parts.append(f"补充词「{kw_show}」")

    if basis_parts:
        lead = f"匹配依据：{'；'.join(basis_parts)}。"
    else:
        lead = "匹配依据：综合画像最接近本条赛道结构。"

    raw = breakdown.get("total", 0) - breakdown.get("feedback", 0)
    coverage = build_coverage_note(profile, post, breakdown, raw)
    coverage_bit = f" {coverage}" if coverage else ""

    return f"{lead}{post['beginner_friendly_reason']}{coverage_bit}"


def format_time_investment_line(post: dict) -> str:
    ti = post.get("time_investment", {})
    if not ti:
        return "每周投入待补充"
    return (
        f"每周约 {ti.get('weekly_hours', '—')} 小时"
        f"｜冷启动 {ti.get('ramp_weeks', '—')} 周"
        f"｜沉没成本：{ti.get('sunk_cost', '—')}"
    )


def format_recommendation_block(profile: dict, post: dict, rank: int) -> str:
    strength = match_strength(post.get("score_breakdown", {}), post.get("match_score", 0))
    fit_label = {"强": "高", "中": "中", "弱": "最接近"}[strength]
    return f"""### 🎯 推荐 {rank}：{post['display_name']}
* **匹配度**：{post['match_pct']}%（{fit_label}）
* **子风格**：{post['id']} {post['substyle_name']}
* **推荐理由**：{post.get('match_reason', build_match_reason(profile, post, post.get('score_breakdown', {})))}
* **时间投入**：{format_time_investment_line(post)}
* **起号难度**：{post['difficulty']}
* **成长速度**：{post['growth_speed']}
* **内容形态提示**：{post['content_type_hint']}
* **下一步**：点击下方「生成内容模板」，或反馈是否适合"""


def recommend_top3(profile: dict) -> list[dict]:
    scored: list[tuple[dict, int, dict]] = []
    for post in load_all_posts():
        raw, breakdown = score_post_with_breakdown(post, profile)
        scored.append((post, raw, breakdown))

    scored.sort(key=lambda x: x[1], reverse=True)
    top = scored[:3]
    max_score = top[0][1] if top else 1

    result = []
    for i, (post, raw, breakdown) in enumerate(top):
        enriched = dict(post)
        enriched["match_score"] = raw
        enriched["score_breakdown"] = breakdown
        enriched["match_reason"] = build_match_reason(profile, enriched, breakdown)
        enriched["match_pct"] = min(98, max(62, 70 + raw - (max_score - raw) * 2) - i * 4)
        result.append(enriched)
    return result
