# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
import os
from app.config import settings
from app.api import pdf_translate

# 配置日志
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format=settings.LOG_FORMAT
)
logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title=settings.TITLE,
    version=settings.VERSION,
    description=settings.DESCRIPTION
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=settings.CORS_ALLOW_METHODS,
    allow_headers=settings.CORS_ALLOW_HEADERS,
)

# 注册路由
app.include_router(pdf_translate.router, prefix="/api/v1", tags=["PDF翻译"])

# 创建临时目录
os.makedirs(settings.TMP_DIR, exist_ok=True)

@app.on_event("startup")
async def startup_event():
    """应用启动时的初始化操作"""
    logger.info(f"启动 {settings.TITLE} v{settings.VERSION}")
    logger.info(f"临时目录: {settings.TMP_DIR}")
    logger.info(f"文本翻译服务: {settings.TEXT_TRANSLATION_SERVICE_URL}")
    logger.info(f"图片翻译服务: {settings.IMAGE_TRANSLATION_SERVICE_URL}")

@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时的清理操作"""
    logger.info("关闭PDF翻译服务")

@app.get("/")
async def root():
    """根路径，返回服务基本信息"""
    return {
        "service": settings.TITLE,
        "version": settings.VERSION,
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {
        "status": "healthy",
        "service": settings.TITLE,
        "version": settings.VERSION
    }

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """全局异常处理器"""
    logger.error(f"全局异常: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "内部服务器错误",
            "detail": str(exc) if settings.DEBUG else "请联系管理员"
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )