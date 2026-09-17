import streamlit as st

from core.demo import demo_recommend_markdown, demo_template_markdown
from core.feedback import feedback_summary, record_feedback
from core.coverage import build_step2_coverage_banner
from core.library import load_post, recommend_top3
from core.llm import PROVIDER_PRESETS, call_llm, friendly_api_error
from core.profile import (
    GOAL_OPTIONS,
    IDENTITY_OPTIONS,
    INTEREST_OPTIONS,
    SKILL_OPTIONS,
    format_profile,
    profile_to_text,
)
from core.prompt_constants import ANALYZE_PROMPT
from core.prompts import build_recommend_prompt, build_template_prompt
from core.workflow import run_recommend_workflow, run_template_workflow
from ui.theme import (
    inject_theme,
    render_hero,
    render_nav,
    render_stepper,
    section_close,
    section_open,
    track_card_html,
)

# ── 页面配置 ──────────────────────────────────────────────────
st.set_page_config(
    page_title="Vibe Content Copilot",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded",
)

inject_theme()


def _render_workflow_log(steps) -> None:
    if not steps:
        return
    icons = {"ok": "✅", "skip": "⏭️", "retry": "🔄", "fallback": "⚠️"}
    lines = []
    for s in steps:
        icon = icons.get(s.status, "•")
        lines.append(f"{icon} **{s.name}** — {s.detail}")
    with st.expander("🔗 Agent Workflow 执行日志", expanded=False):
        st.markdown("\n\n".join(lines))


def _refresh_recommendations_after_feedback(profile: dict, demo_mode: bool) -> None:
    """反馈后重算 Top3；演示模式同步更新推荐文案。"""
    st.session_state.top3 = recommend_top3(profile)
    if demo_mode or not st.session_state.get("recommendations_from_llm"):
        st.session_state.recommendations_md = demo_recommend_markdown(profile)


def _handle_track_feedback(post_id: str, suitable: bool, profile: dict, demo_mode: bool) -> None:
    record_feedback(post_id, suitable)
    st.session_state.feedback_votes[post_id] = "suitable" if suitable else "unsuitable"
    _refresh_recommendations_after_feedback(profile, demo_mode)
    label = "适合" if suitable else "不适合"
    st.toast(f"已记录「{label}」，排序权重已更新", icon="✅" if suitable else "💬")


def run_main_flow(
    demo_mode: bool,
    api_key: str,
    base_url: str,
    model: str,
    use_workflow: bool,
) -> None:
    render_stepper(st.session_state.step)

    # ── Step 1 ──
    section_open("👤", "Step 1 · 你是谁", "填写画像，系统从官方赛道库为你匹配最适合的方向")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<p class="vcc-form-panel-label">基础信息</p>', unsafe_allow_html=True)
        identity = st.selectbox("身份", IDENTITY_OPTIONS, index=0)
        identity_extra = st.text_input("身份补充（可选）", placeholder="例：大四会计，最近在学 AI")
        interests = st.multiselect("兴趣（多选）", INTEREST_OPTIONS, default=[])
        interest_extra = st.text_input(
            "其他兴趣（可选）",
            placeholder="例：宠物、IP文创、旅游（库外方向也会尝试最接近匹配）",
        )
    with c2:
        st.markdown('<p class="vcc-form-panel-label">能力与目标</p>', unsafe_allow_html=True)
        skills = st.multiselect("技能 / 优势（多选）", SKILL_OPTIONS, default=[])
        skill_extra = st.text_input("其他技能（可选）", placeholder="例：Excel、拍照")
        goals = st.multiselect("内容目标（多选）", GOAL_OPTIONS, default=["涨粉"])
        goal_extra = st.text_input("其他目标（可选）", placeholder="例：建立个人品牌")

    if st.button("🧭 Generate Path · 生成我的赛道", type="primary", use_container_width=True):
        profile = format_profile(
            identity, identity_extra, interests, interest_extra,
            skills, skill_extra, goals, goal_extra,
        )
        st.session_state.profile = profile
        st.session_state.top3 = recommend_top3(profile)
        st.session_state.selected_post_id = None
        st.session_state.templates_md = None
        st.session_state.workflow_log = []
        st.session_state.feedback_votes = {}

        if use_workflow:
            if not demo_mode and not api_key.strip():
                st.error("请填入 API Key，或开启「演示模式」")
            else:
                with st.spinner("Agent Workflow：检索库 → 打分 → 写推荐 → 校验…"):
                    try:
                        result = run_recommend_workflow(
                            profile, api_key, base_url, model, demo_mode=demo_mode,
                        )
                        st.session_state.top3 = result.top3
                        st.session_state.recommendations_md = result.markdown
                        st.session_state.recommendations_from_llm = not demo_mode
                        st.session_state.workflow_log = result.steps
                    except Exception as e:
                        st.error(friendly_api_error(e))
                        st.stop()
        elif demo_mode:
            st.session_state.recommendations_md = demo_recommend_markdown(profile)
            st.session_state.recommendations_from_llm = False
        elif not api_key.strip():
            st.error("请填入 API Key，或开启侧边栏「演示模式」")
        else:
            with st.spinner("正在匹配最适合你的赛道…"):
                try:
                    st.session_state.recommendations_md = call_llm(
                        api_key, base_url, model,
                        "你只从给定的官方赛道库中推荐，不编造新赛道。",
                        build_recommend_prompt(profile),
                    )
                    st.session_state.recommendations_from_llm = True
                except Exception as e:
                    st.error(friendly_api_error(e))
                    st.stop()
        if st.session_state.recommendations_md:
            st.session_state.step = 2
            st.rerun()
    section_close()

    # ── Step 2 ──
    if st.session_state.step >= 2 and st.session_state.profile:
        section_open("🧭", "Step 2 · 赛道推荐", "基于你的画像，从官方库匹配 Top 3 赛道")
        with st.expander("📋 你的画像摘要", expanded=False):
            st.markdown(profile_to_text(st.session_state.profile))
        _render_workflow_log(st.session_state.get("workflow_log"))
        banner = build_step2_coverage_banner(st.session_state.profile, st.session_state.top3)
        if banner:
            st.markdown(banner)
        if st.session_state.recommendations_md:
            st.markdown(st.session_state.recommendations_md)
        if st.session_state.get("recommendations_from_llm"):
            st.caption("💬 卡片排序会随你的「适合/不适合」反馈更新；上方详细文案为首次生成结果。")
        st.markdown("**选择一条赛道，生成可写模板**")
        votes = st.session_state.get("feedback_votes", {})
        for rank, post in enumerate(st.session_state.top3, 1):
            st.markdown(track_card_html(rank, post), unsafe_allow_html=True)
            fb_hint = feedback_summary(post["id"])
            if fb_hint:
                st.caption(f"社区反馈 {fb_hint}")
            c_pick, c_ok, c_no = st.columns([2, 1, 1])
            with c_pick:
                pick = st.button(f"✨ 选 #{rank} → 生成模板", key=f"pick_{post['id']}", use_container_width=True)
            with c_ok:
                voted = votes.get(post["id"])
                if st.button(
                    "👍 适合",
                    key=f"ok_{post['id']}",
                    use_container_width=True,
                    disabled=voted == "suitable",
                ):
                    _handle_track_feedback(
                        post["id"], True, st.session_state.profile, demo_mode,
                    )
                    st.rerun()
            with c_no:
                if st.button(
                    "👎 不适合",
                    key=f"no_{post['id']}",
                    use_container_width=True,
                    disabled=voted == "unsuitable",
                ):
                    _handle_track_feedback(
                        post["id"], False, st.session_state.profile, demo_mode,
                    )
                    st.rerun()
            if voted == "suitable":
                st.caption("已标记为适合 ✓")
            elif voted == "unsuitable":
                st.caption("已标记为不适合，同类推荐会降权")
            if pick:
                selected = load_post(post["id"])
                if use_workflow:
                    if not demo_mode and not api_key.strip():
                        st.error("请填入 API Key，或开启「演示模式」")
                    else:
                        with st.spinner("Agent Workflow：生成模板 → 校验格式…"):
                            try:
                                tpl = run_template_workflow(
                                    st.session_state.profile, selected,
                                    api_key, base_url, model, demo_mode=demo_mode,
                                )
                                st.session_state.templates_md = tpl.markdown
                                st.session_state.workflow_log = (
                                    st.session_state.get("workflow_log", []) + tpl.steps
                                )
                                st.session_state.selected_post_id = post["id"]
                                st.session_state.step = 3
                            except Exception as e:
                                st.error(friendly_api_error(e))
                elif demo_mode:
                    st.session_state.templates_md = demo_template_markdown(
                        st.session_state.profile, selected,
                    )
                    st.session_state.selected_post_id = post["id"]
                    st.session_state.step = 3
                elif not api_key.strip():
                    st.error("请填入 API Key，或开启演示模式")
                else:
                    with st.spinner("正在生成内容模板…"):
                        try:
                            st.session_state.templates_md = call_llm(
                                api_key, base_url, model,
                                "你是小红书爆款操盘手，输出结构化可写模板。",
                                build_template_prompt(st.session_state.profile, selected),
                            )
                            st.session_state.selected_post_id = post["id"]
                            st.session_state.step = 3
                        except Exception as e:
                            st.error(friendly_api_error(e))
                st.rerun()
        if st.button("← 返回修改画像"):
            st.session_state.step = 1
            st.rerun()
        section_close()

    # ── Step 3 ──
    if st.session_state.step >= 3 and st.session_state.selected_post_id:
        selected = load_post(st.session_state.selected_post_id)
        section_open(
            "📝", "Step 3 · 内容模板",
            f'已选：{selected["display_name"]}（{selected["id"]}）',
        )
        _render_workflow_log(
            [s for s in st.session_state.get("workflow_log", []) if s.name.startswith(("⑤", "⑥", "⑦"))]
            or st.session_state.get("workflow_log")
        )
        if st.session_state.templates_md:
            st.markdown('<div class="vcc-template-box">', unsafe_allow_html=True)
            st.markdown(st.session_state.templates_md)
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info("模板生成中…请检查 API 或开启演示模式。")
        ca, cb = st.columns(2)
        with ca:
            if st.button("🔄 重新生成", use_container_width=True):
                if use_workflow:
                    with st.spinner("Agent Workflow：重新生成模板…"):
                        try:
                            tpl = run_template_workflow(
                                st.session_state.profile, selected,
                                api_key, base_url, model, demo_mode=demo_mode,
                            )
                            st.session_state.templates_md = tpl.markdown
                        except Exception as e:
                            st.error(friendly_api_error(e))
                elif demo_mode:
                    st.session_state.templates_md = demo_template_markdown(
                        st.session_state.profile, selected,
                    )
                elif api_key.strip():
                    with st.spinner("重新生成…"):
                        try:
                            st.session_state.templates_md = call_llm(
                                api_key, base_url, model,
                                "你是小红书爆款操盘手。",
                                build_template_prompt(st.session_state.profile, selected),
                            )
                        except Exception as e:
                            st.error(friendly_api_error(e))
                st.rerun()
        with cb:
            if st.button("← 换一条赛道", use_container_width=True):
                st.session_state.step = 2
                st.session_state.templates_md = None
                st.rerun()
        section_close()


def run_pm_panel(demo_mode: bool, api_key: str, base_url: str, model: str) -> None:
    st.markdown(
        """
<div class="pm-hero">
    <p class="pm-hero-title">💬 PM 拆解助手</p>
    <p class="pm-hero-desc">调库 · 验模板 · 拆解结构</p>
</div>
""",
        unsafe_allow_html=True,
    )
    from core.library import load_all_posts

    all_posts = load_all_posts()
    pm_names = {p["id"]: p["display_name"] for p in all_posts}

    left, right = st.columns([1, 1], gap="large")
    with left:
        st.markdown("#### 📥 输入")
        pm_selected = st.selectbox(
            "选择赛道库条目",
            options=list(pm_names.keys()),
            format_func=lambda x: pm_names[x],
            key="pm_niche",
        )
        pm_post = load_post(pm_selected)
        st.caption("粘贴你有权分析的内容（自写草稿或已获授权素材）。")
        pm_content = st.text_area(
            "粘贴内容",
            value=st.session_state.pm_content,
            height=220,
            key="pm_text",
            placeholder="例：你自己写的笔记草稿，或你整理的结构化分析笔记…",
        )
        st.session_state.pm_content = pm_content
        pm_identity = st.text_input("定制身份（可选）", placeholder="例：大四学生")
        pm_skills = st.text_input("定制技能（可选）", placeholder="例：穿搭")
        if st.button("👉 拆解成填空模板", type="primary", use_container_width=True):
            _pm_analyze(
                pm_content, pm_selected, pm_post, pm_identity, pm_skills,
                demo_mode, api_key, base_url, model,
            )

    with right:
        st.markdown("#### 📤 拆解结果")
        if not st.session_state.pm_messages:
            st.markdown(
                """
<div class="pm-empty">
    <div class="pm-empty-icon">🔍</div>
    选择赛道、粘贴你有权分析的内容<br>
    点击拆解后结果会显示在这里
</div>
""",
                unsafe_allow_html=True,
            )
        for role, text in st.session_state.pm_messages[-8:]:
            css = "pm-bubble-user" if role == "user" else "pm-bubble"
            label = "你" if role == "user" else "助手"
            preview = text[:600] + ("…" if len(text) > 600 else "")
            st.markdown(
                f'<div class="{css}"><strong>{label}</strong><br>{preview}</div>',
                unsafe_allow_html=True,
            )
            if role == "assistant":
                st.markdown(text)
        if st.session_state.pm_messages and st.button("🗑️ 清空对话", use_container_width=True):
            st.session_state.pm_messages = []
            st.rerun()


def _pm_analyze(pm_content, pm_selected, pm_post, pm_identity, pm_skills,
                demo_mode, api_key, base_url, model):
    if not pm_content.strip():
        st.warning("请先填入内容")
        return
    if demo_mode:
        from core.demo import DEMO_TEMPLATES
        result = DEMO_TEMPLATES.get(pm_selected) or demo_template_markdown(
            format_profile("学生", "", ["穿搭"], "", ["审美能力"], "", ["涨粉"], ""),
            pm_post,
        )
        st.session_state.pm_messages.append(("user", "请拆解这篇帖子"))
        st.session_state.pm_messages.append(("assistant", result))
    elif not api_key.strip():
        st.error("请填入 API Key 或开启演示模式")
        return
    else:
        with st.spinner("拆解中…"):
            try:
                identity_note = pm_identity or "创作者"
                if pm_skills:
                    identity_note += f"，擅长{pm_skills}"
                prompt = ANALYZE_PROMPT.format(
                    identity=identity_note,
                    blogger_type=pm_post["blogger_type"],
                    content=pm_content,
                )
                result = call_llm(
                    api_key, base_url, model,
                    "你是小红书爆款操盘手。",
                    prompt,
                )
                st.session_state.pm_messages.append(("user", pm_content[:100] + "…"))
                st.session_state.pm_messages.append(("assistant", result))
            except Exception as e:
                st.error(friendly_api_error(e))
    st.rerun()


# ── 侧边栏 ────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
<div style="
  background: linear-gradient(135deg, #fff0f3, #f5f0ff);
  border-radius: 14px;
  padding: 1rem 1.1rem;
  margin-bottom: 1rem;
  border: 1px solid rgba(255,36,66,0.1);
">
  <div style="font-size:1.1rem;font-weight:700;color:#14121f">✨ VCC</div>
  <div style="font-size:0.78rem;color:#6b6578;margin-top:0.25rem">创作者启动 · 小红书</div>
</div>
""",
        unsafe_allow_html=True,
    )
    st.markdown("### ⚙️ 设置")
    provider = st.selectbox("服务商", list(PROVIDER_PRESETS.keys()))
    preset = PROVIDER_PRESETS[provider]
    api_key = st.text_input("API Key", type="password", help=preset["key_hint"])
    base_url = st.text_input("API Base URL", value=preset["base_url"])
    model = st.selectbox("模型", preset["models"], index=0)
    demo_mode = st.toggle("🎬 演示模式（无需 API）", value=True)
    use_workflow = st.toggle(
        "🔗 Agent Workflow",
        value=True,
        help="检索库 → 规则打分 → LLM 生成 → 格式校验（失败自动重试/降级）",
    )
    if demo_mode:
        st.caption("规则推荐 + 预设模板；Workflow 仍展示各步骤日志")
    elif use_workflow:
        st.caption("多步 Agent：仅 Top3 候选进 Prompt，输出经校验")
    if st.button("🔌 测试连接", use_container_width=True):
        if demo_mode:
            st.success("演示模式已开启")
        elif not api_key.strip():
            st.error("请先填入 API Key")
        else:
            try:
                msg = call_llm(api_key, base_url, model, "你是助手。", "回复：连接成功")
                st.success(f"连接成功！{msg}")
            except Exception as e:
                st.error(friendly_api_error(e))
    st.markdown("---")
    st.caption("🔒 Key 仅存于本次会话")

# ── Session ───────────────────────────────────────────────────
if "step" not in st.session_state:
    st.session_state.step = 1
if "profile" not in st.session_state:
    st.session_state.profile = None
if "recommendations_md" not in st.session_state:
    st.session_state.recommendations_md = None
if "top3" not in st.session_state:
    st.session_state.top3 = []
if "selected_post_id" not in st.session_state:
    st.session_state.selected_post_id = None
if "templates_md" not in st.session_state:
    st.session_state.templates_md = None
if "pm_messages" not in st.session_state:
    st.session_state.pm_messages = []
if "pm_content" not in st.session_state:
    st.session_state.pm_content = ""
if "workflow_log" not in st.session_state:
    st.session_state.workflow_log = []
if "feedback_votes" not in st.session_state:
    st.session_state.feedback_votes = {}
if "recommendations_from_llm" not in st.session_state:
    st.session_state.recommendations_from_llm = False
if "active_view" not in st.session_state:
    st.session_state.active_view = "创作者路径"

# ── Hero + 顶部导航 ───────────────────────────────────────────
render_hero()
st.session_state.active_view = render_nav()

if st.session_state.active_view == "创作者路径":
    run_main_flow(demo_mode, api_key, base_url, model, use_workflow)
else:
    run_pm_panel(demo_mode, api_key, base_url, model)
