from pydantic import BaseModel, Field
from typing import List, Optional


class ImageBlock(BaseModel):
    """
    单个图片翻译块（百度返回的一行或一个区域）
    """
    src_text: str = Field(..., description="图片中识别出的原文")
    dst_text: str = Field(..., description="翻译后的文本")
    confidence: Optional[float] = Field(
        None, description="识别置信度（如果 API 提供）"
    )


class ImageTranslateResult(BaseModel):
    """
    图片翻译结构化结果
    """
    blocks: List[ImageBlock] = Field(
        default_factory=list,
        description="图片中的文本块翻译结果"
    )
    full_text: Optional[str] = Field(
        None,
        description="合并后的完整译文"
    )


class ImageTranslateResponse(BaseModel):
    """
    图片翻译接口最终返回结构
    """
    status: str = Field("success", description="请求状态")
    service: str = Field("image-translation", description="服务名称")
    result: ImageTranslateResult
    raw: Optional[dict] = Field(
        None,
        description="百度 API 原始返回（调试用）"
    )
