# app/services/image_client.py
import requests
from typing import Dict, Any

def translate_image(image_bytes: bytes, source_lang: str, target_lang: str) -> str:
    """
    调用图片翻译服务，将图片中的文本翻译为指定语言。
    
    Args:
        image_bytes: 图片的二进制数据
        source_lang: 源语言代码（如'en'）
        target_lang: 目标语言代码（如'zh'）
    
    Returns:
        翻译后的文本
    """
    try:
        # 构建请求参数
        params = {
            "source_lang": source_lang,
            "target_lang": target_lang
        }
        
        # 构建文件数据
        files = {
            "image": ("image.png", image_bytes, "image/png")
        }
        
        response = requests.post(
            "http://localhost:8003/translate/image",  
            params=params,
            files=files,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        
        if result.get("status") == "success" and "result" in result:
            # 从result中提取翻译后的文本
            translated_text = result["result"].get("trans", "")
            return translated_text
        else:
            raise ValueError(f"图片翻译服务返回错误: {result}")
    except Exception as e:
        raise RuntimeError(f"图片翻译请求失败: {str(e)}")