from pydantic import BaseModel, Field

class TranslateRequest(BaseModel):
    text: str = Field(..., description="待翻译文本")
    source_lang: str = Field("en", description="源语言")
    target_lang: str = Field("zh", description="目标语言")

class TranslateResponse(BaseModel):
    translated_text: str = Field(..., description="翻译后的文本")
