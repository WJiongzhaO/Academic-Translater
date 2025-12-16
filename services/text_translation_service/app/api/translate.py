from fastapi import APIRouter, HTTPException
from app.schemas.translate import TranslateRequest, TranslateResponse
from app.core.qwen_translate import translate_text

router = APIRouter()

@router.post("/", response_model=TranslateResponse)
def translate(req: TranslateRequest):
    """
    文本翻译接口
    """
    try:
        result = translate_text(
            text=req.text,
            source_lang=req.source_lang,
            target_lang=req.target_lang
        )
        return TranslateResponse(translated_text=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
