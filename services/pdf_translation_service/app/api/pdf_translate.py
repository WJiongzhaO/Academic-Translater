# app/api/pdf_translate.py
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
import os
import uuid
import shutil
from typing import Optional
from pydantic import BaseModel
from app.core.pipeline import translate_pdf_to_markdown
from app.core.layout import LayoutAnalyzer
from app.core.parser import PDFParser
from app.config import settings

# 创建路由器
router = APIRouter()

# 请求和响应模型
class PDFTranslateRequest(BaseModel):
    pdf_id: str
    source_lang: Optional[str] = "en"
    target_lang: Optional[str] = "zh"

class PDFTranslateResponse(BaseModel):
    success: bool
    markdown: Optional[str] = None
    error: Optional[str] = None

@router.post("/pdf/translate", response_model=PDFTranslateResponse)
async def translate_pdf(
    file: UploadFile = File(...),
    source_lang: str = Form("en"),
    target_lang: str = Form("zh")
):
    """
    上传PDF文件并翻译为Markdown格式
    
    参数:
        file: PDF文件
        source_lang: 源语言代码，默认为"en"
        target_lang: 目标语言代码，默认为"zh"
    
    返回:
        PDFTranslateResponse: 包含翻译结果的响应对象
    """
    try:
        # 1. 保存 PDF
        os.makedirs(settings.TMP_DIR, exist_ok=True)
        pdf_id = str(uuid.uuid4())
        pdf_path = os.path.join(settings.TMP_DIR, f"{pdf_id}.pdf")

        with open(pdf_path, "wb") as f:
            shutil.copyfileobj(file.file, f)

        # 2. 执行 pipeline
        result = translate_pdf_to_markdown(
            pdf_path,
            source_lang,
            target_lang
        )
        
        # 3. 清理临时文件
        try:
            os.remove(pdf_path)
        except:
            pass
        
        # 4. 返回结果
        return PDFTranslateResponse(
            success=True,
            markdown=result
        )
        
    except Exception as e:
        # 确保清理临时文件
        try:
            if 'pdf_path' in locals():
                os.remove(pdf_path)
        except:
            pass
            
        return PDFTranslateResponse(
            success=False,
            error=str(e)
        )

@router.get("/pdf/status/{pdf_id}")
async def get_translation_status(pdf_id: str):
    """
    获取PDF翻译状态（预留接口，当前实现为同步翻译）
    
    参数:
        pdf_id: PDF文件ID
    
    返回:
        翻译状态信息
    """
    return {"status": "completed", "pdf_id": pdf_id}

@router.post("/pdf/parse", response_model=dict)
async def parse_pdf_structure(
    file: UploadFile = File(...)
):
    """
    解析PDF结构，返回页面和块信息（不进行翻译）
    
    参数:
        file: PDF文件
    
    返回:
        包含PDF结构信息的字典
    """
    try:
        # 1. 保存 PDF
        os.makedirs(settings.TMP_DIR, exist_ok=True)
        pdf_id = str(uuid.uuid4())
        pdf_path = os.path.join(settings.TMP_DIR, f"{pdf_id}.pdf")

        with open(pdf_path, "wb") as f:
            shutil.copyfileobj(file.file, f)

        # 2. 解析PDF结构
        parser = PDFParser(pdf_path)
        pages = parser.parse_document()
        
        # 3. 应用布局分析
        analyzer = LayoutAnalyzer()
        layout_pages = analyzer.process_document(pages)
        
        # 4. 转换为可序列化的格式
        result = {
            "pages": []
        }
        
        for page in layout_pages:
            page_data = {
                "number": page.number,
                "width": page.width,
                "height": page.height,
                "blocks": []
            }
            
            for block in page.blocks:
                if hasattr(block, 'to_text'):
                    # TextBlock
                    block_data = {
                        "type": "text",
                        "id": block.id,
                        "bbox": block.bbox,
                        "page_num": block.page_num,
                        "text": block.to_text(),
                        "translated_text": getattr(block, 'translated_text', None)
                    }
                elif hasattr(block, 'latex'):
                    # MathBlock or FormulaBlock
                    block_data = {
                        "type": "math",
                        "id": block.id,
                        "bbox": block.bbox,
                        "page_num": block.page_num,
                        "latex": block.latex,
                        "display": getattr(block, 'display', False)
                    }
                elif hasattr(block, 'img_bytes'):
                    # ImageBlock
                    block_data = {
                        "type": "image",
                        "id": block.id,
                        "bbox": block.bbox,
                        "page_num": block.page_num,
                        "size": len(block.img_bytes)
                    }
                else:
                    # 其他类型
                    block_data = {
                        "type": "unknown",
                        "id": getattr(block, 'id', ''),
                        "bbox": getattr(block, 'bbox', []),
                        "page_num": getattr(block, 'page_num', page.number)
                    }
                
                page_data["blocks"].append(block_data)
            
            result["pages"].append(page_data)
        
        # 5. 清理临时文件
        try:
            os.remove(pdf_path)
        except:
            pass
        
        return result
        
    except Exception as e:
        # 确保清理临时文件
        try:
            if 'pdf_path' in locals():
                os.remove(pdf_path)
        except:
            pass
            
        raise HTTPException(status_code=500, detail=str(e))