from fastapi import FastAPI
from app.api.translate import router as translate_router

# 创建 FastAPI 应用
app = FastAPI(
    title="Text Translation Service",
    description="文本翻译微服务（供 PDF / Dify 调用）",
    version="1.0.0"
)

# 注册路由
app.include_router(translate_router, prefix="/translate", tags=["Text Translation"])
