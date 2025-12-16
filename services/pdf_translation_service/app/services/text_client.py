# app/services/text_client.py
import httpx
from typing import Optional
from app.config import settings

class TextTranslationClient:
    """文本翻译服务客户端"""
    
    def __init__(self):
        self.base_url = settings.TEXT_TRANSLATION_SERVICE_URL
        self.timeout = 30.0
    
    async def translate_text(
        self, 
        text: str, 
        source_lang: str = "en", 
        target_lang: str = "zh"
    ) -> str:
        """
        翻译文本
        
        参数:
            text: 要翻译的文本
            source_lang: 源语言代码
            target_lang: 目标语言代码
            
        返回:
            翻译后的文本
        """
        if not text.strip():
            return text
            
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.post(
                    f"{self.base_url}/translate",
                    json={
                        "text": text,
                        "source_lang": source_lang,
                        "target_lang": target_lang
                    }
                )
                response.raise_for_status()
                result = response.json()
                return result.get("translated_text", text)
            except Exception as e:
                print(f"Translation failed: {e}")
                return text

# 创建全局客户端实例
text_client = TextTranslationClient()

# 提供同步接口以兼容现有代码
def translate_text(
    text: str, 
    source_lang: str = "en", 
    target_lang: str = "zh"
) -> str:
    """
    翻译文本（同步接口）
    
    参数:
        text: 要翻译的文本
        source_lang: 源语言代码
        target_lang: 目标语言代码
        
    返回:
        翻译后的文本
    """
    import asyncio
    
    # 如果已经在事件循环中，创建一个新的任务
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # 如果已经在运行的事件循环中，使用 run_in_executor
            import concurrent.futures
            with concurrent.futures.ThreadPoolExecutor() as executor:
                future = executor.submit(
                    lambda: asyncio.run(text_client.translate_text(text, source_lang, target_lang))
                )
                return future.result()
        else:
            # 如果没有运行的事件循环，直接运行
            return loop.run_until_complete(text_client.translate_text(text, source_lang, target_lang))
    except RuntimeError:
        # 如果没有事件循环，创建一个新的
        return asyncio.run(text_client.translate_text(text, source_lang, target_lang))