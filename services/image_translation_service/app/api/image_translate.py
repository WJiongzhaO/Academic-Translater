# app/api/image_translate.py
# 在文件开头添加
from loguru import logger  # ✅ 添加这行
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.baidu_image_translate import translate_image_bytes

router = APIRouter(prefix="/image", tags=["Image Translation"])

@router.post("/translate")
async def translate_image(file: UploadFile = File(...)):
    """
    图片翻译接口：接收图片文件，返回结构化翻译结果
    """
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="图片内容为空")

    result = translate_image_bytes(content)
    # 检查百度返回的错误
    if result.get("error_code") != "0":
        error_msg = result.get("error_msg", "未知错误")
        logger.error(f"百度图片翻译错误: {error_msg}")
        raise HTTPException(status_code=500, detail=f"翻译失败: {error_msg}")

    # 成功时直接返回
    return {
        "status": "success",
        "result": result.get("result", {})
    }
