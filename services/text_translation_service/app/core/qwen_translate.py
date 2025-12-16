"""
基于 DashScope Qwen 模型的文本翻译实现
"""

from dashscope import Generation
from app.config import settings


def translate_text(
    text: str,
    source_lang: str = "en",
    target_lang: str = "zh",
) -> str:
    """
    使用 Qwen 大模型进行翻译

    :param text: 原文
    :param source_lang: 源语言
    :param target_lang: 目标语言
    :return: 翻译后的文本
    """

    if not text or not text.strip():
        return ""

    prompt = f"""
你是一个专业的学术翻译助手。
请将以下文本从 {source_lang} 翻译为 {target_lang}。
只返回翻译结果，不要添加解释或额外内容。

文本：
{text}
"""

    try:
        response = Generation.call(
            model=settings.QWEN_MODEL,
            api_key=settings.DASHSCOPE_API_KEY,
            prompt=prompt,
            temperature=settings.QWEN_TEMPERATURE,
            max_tokens=settings.QWEN_MAX_TOKENS,
            result_format="message",  # ⚠️ 关键：避免 string indices 错误
        )
    except Exception as e:
        raise RuntimeError(f"[QWEN API 调用异常] {e}")

    # ======== 安全解析（你之前所有错误都在这里） ========
    try:
        if response.status_code != 200:
            raise RuntimeError(response.message)

        # message 格式下是：response.output.choices[0].message.content
        content = response.output.choices[0].message.content

        if isinstance(content, list):
            # content 可能是 [{"text": "..."}]
            return content[0].get("text", "").strip()

        if isinstance(content, str):
            return content.strip()

        raise RuntimeError(f"未知返回格式: {content}")

    except Exception as e:
        raise RuntimeError(f"[QWEN 响应解析失败] {e}")
