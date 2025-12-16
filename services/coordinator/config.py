import os
import sys
from pydantic import BaseModel

# 添加共享模块路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))
from ports import ServicePorts

class Settings(BaseModel):
    # Qwen
    DASHSCOPE_API_KEY: str = os.getenv("DASHSCOPE_API_KEY")

    # 服务端口配置
    PORT: int = ServicePorts.COORDINATOR_PORT
    HOST: str = "0.0.0.0"  # 允许外部访问
    
    # 微服务地址配置（使用统一端口配置）
    TEXT_SERVICE_URL: str = os.getenv("TEXT_SERVICE_URL", ServicePorts.text_translation_url())
    IMAGE_SERVICE_URL: str = os.getenv("IMAGE_SERVICE_URL", ServicePorts.image_translation_url())
    TERM_SERVICE_URL: str = os.getenv("TERM_SERVICE_URL", ServicePorts.term_service_url())
    PDF_SERVICE_URL: str = os.getenv("PDF_SERVICE_URL", ServicePorts.pdf_translation_url())
    
    # API配置
    API_PREFIX: str = "/api/v1"
    TITLE: str = "Coordinator Service"
    DESCRIPTION: str = "学术翻译协调器服务，负责协调各个翻译服务"
    VERSION: str = "1.0.0"
    
    # 日志配置
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    # CORS配置
    CORS_ORIGINS: list = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]

settings = Settings()