from fastapi import APIRouter, UploadFile, File, Form
import shutil
import os
import uuid

from app.schemas.pdf import PDFTranslateResponse
from app.config import settings
from app.core.pipeline import translate_pdf_to_markdown

router = APIRouter()

@router.post("/pdf/translate", response_model=PDFTranslateResponse)
async def translate_pdf(
    file: UploadFile = File(...),
    source_lang: str = Form("en"),
    target_lang: str = Form("zh")
):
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

        return {
            "success": True,
            "data": result,
            "error": None
        }

    except Exception as e:
        return {
            "success": False,
            "data": None,
            "error": {
                "message": str(e)
            }
        }
