"""用户反馈：适合 / 不适合 → 权重调整（本地文件 + 可选 GitHub 云端聚合）。"""

from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
WEIGHTS_PATH = DATA_DIR / "feedback_weights.json"
GITHUB_WEIGHTS_PATH = "data/feedback_weights.json"
DEFAULT_REPO = "Nancyzhangyue/vibe-content-copilot"

SUITABLE_BOOST = 3
UNSUITABLE_PENALTY = 5
MAX_BOOST = 15
MIN_BOOST = -15

_cache: dict[str, dict[str, int]] | None = None


def _empty_weights() -> dict:
    return {}


def _github_config() -> tuple[str, str] | None:
    token = os.environ.get("GITHUB_FEEDBACK_TOKEN", "").strip()
    repo = os.environ.get("GITHUB_FEEDBACK_REPO", DEFAULT_REPO).strip() or DEFAULT_REPO
    try:
        import streamlit as st

        if hasattr(st, "secrets"):
            token = token or str(st.secrets.get("GITHUB_FEEDBACK_TOKEN", "")).strip()
            repo = str(st.secrets.get("GITHUB_FEEDBACK_REPO", repo)).strip() or repo
    except Exception:
        pass
    if token:
        return token, repo
    return None


def feedback_store_mode() -> str:
    return "github" if _github_config() else "local"


def _github_request(method: str, url: str, token: str, payload: dict | None = None) -> dict:
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _load_from_github(token: str, repo: str) -> tuple[dict, str | None]:
    url = f"https://api.github.com/repos/{repo}/contents/{GITHUB_WEIGHTS_PATH}"
    try:
        meta = _github_request("GET", url, token)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return _empty_weights(), None
        raise
    content = base64.b64decode(meta["content"]).decode("utf-8")
    data = json.loads(content)
    return (data if isinstance(data, dict) else _empty_weights()), meta.get("sha")


def _save_to_github(token: str, repo: str, weights: dict, sha: str | None) -> None:
    url = f"https://api.github.com/repos/{repo}/contents/{GITHUB_WEIGHTS_PATH}"
    body = {
        "message": "chore: update feedback weights from VCC",
        "content": base64.b64encode(
            json.dumps(weights, ensure_ascii=False, indent=2).encode("utf-8")
        ).decode("ascii"),
    }
    if sha:
        body["sha"] = sha
    _github_request("PUT", url, token, body)


def _load_local() -> dict:
    if not WEIGHTS_PATH.exists():
        return _empty_weights()
    try:
        with WEIGHTS_PATH.open(encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else _empty_weights()
    except (json.JSONDecodeError, OSError):
        return _empty_weights()


def _save_local(weights: dict) -> None:
    WEIGHTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with WEIGHTS_PATH.open("w", encoding="utf-8") as f:
        json.dump(weights, f, ensure_ascii=False, indent=2)


def load_feedback_weights(*, force_reload: bool = False) -> dict[str, dict[str, int]]:
    global _cache
    if _cache is not None and not force_reload:
        return {k: dict(v) for k, v in _cache.items()}

    cfg = _github_config()
    if cfg:
        token, repo = cfg
        try:
            weights, _ = _load_from_github(token, repo)
            _cache = weights
            return {k: dict(v) for k, v in weights.items()}
        except Exception:
            pass

    weights = _load_local()
    _cache = weights
    return {k: dict(v) for k, v in weights.items()}


def save_feedback_weights(weights: dict) -> None:
    global _cache
    _cache = weights
    _save_local(weights)

    cfg = _github_config()
    if not cfg:
        return
    token, repo = cfg
    try:
        _, sha = _load_from_github(token, repo)
        _save_to_github(token, repo, weights, sha)
    except Exception:
        pass


def record_feedback(post_id: str, suitable: bool) -> dict[str, int]:
    weights = load_feedback_weights(force_reload=True)
    entry = weights.setdefault(post_id, {"suitable": 0, "unsuitable": 0})
    if suitable:
        entry["suitable"] += 1
    else:
        entry["unsuitable"] += 1
    save_feedback_weights(weights)
    return dict(entry)


def feedback_boost(post_id: str) -> int:
    weights = load_feedback_weights()
    entry = weights.get(post_id, {})
    raw = entry.get("suitable", 0) * SUITABLE_BOOST - entry.get("unsuitable", 0) * UNSUITABLE_PENALTY
    return max(MIN_BOOST, min(MAX_BOOST, raw))


def feedback_summary(post_id: str) -> str:
    weights = load_feedback_weights()
    entry = weights.get(post_id)
    if not entry:
        return ""
    s, u = entry.get("suitable", 0), entry.get("unsuitable", 0)
    parts = []
    if s:
        parts.append(f"👍 {s}")
    if u:
        parts.append(f"👎 {u}")
    return " · ".join(parts)
