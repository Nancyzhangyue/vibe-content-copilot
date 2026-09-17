"""多步 Agent Workflow：检索 → 打分 → 生成 → 校验。"""

from __future__ import annotations

from dataclasses import dataclass, field

from core.demo import demo_recommend_markdown, demo_template_markdown
from core.library import (
    load_all_posts,
    recommend_top3,
    score_post_for_profile,
    scoring_weights_doc,
)
from core.llm import call_llm
from core.profile import profile_to_text
from core.prompts import build_template_prompt
from core.validators import validate_recommendation, validate_template

MAX_RETRIES = 2
RETRIEVE_K = 8


def _posts_summary(posts: list[dict]) -> str:
    lines = []
    for post in posts:
        ti = post.get("time_investment", {})
        lines.append(
            f"- **{post['display_name']}**（{post['id']} {post['substyle_name']}）"
            f"｜难度 {post['difficulty']}｜成长 {post['growth_speed']}"
            f"｜时间投入 {ti.get('level', '?')} / 每周 {ti.get('weekly_hours', '?')}h"
            f"｜沉没成本：{ti.get('sunk_cost', '—')}"
            f"｜适合：{post['target_audience']}"
            f"｜新手友好：{post['beginner_friendly_reason']}"
            f"｜匹配词：{', '.join(post.get('match_keywords', []))}"
        )
    return "\n".join(lines)


def _workflow_recommend_prompt(profile: dict, top3: list[dict]) -> str:
    return f"""你是一个精通小红书生态的内容战略顾问。

【重要】你只能从下方「候选 Top3」中推荐，顺序可按匹配度微调，但不得替换为库外赛道。
每个推荐必须使用该条目的 display_name（完全一致）。

【平台】小红书图文笔记为主。

【规则权重（系统已打分，请体现在推荐理由中）】
{scoring_weights_doc()}
身份用途：学生/自由职业=时间较充裕；上班族=时间较紧张；转行=适中。

【候选 Top3（已通过检索+规则打分）】
{_posts_summary(top3)}

【用户画像】
{profile_to_text(profile)}

请严格按 Markdown 输出 3 个推荐：

### 🎯 推荐 1：[候选中的 display_name]
* **匹配度**：（百分比，60-98）
* **子风格**：（ID + 名称）
* **推荐理由**：（仅写明命中的兴趣、目标、补充词，2-3句；勿写加分数字、勿写身份与时间契合）
* **时间投入**：（每周小时、冷启动周数、沉没成本）
* **起号难度**：低 / 中 / 高
* **成长速度**：快 / 中 / 慢
* **内容形态提示**：（图文能做什么、什么适合视频补充）
* **下一步**：用户选中后可生成标题/开头/结构模板

（推荐 2、3 同样格式，display_name 必须来自候选列表且三条不重复）
"""


def _recommend_fix_prompt(previous: str, errors: list[str], profile: dict, top3: list[dict]) -> str:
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


def _template_fix_prompt(previous: str, errors: list[str], profile: dict, post: dict) -> str:
    return f"""上一次模板输出未通过校验，请修正后重新输出完整模板。

【校验错误】
{chr(10).join(f'- {e}' for e in errors)}

【上次输出】
{previous}

{build_template_prompt(profile, post)}

请输出修正后的完整 Markdown。
"""


@dataclass
class WorkflowStep:
    name: str
    status: str  # ok | skip | retry | fallback
    detail: str


@dataclass
class RecommendResult:
    markdown: str
    top3: list[dict]
    steps: list[WorkflowStep] = field(default_factory=list)


@dataclass
class TemplateResult:
    markdown: str
    steps: list[WorkflowStep] = field(default_factory=list)


def retrieve_candidates(profile: dict, top_k: int = RETRIEVE_K) -> list[dict]:
    """① 从官方库按规则分检索 Top-K 候选。"""
    ranked = sorted(
        load_all_posts(),
        key=lambda p: score_post_for_profile(p, profile),
        reverse=True,
    )
    return [dict(p) for p in ranked[:top_k]]


def run_recommend_workflow(
    profile: dict,
    api_key: str,
    base_url: str,
    model: str,
    *,
    demo_mode: bool = False,
) -> RecommendResult:
    steps: list[WorkflowStep] = []

    candidates = retrieve_candidates(profile)
    cand_ids = ", ".join(p["id"] for p in candidates)
    steps.append(WorkflowStep("① 检索库", "ok", f"{len(load_all_posts())} 篇 → Top{len(candidates)} 候选（{cand_ids}）"))

    top3 = recommend_top3(profile)
    top3_ids = ", ".join(f"{p['id']}({p.get('match_pct', '?')}%)" for p in top3)
    steps.append(WorkflowStep("② 规则打分", "ok", f"Top3：{top3_ids}"))

    if demo_mode:
        md = demo_recommend_markdown(profile)
        steps.append(WorkflowStep("③ 写推荐", "skip", "演示模式 · 预设推荐文案"))
        steps.append(WorkflowStep("④ 校验格式", "ok", "预设结构已通过"))
        return RecommendResult(markdown=md, top3=top3, steps=steps)

    system = "你只从给定的官方赛道库中推荐，不编造新赛道。"
    prompt = _workflow_recommend_prompt(profile, top3)
    md = ""
    last_errors: list[str] = []

    for attempt in range(MAX_RETRIES + 1):
        md = call_llm(api_key, base_url, model, system, prompt)
        ok, errors = validate_recommendation(md, top3)
        if ok:
            steps.append(WorkflowStep("③ 写推荐", "ok", f"LLM 生成（第 {attempt + 1} 次）"))
            steps.append(WorkflowStep("④ 校验格式", "ok", "3 条推荐 · 字段齐全 · 库内 ID 正确"))
            return RecommendResult(markdown=md, top3=top3, steps=steps)

        last_errors = errors
        steps.append(WorkflowStep("④ 校验格式", "retry", "；".join(errors)))
        if attempt < MAX_RETRIES:
            prompt = _recommend_fix_prompt(md, errors, profile, top3)

    fallback = demo_recommend_markdown(profile)
    steps.append(WorkflowStep("③ 写推荐", "fallback", f"校验 {MAX_RETRIES + 1} 次未过，降级为规则预设"))
    steps.append(WorkflowStep("④ 校验格式", "ok", "已使用降级输出"))
    _ = last_errors
    return RecommendResult(markdown=fallback, top3=top3, steps=steps)


def run_template_workflow(
    profile: dict,
    post: dict,
    api_key: str,
    base_url: str,
    model: str,
    *,
    demo_mode: bool = False,
) -> TemplateResult:
    steps: list[WorkflowStep] = []
    steps.append(WorkflowStep("⑤ 选定赛道", "ok", f"{post['id']} {post['display_name']}"))

    if demo_mode:
        md = demo_template_markdown(profile, post)
        steps.append(WorkflowStep("⑥ 生成模板", "skip", "演示模式 · 预设模板"))
        steps.append(WorkflowStep("⑦ 校验格式", "ok", "预设结构已通过"))
        return TemplateResult(markdown=md, steps=steps)

    system = "你是小红书爆款操盘手，输出结构化可写模板。"
    prompt = build_template_prompt(profile, post)
    md = ""

    for attempt in range(MAX_RETRIES + 1):
        md = call_llm(api_key, base_url, model, system, prompt)
        ok, errors = validate_template(md)
        if ok:
            steps.append(WorkflowStep("⑥ 生成模板", "ok", f"LLM 生成（第 {attempt + 1} 次）"))
            steps.append(WorkflowStep("⑦ 校验格式", "ok", "四段结构 + 填空草稿齐全"))
            return TemplateResult(markdown=md, steps=steps)

        steps.append(WorkflowStep("⑦ 校验格式", "retry", "；".join(errors)))
        if attempt < MAX_RETRIES:
            prompt = _template_fix_prompt(md, errors, profile, post)

    fallback = demo_template_markdown(profile, post)
    steps.append(WorkflowStep("⑥ 生成模板", "fallback", f"校验未过，降级为预设模板"))
    steps.append(WorkflowStep("⑦ 校验格式", "ok", "已使用降级输出"))
    return TemplateResult(markdown=fallback, steps=steps)
