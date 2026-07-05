"""LLM 调用与错误提示。"""

from openai import APIConnectionError, APIStatusError, AuthenticationError, OpenAI


PROVIDER_PRESETS = {
    "DeepSeek（国内推荐）": {
        "base_url": "https://api.deepseek.com",
        "models": ["deepseek-chat"],
        "default_model": "deepseek-chat",
        "key_hint": "在 platform.deepseek.com 创建 API Key",
    },
    "OpenAI（需可访问国际网络）": {
        "base_url": "https://api.openai.com/v1",
        "models": ["gpt-4o-mini", "gpt-4o"],
        "default_model": "gpt-4o-mini",
        "key_hint": "在 platform.openai.com 创建 API Key",
    },
}


def call_llm(api_key: str, base_url: str, model: str, system: str, user: str) -> str:
    client = OpenAI(
        api_key=api_key.strip(),
        base_url=base_url.strip(),
        timeout=90.0,
    )
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0.7,
    )
    return response.choices[0].message.content


def friendly_api_error(exc: Exception) -> str:
    if isinstance(exc, APIConnectionError):
        return (
            "**网络连接失败**\n\n"
            "1. 国内建议选 **DeepSeek**\n"
            "2. Base URL：DeepSeek 为 `https://api.deepseek.com`\n"
            "3. 或开启 **演示模式** 先体验完整流程"
        )
    if isinstance(exc, AuthenticationError):
        return "**API Key 无效** → 检查是否复制完整、是否选对服务商"
    if isinstance(exc, APIStatusError):
        if exc.status_code == 402:
            return (
                "**账户余额不足（402）**\n\n"
                "→ platform.deepseek.com 充值\n"
                "→ 或开启侧边栏 **演示模式**"
            )
        return f"**API 返回错误 {exc.status_code}**：{exc.message}"
    return str(exc)
