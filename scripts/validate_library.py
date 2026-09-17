# -*- coding: utf-8 -*-
"""Validate library and app."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

REAL_IDS = {
    "G-01", "G-02", "G-03", "G-04",
    "S-01", "S-02", "S-03", "S-04",
    "E-01", "E-02", "E-03", "E-04",
    "D-01", "D-02", "D-03", "D-04",
    "B-01", "F-01", "H-01", "W-01", "K-01", "T-01",
}

def main():
    posts_dir = ROOT / "data" / "posts"
    print("=== JSON 校验 ===")
    errors = []
    for f in sorted(posts_dir.glob("*.json")):
        try:
            d = json.load(f.open(encoding="utf-8"))
            pid = d.get("id", f.stem)
            post_len = len(d.get("post", ""))
            has_stats = "stats" in d
            status = "真实帖" if pid in REAL_IDS else "待换"
            print(f"{pid:6} OK  post={post_len} chars  stats={has_stats}  [{status}]")
        except Exception as e:
            errors.append(f"{f.name}: {e}")
            print(f"{f.name} BAD: {e}")

    print("\n=== 库加载 ===")
    from core.library import load_all_posts, recommend_top3
    from core.profile import format_profile

    posts = load_all_posts()
    print(f"load_all_posts: {len(posts)} 篇")

    profile = format_profile(
        "学生", "大四", ["穿搭", "副业赚钱"], "",
        ["审美能力"], "", ["涨粉"], "",
    )
    top3 = recommend_top3(profile)
    print("推荐 Top3:", ", ".join(f"{p['id']} {p['display_name']}" for p in top3))

    print("\n=== app / prompts 导入 ===")
    from core.prompt_constants import BENCHMARK_ANALYZE_PROMPT, ANALYZE_PROMPT
    import app  # noqa: F401
    print("BENCHMARK_ANALYZE_PROMPT:", len(BENCHMARK_ANALYZE_PROMPT))
    print("app import: OK")

    if errors:
        print("\nFAILED:", errors)
        sys.exit(1)
    print("\nALL CHECKS PASSED")

if __name__ == "__main__":
    main()
