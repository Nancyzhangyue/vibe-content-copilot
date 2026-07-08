"""LLM Prompt 模板。"""

from core.library import library_summary, scoring_weights_doc
from core.profile import profile_to_text
from core.prompt_constants import ANALYZE_PROMPT, BENCHMARK_ANALYZE_PROMPT

__all__ = [
    "ANALYZE_PROMPT",
    "BENCHMARK_ANALYZE_PROMPT",
    "build_recommend_prompt",
    "build_recommend_fix_prompt",
    "build_template_prompt",
    "build_template_fix_prompt",
    "build_workflow_recommend_prompt",
]


def _posts_summary(posts: list[dict]) -> str:
    lines = []
    for post in posts:
        ti = post.get("time_investment", {})
        lines.append(
            f"- **{post['display_name']}**（{post['id']} {post['substyle_name']}）"
            f"｜难度 {post['difficulty']}｜成长 {post['growth_speed']}"
            f"｜时间 {ti.get('level', '?')} / 每周 {ti.get('weekly_hours', '?')}h"
            f"｜沉没成本：{ti.get('sunk_cost', '—')}"
            f"｜适合：{post['target_audience']}"
            f"｜新手友好：{post['beginner_friendly_reason']}"
        )
    return "\n".join(lines)


def build_workflow_recommend_prompt(profile: dict, top3: list[dict]) -> str:
    """Workflow 专用：仅基于规则 Top3 候选写推荐，不注入全库。"""
    return f"""你是一个精通小红书生态的内容战略顾问。

【重要】你只能从下方「候选 Top3」中推荐，顺序可按匹配度微调，但不得替换为库外赛道。
每个推荐必须使用该条目的 display_name（完全一致）。

【平台】小红书图文笔记为主。

【规则权重】{scoring_weights_doc()}

【候选 Top3（已通过检索+规则打分）】
{_posts_summary(top3)}

【用户画像】
{profile_to_text(profile)}

请严格按 Markdown 输出 3 个推荐：

### 🎯 推荐 1：[候选中的 display_name]
* **匹配度**：（百分比，60-98）
* **子风格**：（ID + 名称）
* **推荐理由**：（仅写明兴趣、目标、补充词，2-3句；勿写加分数字、勿写身份时间）
* **时间投入**：（每周小时、冷启动、沉没成本）
* **起号难度**：低 / 中 / 高
* **成长速度**：快 / 中 / 慢
* **内容形态提示**：（图文能做什么、什么适合视频补充）
* **下一步**：用户选中后可生成标题/开头/结构模板

（推荐 2、3 同样格式，display_name 必须来自候选列表且三条不重复）
"""


def build_recommend_fix_prompt(
    previous: str,
    errors: list[str],
    profile: dict,
    top3: list[dict],
) -> str:
    return f"""上一次输出未通过校验，请修正后重新输出完整 3 条推荐。

【校验错误】
{chr(10).join(f'- {e}' for e in errors)}

【上次输出】
{previous}

【候选 Top3（display_name 必须从中选取）】
{_posts_summary(top3)}

【用户画像】
{profile_to_text(profile)}

请输出修正后的完整 Markdown（含推荐 1/2/3 全部字段）。
"""


def build_template_fix_prompt(
    previous: str,
    errors: list[str],
    profile: dict,
    post: dict,
) -> str:
    return f"""上一次模板输出未通过校验，请修正后重新输出完整模板。

【校验错误】
{chr(10).join(f'- {e}' for e in errors)}

【上次输出】
{previous}

{build_template_prompt(profile, post)}

请输出修正后的完整 Markdown。
"""


def build_recommend_prompt(profile: dict) -> str:
    return f"""你是一个精通小红书生态的内容战略顾问。

【重要】你只能从下方「官方赛道库」中推荐，不要编造库中不存在的方向。
每个推荐必须对应库中的一个条目（display_name），并说明为什么适合这位用户。

【平台】小红书图文笔记为主。

【规则权重】{scoring_weights_doc()}
身份用途：学生/自由职业=时间较充裕；上班族=时间较紧张；转行=适中。

【官方赛道库】
{library_summary()}

【用户画像】
{profile_to_text(profile)}

请严格按 Markdown 输出 3 个推荐（从库中选，按匹配度排序）：

### 🎯 推荐 1：[库中的 display_name]
* **匹配度**：（百分比，60-98）
* **子风格**：（ID + 名称）
* **推荐理由**：（仅写明兴趣、目标、补充词，2-3句；勿写加分数字、勿写身份时间）
* **时间投入**：（每周小时、冷启动、沉没成本，来自库中 time_investment）
* **起号难度**：低 / 中 / 高
* **成长速度**：快 / 中 / 慢
* **内容形态提示**：（图文能做什么、什么适合视频补充）
* **下一步**：用户选中后可生成标题/开头/结构模板

（推荐 2、3 同样格式）
"""


def build_template_prompt(profile: dict, post: dict) -> str:
    return f"""你是小红书爆款内容操盘手。请基于下方「预设爆款」与用户画像，输出可直接开写的结构化模板。

【用户画像】
{profile_to_text(profile)}

【选中赛道】{post['display_name']}（{post['id']} {post['substyle_name']}）
【对标博主类型】{post['blogger_type']}

【预设爆款原文】
{post['post']}

请严格按 Markdown 输出，模板占位符用 [括号]，身份尽量贴合用户：

### 📌 标题模板库（3-5个）
每条一行，带简短适用场景说明。

### 📌 开头模板库（2-3类）
* **痛点型**：
* **反差型**：
* **结果倒推型**：（若适用）

### 📌 内容结构模板（核心）
Step 1：…
Step 2：…
（按该赛道爆款结构拆解）

### 📌 填空式首篇草稿（重点）
* **模板标题**：
* **模板正文**：（可直接照着填）
"""
