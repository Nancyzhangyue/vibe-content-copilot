"""用户画像选项与格式化。"""

IDENTITY_OPTIONS = ["学生", "上班族", "转行", "自由职业"]

INTEREST_OPTIONS = [
    "穿搭",
    "美妆",
    "学习成长",
    "副业赚钱",
    "情绪表达",
    "Vlog生活",
    "美食探店",
    "家居生活",
    "职场干货",
    "健身减脂",
    "旅行攻略",
    "宠物",
    "IP文创",
]

SKILL_OPTIONS = [
    "写作能力",
    "审美能力",
    "表达能力",
    "拍摄剪辑",
    "分析能力",
]

GOAL_OPTIONS = [
    "涨粉",
    "接广告",
    "找工作作品集",
    "记录生活",
]


def format_profile(
    identity: str,
    identity_extra: str,
    interests: list[str],
    interest_extra: str,
    skills: list[str],
    skill_extra: str,
    goals: list[str],
    goal_extra: str,
) -> dict:
    return {
        "identity": identity,
        "identity_extra": identity_extra.strip(),
        "interests": interests,
        "interest_extra": interest_extra.strip(),
        "skills": skills,
        "skill_extra": skill_extra.strip(),
        "goals": goals,
        "goal_extra": goal_extra.strip(),
    }


def profile_to_text(profile: dict) -> str:
    parts = [
        f"身份：{profile['identity']}"
        + (f"（{profile['identity_extra']}）" if profile["identity_extra"] else ""),
        f"兴趣：{', '.join(profile['interests']) or '未选'}"
        + (f"；补充：{profile['interest_extra']}" if profile["interest_extra"] else ""),
        f"技能/优势：{', '.join(profile['skills']) or '未选'}"
        + (f"；补充：{profile['skill_extra']}" if profile["skill_extra"] else ""),
        f"内容目标：{', '.join(profile['goals']) or '未选'}"
        + (f"；补充：{profile['goal_extra']}" if profile["goal_extra"] else ""),
    ]
    return "\n".join(parts)


def profile_display_name(profile: dict) -> str:
    base = profile["identity"]
    if profile["identity_extra"]:
        base = f"{base}（{profile['identity_extra']}）"
    return base
