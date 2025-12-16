# app/core/pipeline.py
from typing import List, Dict, Any, Tuple
from pathlib import Path
import logging
from app.core.blocks import TextBlock, ImageBlock, PlaceholderBlock
from app.services.text_client import translate_text
from app.services.image_client import translate_image
from app.services.term_client import translate_term
import pdfplumber
import cv2
import numpy as np
from PIL import Image
import io
import re

logger = logging.getLogger(__name__)

def is_likely_term(text: str) -> bool:
    """
    判断文本是否可能是术语（简单规则）
    - 长度在2-15个字符
    - 包含字母、数字或下划线
    - 不是常见单词（简化版）
    """
    # 简单规则：长度在2-15之间，且包含字母或数字
    if len(text) < 2 or len(text) > 15:
        return False
    
    # 检查是否包含字母或数字
    if not any(c.isalnum() for c in text):
        return False
    
    # 简单过滤常见单词（实际项目中应使用术语库）
    common_words = {'the', 'and', 'of', 'to', 'in', 'a', 'is', 'that', 'it', 'for'}
    if text.lower() in common_words:
        return False
    
    return True

def extract_images_from_pdf(pdf_path: str) -> List[Tuple[int, bytes]]:
    """
    从PDF中提取所有图片，返回 (page_number, image_bytes) 列表
    """
    images = []
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            for img in page.images:
                try:
                    # 将图像转换为字节
                    img_bytes = img['image'].get_bytes()
                    images.append((page_num, img_bytes))
                except Exception as e:
                    logger.warning(f"提取图片失败 (页面 {page_num}): {str(e)}")
    return images

def process_image_block(image_bytes: bytes) -> str:
    """
    处理图片块，返回翻译后的文本
    """
    try:
        # 使用图片翻译API
        translated_text = translate_image(image_bytes, "auto", "zh")
        return translated_text
    except Exception as e:
        logger.error(f"图片翻译失败: {str(e)}")
        # 如果API失败，尝试用OCR提取文本
        try:
            # 使用OpenCV进行简单OCR（简化版）
            img = cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_COLOR)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
            text = pytesseract.image_to_string(thresh, lang='chi_sim+eng')
            return text.strip()
        except Exception as e2:
            logger.error(f"OCR失败: {str(e2)}")
            return "图片内容无法识别"

def translate_pdf_to_markdown(
    pdf_path: str, 
    source_lang: str = "auto", 
    target_lang: str = "zh"
) -> Dict[str, Any]:
    """
    将PDF文件转换为Markdown格式的翻译文本
    
    Args:
        pdf_path: PDF文件路径
        source_lang: 源语言 (默认自动检测)
        target_lang: 目标语言 (默认中文)
    
    Returns:
        包含翻译结果的字典
    """
    logger.info(f"开始翻译PDF: {pdf_path} 从 {source_lang} 到 {target_lang}")
    
    # 1. 解析PDF内容
    blocks = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                # 文本块
                text = page.extract_text()
                if text and len(text.strip()) > 0:
                    blocks.append(TextBlock(text=text, page_num=page_num))
                
                # 图片块
                for img in page.images:
                    try:
                        img_bytes = img['image'].get_bytes()
                        blocks.append(ImageBlock(img_bytes=img_bytes, page_num=page_num))
                    except Exception as e:
                        logger.warning(f"处理图片失败 (页面 {page_num}): {str(e)}")
                
                # 公式块（简化处理，实际项目中应使用LaTeX解析）
                # 这里仅作为占位，实际应提取公式
                blocks.append(FormulaBlock(latex="", page_num=page_num))
    except Exception as e:
        logger.error(f"PDF解析失败: {str(e)}")
        raise RuntimeError(f"PDF解析失败: {str(e)}")
    
    # 2. 逐块处理
    translated_blocks = []
    for block in blocks:
        if isinstance(block, TextBlock):
            # 1. 先尝试术语翻译
            if is_likely_term(block.text):
                try:
                    translated_text = translate_term(
                        block.text, 
                        source_lang, 
                        target_lang
                    )
                    block.translated_text = translated_text
                except Exception as e:
                    logger.warning(f"术语翻译失败，回退到普通翻译: {str(e)}")
                    translated_text = translate_text(
                        block.text, 
                        source_lang, 
                        target_lang
                    )
                    block.translated_text = translated_text
            else:
                # 普通文本翻译
                translated_text = translate_text(
                    block.text, 
                    source_lang, 
                    target_lang
                )
                block.translated_text = translated_text
            
        elif isinstance(block, ImageBlock):
            # 2. 图片翻译
            translated_caption = process_image_block(block.img_bytes)
            block.translated_text = translated_caption
            
        elif isinstance(block, FormulaBlock):
            # 3. 公式保持不变（但可以翻译公式标签）
            block.translated_text = block.latex  # 公式本身不翻译
            
        translated_blocks.append(block)
    
    # 3. 组装Markdown
    markdown_content = []
    for block in translated_blocks:
        if isinstance(block, TextBlock):
            markdown_content.append(f"**{block.page_num + 1}**\n\n{block.translated_text}\n\n")
        elif isinstance(block, ImageBlock):
            markdown_content.append(f"![图片 {block.page_num + 1}]({block.translated_text})\n\n")
        elif isinstance(block, FormulaBlock):
            markdown_content.append(f"$$\n{block.translated_text}\n$$\n\n")
    
    # 4. 返回结果
    result = {
        "source_lang": source_lang,
        "target_lang": target_lang,
        "pages": len([b for b in blocks if isinstance(b, TextBlock)]),
        "content": "\n".join(markdown_content),
        "blocks_count": len(blocks),
        "processed_blocks": len(translated_blocks)
    }
    
    logger.info(f"PDF翻译完成: {len(translated_blocks)} 个块处理成功")
    return result

def get_pdf_metadata(pdf_path: str) -> Dict[str, Any]:
    """
    获取PDF元数据
    """
    try:
        with pdfplumber.open(pdf_path) as pdf:
            metadata = pdf.metadata
            return {
                "title": metadata.get("title", "未命名"),
                "author": metadata.get("author", "未知作者"),
                "creator": metadata.get("creator", "未知创建者"),
                "producer": metadata.get("producer", "未知生产者"),
                "num_pages": len(pdf.pages)
            }
    except Exception as e:
        logger.error(f"获取PDF元数据失败: {str(e)}")
        return {
            "title": "PDF文档",
            "author": "未知",
            "creator": "PDF解析器",
            "producer": "PDF解析器",
            "num_pages": 0
        }

def save_markdown(result: Dict[str, Any], output_path: str):
    """
    将翻译结果保存为Markdown文件
    """
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(f"# {result['title']}\n\n")
            f.write(f"**作者**: {result['author']}\n")
            f.write(f"**创建者**: {result['creator']}\n")
            f.write(f"**生产者**: {result['producer']}\n")
            f.write(f"**页数**: {result['num_pages']}\n\n")
            f.write(result["content"])
        logger.info(f"Markdown文件已保存: {output_path}")
    except Exception as e:
        logger.error(f"保存Markdown失败: {str(e)}")
        raise RuntimeError(f"保存Markdown失败: {str(e)}")
