"""Vibe Content Copilot · 视觉主题与布局组件。"""

import streamlit as st

VCC_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Noto+Sans+SC:wght@400;500;600;700&display=swap');

:root {
    --vcc-red: #ff2442;
    --vcc-red-soft: #ff6b81;
    --vcc-ink: #14121f;
    --vcc-muted: #6b6578;
    --vcc-bg: #f7f4f8;
    --vcc-card: #ffffff;
    --vcc-purple: #7c5cff;
    --vcc-peach: #ffb199;
    --vcc-shadow: 0 12px 40px rgba(20, 18, 31, 0.08);
    --vcc-radius: 18px;
}

.stApp {
    background:
        radial-gradient(ellipse 80% 50% at 10% -10%, rgba(255, 36, 66, 0.09), transparent 55%),
        radial-gradient(ellipse 60% 40% at 95% 5%, rgba(124, 92, 255, 0.08), transparent 50%),
        radial-gradient(ellipse 50% 30% at 50% 100%, rgba(255, 177, 153, 0.12), transparent 50%),
        var(--vcc-bg) !important;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', 'Noto Sans SC', sans-serif;
    color: var(--vcc-ink);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 960px;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #fff 0%, #faf8fc 100%) !important;
    border-right: 1px solid rgba(20, 18, 31, 0.06);
}
section[data-testid="stSidebar"] .stMarkdown h3 {
    font-size: 1rem;
    font-weight: 700;
    letter-spacing: -0.02em;
}

/* ── Hero ── */
.vcc-hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, #ffffff 0%, #fff8fa 40%, #f5f0ff 100%);
    border: 1px solid rgba(255, 36, 66, 0.1);
    border-radius: 24px;
    padding: 2rem 2.25rem;
    margin-bottom: 0.75rem;
    box-shadow: var(--vcc-shadow);
}
.vcc-hero::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(255,36,66,0.15) 0%, transparent 70%);
    pointer-events: none;
}
.vcc-hero::after {
    content: '';
    position: absolute;
    bottom: -30px; left: 20%;
    width: 140px; height: 140px;
    background: radial-gradient(circle, rgba(124,92,255,0.12) 0%, transparent 70%);
    pointer-events: none;
}
.vcc-hero-grid {
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    gap: 1.5rem;
    align-items: center;
    position: relative;
    z-index: 1;
}
@media (max-width: 768px) {
    .vcc-hero-grid { grid-template-columns: 1fr; }
}
.vcc-badge {
    display: inline-block;
    background: linear-gradient(135deg, var(--vcc-red), var(--vcc-red-soft));
    color: white;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 0.3rem 0.75rem;
    border-radius: 999px;
    margin-bottom: 0.75rem;
}
.vcc-hero h1 {
    font-size: 2.1rem;
    font-weight: 700;
    line-height: 1.15;
    margin: 0 0 0.5rem 0;
    letter-spacing: -0.03em;
    color: var(--vcc-ink);
}
.vcc-hero h1 em {
    font-style: normal;
    background: linear-gradient(135deg, var(--vcc-red) 0%, #c44dff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.vcc-tagline {
    color: var(--vcc-muted);
    font-size: 0.95rem;
    line-height: 1.55;
    margin: 0 0 1.1rem 0;
    max-width: 28em;
}
.vcc-flow-mini {
    display: flex;
    align-items: center;
    gap: 0.35rem;
    flex-wrap: wrap;
    margin-top: 0.5rem;
}
.vcc-flow-node {
    background: white;
    border: 1px solid rgba(20,18,31,0.08);
    border-radius: 10px;
    padding: 0.45rem 0.7rem;
    font-size: 0.75rem;
    font-weight: 600;
    color: var(--vcc-ink);
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.vcc-flow-arrow { color: var(--vcc-red); font-weight: 700; font-size: 0.85rem; }
.vcc-hero-visual {
    background: rgba(255,255,255,0.65);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.8);
    border-radius: 16px;
    padding: 1.25rem;
    text-align: center;
}
.vcc-hero-visual .big-emoji { font-size: 2.5rem; margin-bottom: 0.5rem; }
.vcc-hero-visual p {
    margin: 0;
    font-size: 0.82rem;
    color: var(--vcc-muted);
    line-height: 1.5;
}
.vcc-pills { display: flex; flex-wrap: wrap; gap: 0.45rem; }
.vcc-pill {
    background: rgba(255,255,255,0.85);
    border: 1px solid rgba(20,18,31,0.07);
    border-radius: 999px;
    padding: 0.3rem 0.8rem;
    font-size: 0.76rem;
    font-weight: 500;
    color: var(--vcc-muted);
}

/* ── Nav tabs (segmented) ── */
.vcc-nav-wrap {
    margin: 0.25rem 0 1.25rem;
}
.vcc-nav-wrap div[data-testid="stRadio"] > div {
    background: rgba(255,255,255,0.92) !important;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(20,18,31,0.08) !important;
    border-radius: 16px !important;
    padding: 6px !important;
    gap: 6px !important;
    box-shadow: 0 4px 20px rgba(20,18,31,0.05);
    flex-direction: row !important;
}
.vcc-nav-wrap div[data-testid="stRadio"] label {
    background: transparent !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.5rem !important;
    font-weight: 600 !important;
    font-size: 1.05rem !important;
    border: none !important;
    transition: all 0.2s ease;
}
.vcc-nav-wrap div[data-testid="stRadio"] label p,
.vcc-nav-wrap div[data-testid="stRadio"] label span,
.vcc-nav-wrap div[data-testid="stRadio"] label div[data-testid="stMarkdownContainer"] {
    font-size: 1.05rem !important;
    font-weight: 600 !important;
}
.vcc-nav-wrap div[data-testid="stRadio"] label:hover {
    background: rgba(255,36,66,0.06) !important;
}
.vcc-nav-wrap div[data-testid="stRadio"] label[data-checked="true"],
.vcc-nav-wrap div[data-testid="stRadio"] label:has(input:checked),
.vcc-nav-wrap div[data-testid="stRadio"] div[role="radiogroup"] label:first-child:has(input:checked),
.vcc-nav-wrap div[data-testid="stRadio"] input:checked + div {
    background: linear-gradient(135deg, var(--vcc-red), var(--vcc-red-soft)) !important;
    color: white !important;
    box-shadow: 0 4px 14px rgba(255,36,66,0.3);
}
.vcc-nav-wrap div[data-testid="stRadio"] label > div:first-child { display: none !important; }

/* ── Stepper ── */
.vcc-stepper {
    display: flex;
    justify-content: space-between;
    margin: 0.5rem 0 1.75rem;
    padding: 0 0.5rem;
    position: relative;
}
.vcc-stepper::before {
    content: '';
    position: absolute;
    top: 22px;
    left: 12%;
    right: 12%;
    height: 2px;
    background: linear-gradient(90deg, #eee, #ddd, #eee);
    z-index: 0;
}
.vcc-step {
    flex: 1;
    text-align: center;
    position: relative;
    z-index: 1;
}
.vcc-step-dot {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    margin: 0 auto 0.6rem;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.95rem;
    border: 2px solid #e8e4ec;
    background: white;
    color: #aaa;
    transition: all 0.25s ease;
}
.vcc-step.active .vcc-step-dot {
    background: linear-gradient(145deg, var(--vcc-red), #ff5580);
    border-color: transparent;
    color: white;
    box-shadow: 0 6px 20px rgba(255,36,66,0.4);
    transform: scale(1.05);
}
.vcc-step.done .vcc-step-dot {
    background: #fff0f3;
    border-color: var(--vcc-red);
    color: var(--vcc-red);
}
.vcc-step-label {
    font-size: 0.82rem;
    font-weight: 600;
    color: #aaa;
}
.vcc-step-sub { font-size: 0.72rem; color: #bbb; font-weight: 400; }
.vcc-step.active .vcc-step-label { color: var(--vcc-red); }
.vcc-step.done .vcc-step-label { color: var(--vcc-muted); }

/* ── Section cards ── */
.vcc-section {
    background: var(--vcc-card);
    border: 1px solid rgba(20,18,31,0.06);
    border-radius: var(--vcc-radius);
    padding: 0;
    margin-bottom: 1.5rem;
    box-shadow: var(--vcc-shadow);
    overflow: hidden;
}
.vcc-section-head {
    background: linear-gradient(90deg, rgba(255,36,66,0.06) 0%, transparent 100%);
    border-bottom: 1px solid rgba(20,18,31,0.05);
    padding: 1.25rem 1.75rem 1rem;
    display: flex;
    align-items: flex-start;
    gap: 1rem;
}
.vcc-section-icon {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: linear-gradient(135deg, #fff0f3, #ffe8f0);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.35rem;
    flex-shrink: 0;
    border: 1px solid rgba(255,36,66,0.12);
}
.vcc-section-title {
    font-size: 1.2rem;
    font-weight: 700;
    color: var(--vcc-ink);
    margin: 0 0 0.2rem 0;
    letter-spacing: -0.02em;
}
.vcc-section-desc {
    font-size: 0.86rem;
    color: var(--vcc-muted);
    margin: 0;
    line-height: 1.45;
}
.vcc-section-body { padding: 1.25rem 1.75rem 1.5rem; }
.vcc-form-panel-label {
    font-size: 1rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    color: var(--vcc-red);
    margin: 0 0 0.75rem 0;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid rgba(255, 36, 66, 0.12);
}

/* ── Track cards ── */
.track-card {
    display: flex;
    gap: 1rem;
    align-items: flex-start;
    border: 1px solid rgba(20,18,31,0.07);
    border-radius: 16px;
    padding: 1.15rem 1.25rem;
    margin-bottom: 0.75rem;
    background: white;
    transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s;
}
.track-card:hover {
    border-color: rgba(255,36,66,0.25);
    box-shadow: 0 8px 28px rgba(255,36,66,0.1);
    transform: translateY(-2px);
}
.track-rank {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 0.9rem;
    flex-shrink: 0;
}
.rank-1 .track-rank { background: linear-gradient(135deg, #ffd700, #ffb800); color: #5c4a00; }
.rank-2 .track-rank { background: linear-gradient(135deg, #e8e8e8, #c0c0c0); color: #444; }
.rank-3 .track-rank { background: linear-gradient(135deg, #f0d5c0, #cd9a7b); color: #5c3a20; }
.track-body strong { color: var(--vcc-ink); font-size: 1.02rem; display: block; margin-bottom: 0.25rem; }
.track-meta { font-size: 0.8rem; color: var(--vcc-muted); line-height: 1.45; }
.track-match {
    display: inline-block;
    background: #fff0f3;
    color: var(--vcc-red);
    font-weight: 700;
    font-size: 0.78rem;
    padding: 0.15rem 0.55rem;
    border-radius: 6px;
    margin-left: 0.35rem;
}

/* ── Template box ── */
.vcc-template-box {
    background: linear-gradient(180deg, #fafafa 0%, #fff 100%);
    border: 1px dashed rgba(124,92,255,0.25);
    border-radius: 14px;
    padding: 1rem 1.25rem;
    margin: 0.75rem 0;
}

/* ── PM ── */
.pm-hero {
    background: linear-gradient(135deg, #f0eeff 0%, #fff5f8 50%, #fff 100%);
    border: 1px solid rgba(124,92,255,0.15);
    border-radius: var(--vcc-radius);
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.25rem;
    box-shadow: var(--vcc-shadow);
}
.pm-hero-title { font-size: 1.25rem; font-weight: 700; margin: 0 0 0.35rem 0; }
.pm-hero-desc { color: var(--vcc-muted); font-size: 0.88rem; margin: 0; }
.pm-empty {
    color: #aaa;
    text-align: center;
    padding: 4rem 1.5rem;
    border: 2px dashed rgba(124,92,255,0.2);
    border-radius: 14px;
    background: linear-gradient(180deg, #faf9ff 0%, #fff 100%);
    line-height: 1.6;
    font-size: 0.9rem;
}
.pm-empty-icon { font-size: 2.5rem; margin-bottom: 0.75rem; opacity: 0.7; }
.pm-bubble {
    background: linear-gradient(90deg, #f8f7ff 0%, #fff 100%);
    border-left: 4px solid var(--vcc-purple);
    border-radius: 0 14px 14px 0;
    padding: 1rem 1.15rem;
    margin: 0.65rem 0;
    font-size: 0.9rem;
    box-shadow: 0 2px 10px rgba(124,92,255,0.06);
}
.pm-bubble-user {
    background: linear-gradient(90deg, #fff5f7 0%, #fff 100%);
    border-left: 4px solid var(--vcc-red);
    border-radius: 0 14px 14px 0;
    padding: 1rem 1.15rem;
    margin: 0.65rem 0 0.65rem 2rem;
    font-size: 0.9rem;
}

/* ── Buttons ── */
div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, var(--vcc-red) 0%, #ff5580 100%) !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 0.6rem 1.25rem !important;
    letter-spacing: 0.01em;
    transition: transform 0.15s, box-shadow 0.15s !important;
}
div.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 24px rgba(255,36,66,0.35) !important;
}
div.stButton > button[kind="secondary"] {
    border-radius: 12px !important;
    font-weight: 600 !important;
}

/* Markdown in step sections */
.vcc-section-body h1, .vcc-section-body h2, .vcc-section-body h3 {
    color: var(--vcc-ink);
    letter-spacing: -0.02em;
}
.vcc-template-box + div, .vcc-section-body [data-testid="stMarkdownContainer"] {
    line-height: 1.65;
}

#MainMenu, footer { visibility: hidden; }
</style>
"""


def inject_theme() -> None:
    st.markdown(VCC_CSS, unsafe_allow_html=True)


def section_open(icon: str, title: str, desc: str) -> None:
    st.markdown(
        f"""
<div class="vcc-section">
  <div class="vcc-section-head">
    <div class="vcc-section-icon">{icon}</div>
    <div>
      <p class="vcc-section-title">{title}</p>
      <p class="vcc-section-desc">{desc}</p>
    </div>
  </div>
  <div class="vcc-section-body">
""",
        unsafe_allow_html=True,
    )


def section_close() -> None:
    st.markdown("</div></div>", unsafe_allow_html=True)


def render_hero() -> None:
    st.markdown(
        """
<div class="vcc-hero">
  <div class="vcc-hero-grid">
    <div>
      <span class="vcc-badge">Creator Onboarding</span>
      <h1>✨ <em>Vibe Content Copilot</em></h1>
      <p class="vcc-tagline">
        帮新手创作者完成起号闭环：从「我是谁」到「写什么赛道」，再到「怎么写出第一篇」。
      </p>
      <div class="vcc-flow-mini">
        <span class="vcc-flow-node">👤 画像</span>
        <span class="vcc-flow-arrow">→</span>
        <span class="vcc-flow-node">🧭 赛道</span>
        <span class="vcc-flow-arrow">→</span>
        <span class="vcc-flow-node">📝 模板</span>
      </div>
      <div class="vcc-pills" style="margin-top:1rem">
        <span class="vcc-pill">📕 小红书</span>
        <span class="vcc-pill">🎯 结构模板</span>
      </div>
    </div>
    <div class="vcc-hero-visual">
      <div class="big-emoji">🚀</div>
      <p><strong>人工策展 + AI 结构化</strong><br>
      预设赛道结构 · 匹配你的画像 · 生成可写模板</p>
    </div>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )


def render_stepper(current: int) -> None:
    steps = [
        (1, "你是谁", "画像输入"),
        (2, "赛道推荐", "Top 3"),
        (3, "内容模板", "开写第一篇"),
    ]
    html = '<div class="vcc-stepper">'
    for num, label, sub in steps:
        cls = "active" if num == current else ("done" if num < current else "")
        dot = "✓" if num < current else str(num)
        html += f"""
        <div class="vcc-step {cls}">
            <div class="vcc-step-dot">{dot}</div>
            <div class="vcc-step-label">{label}<br><span class="vcc-step-sub">{sub}</span></div>
        </div>"""
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def render_nav() -> str:
    st.markdown('<div class="vcc-nav-wrap">', unsafe_allow_html=True)
    view = st.radio(
        label="导航",
        options=["🧭 创作者路径", "💬 PM 拆解助手"],
        index=0 if st.session_state.active_view == "创作者路径" else 1,
        horizontal=True,
        label_visibility="collapsed",
        key="view_radio",
    )
    st.markdown("</div>", unsafe_allow_html=True)
    return "创作者路径" if "创作者路径" in view else "PM 拆解助手"


def track_card_html(rank: int, post: dict) -> str:
    pct = post.get("match_pct", 80)
    return f"""
<div class="track-card rank-{rank}">
  <div class="track-rank">#{rank}</div>
  <div class="track-body">
    <strong>{post['display_name']}<span class="track-match">{pct}% 匹配</span></strong>
    <div class="track-meta">
      {post['id']} · {post['substyle_name']}<br>
      起号难度 {post['difficulty']} · 成长速度 {post['growth_speed']}
    </div>
  </div>
</div>"""
