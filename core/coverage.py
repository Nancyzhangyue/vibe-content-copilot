"""赛道覆盖度：库外方向提示 + 弱匹配说明。"""

from __future__ import annotations

# 补充兴趣里常见、但库内暂无专属子风格的方向
NICHE_HINTS: list[dict] = [
    {
        "label": "宠物",
        "keywords": ["宠物", "养宠", "猫咪", "猫猫", "狗狗", "遛狗", "仓鼠", "异宠"],
        "closest": "家居生活 / 情绪表达",
        "suggest_ids": ["H-01", "E-03", "E-01"],
        "tip": "库内暂无宠物专属赛道，可套用「收纳前后对比」或「写给同类人」结构，把题材换成宠物日常/养宠心得。",
    },
    {
        "label": "IP / 文创",
        "keywords": ["ip", "文创", "周边", "同人", "动漫", "手办", "谷子", "盲盒", "联名"],
        "closest": "穿搭种草 / 干货教程",
        "suggest_ids": ["D-04", "G-04", "G-02"],
        "tip": "库内暂无 IP 专属赛道，可套用「单品种草」或「赛道定位」结构，做 IP 解说、周边合集或同人创作分享。",
    },
]


def _profile_text_blob(profile: dict) -> str:
    return " ".join(
        [
            " ".join(profile.get("interests", [])),
            profile.get("interest_extra", ""),
            profile.get("identity_extra", ""),
            profile.get("goal_extra", ""),
        ]
    ).lower()


def detect_niche_gaps(profile: dict) -> list[dict]:
    """从画像中识别库内暂无专属赛道、但用户可能关心的方向。"""
    blob = _profile_text_blob(profile)
    gaps = []
    for niche in NICHE_HINTS:
        if any(kw in blob for kw in niche["keywords"]):
            gaps.append(niche)
    return gaps


def match_strength(breakdown: dict, raw_score: int) -> str:
    """强 / 中 / 弱 — 用于提示推荐是精准命中还是「最接近」。"""
    hits = breakdown.get("hits", {})
    hit_count = (
        len(hits.get("interests", []))
        + len(hits.get("skills", []))
        + len(hits.get("goals", []))
        + len(hits.get("keywords", []))
    )
    if raw_score >= 45 and hit_count >= 2:
        return "强"
    if raw_score >= 28 and hit_count >= 1:
        return "中"
    return "弱"


def build_coverage_note(profile: dict, post: dict, breakdown: dict, raw_score: int) -> str:
    """单条推荐附带的覆盖说明（弱匹配或库外方向时）。"""
    strength = match_strength(breakdown, raw_score)
    gaps = detect_niche_gaps(profile)
    parts: list[str] = []

    if strength == "弱":
        parts.append(
            "当前为「最接近」推荐：你的画像与库内赛道匹配偏弱，建议重点参考内容结构，题材可自行替换。"
        )

    gap_tip = ""
    for gap in gaps:
        if post["id"] in gap.get("suggest_ids", []):
            gap_tip = gap["tip"]
            break
    if gap_tip:
        parts.append(gap_tip)
    elif gaps and strength != "强":
        g = gaps[0]
        parts.append(
            f"你想做「{g['label']}」方向；库内最接近的是「{g['closest']}」类结构，"
            f"可先套用再逐步细化。"
        )

    return " ".join(parts)


def build_step2_coverage_banner(profile: dict, top3: list[dict]) -> str | None:
    """Step 2 顶部总览提示。"""
    gaps = detect_niche_gaps(profile)
    if not gaps:
        top = top3[0] if top3 else None
        if top and match_strength(top.get("score_breakdown", {}), top.get("match_score", 0)) == "弱":
            return (
                "💡 **匹配提示**：本次推荐与画像契合度一般。"
                "官方库目前覆盖穿搭、美妆、美食、家居、职场、健身、旅行、成长干货、情绪、技能学习等方向；"
                "可先选结构最像的一条，把题材换成你的领域。"
            )
        return None

    labels = "、".join(g["label"] for g in gaps)
    closest = gaps[0]["closest"]
    return (
        f"💡 **覆盖提示**：你想做「{labels}」——库内暂无该方向专属子风格。"
        f"下方为最接近的「{closest}」类结构推荐，**可套用写法、替换题材**。"
        f"反馈「👎 不适合」会帮我们调整排序权重。"
    )
