# app/services/term_client.py
import requests
from typing import Dict, Any

def translate_term(term: str, source_lang: str, target_lang: str) -> str:
    """
    调用术语翻译服务，将术语从源语言翻译为目标语言。
    
    Args:
        term: 待翻译的术语
        source_lang: 源语言代码（如'en'）
        target_lang: 目标语言代码（如'zh'）
    
    Returns:
        翻译后的术语
    """
    payload = {
        "term": term,
        "source_lang": source_lang,
        "target_lang": target_lang
    }
    try:
        response = requests.post(
            "http://localhost:8002/translate/term",  
            json=payload,
            timeout=10
        )
        response.raise_for_status()
        result = response.json()
        
        if result.get("success", False) and "translated_term" in result:
            return result["translated_term"]
        else:
            raise ValueError(f"术语翻译服务返回错误: {result}")
    except Exception as e:
        raise RuntimeError(f"术语翻译请求失败: {str(e)}")