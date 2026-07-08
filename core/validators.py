"""Agent Workflow 输出校验。"""

from __future__ import annotations

import re

RECOMMEND_HEADING = re.compile(r"###\s*🎯\s*推荐\s*([123])[：:]\s*(.+?)\s*$", re.M)
RECOMMEND_FIELDS = ("匹配度", "子风格", "推荐理由", "时间投入", "起号难度", "成长速度", "内容形态提示")

TEMPLATE_SECTIONS = (
    "### 📌 标题模板库",
    "### 📌 开头模板库",
    "### 📌 内容结构模板",
    "### 📌 填空式首篇草稿",
)


def validate_recommendation(md: str, allowed_posts: list[dict]) -> tuple[bool, list[str]]:
    """校验推荐 Markdown：3 条、字段齐全、display_name 必须在 Top3 库内。"""
    errors: list[str] = []
    allowed_names = {p["display_name"] for p in allowed_posts}

    headings = RECOMMEND_HEADING.findall(md)
    if len(headings) < 3:
        errors.append("须包含「### 🎯 推荐 1/2/3」共 3 条")

    seen_nums = {num for num, _ in headings}
    if seen_nums != {"1", "2", "3"}:
        errors.append("推荐编号须为 1、2、3 各一条")

    for _, name in headings:
        clean = name.strip()
        if clean not in allowed_names:
            errors.append(f"推荐赛道不在库内 Top3：{clean}")

    for field in RECOMMEND_FIELDS:
        if field not in md:
            errors.append(f"缺少字段：{field}")

    return len(errors) == 0, errors


def validate_template(md: str) -> tuple[bool, list[str]]:
    """校验模板 Markdown 四段结构 + 填空草稿。"""
    errors: list[str] = []
    for section in TEMPLATE_SECTIONS:
        if section not in md:
            errors.append(f"缺少段落：{section}")
    if "模板标题" not in md:
        errors.append("缺少「模板标题」")
    if "模板正文" not in md:
        errors.append("缺少「模板正文」")
    return len(errors) == 0, errors
