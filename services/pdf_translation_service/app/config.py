# app/config.py
import os
import sys
from pydantic import BaseModel

# 添加共享模块路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'shared'))
from ports import ServicePorts

class Settings(BaseModel):
    # 应用配置
    APP_NAME: str = "PDF Translation Service"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # 服务端口配置
    HOST: str = "0.0.0.0"
    PORT: int = ServicePorts.PDF_TRANSLATION_PORT
    
    # API配置
    API_PREFIX: str = "/api/v1"
    TITLE: str = "PDF Translation Service"
    DESCRIPTION: str = "PDF翻译微服务"
    
    # 临时文件目录
    TMP_DIR: str = "./temp"
    
    # 文本翻译服务配置（使用统一端口配置）
    TEXT_TRANSLATION_SERVICE_URL: str = os.getenv(
        "TEXT_TRANSLATION_SERVICE_URL", 
        ServicePorts.text_translation_url()
    )
    
    # 图片翻译服务配置（使用统一端口配置）
    IMAGE_TRANSLATION_SERVICE_URL: str = os.getenv(
        "IMAGE_TRANSLATION_SERVICE_URL", 
        ServicePorts.image_translation_url()
    )
    
    # 术语服务配置（使用统一端口配置）
    TERM_SERVICE_URL: str = os.getenv(
        "TERM_SERVICE_URL", 
        ServicePorts.term_service_url()
    )
    
    # 协调器服务配置（使用统一端口配置）
    COORDINATOR_SERVICE_URL: str = os.getenv(
        "COORDINATOR_SERVICE_URL", 
        ServicePorts.coordinator_url()
    )
    
    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # CORS配置
    CORS_ORIGINS: list = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]
    
    # 文件上传限制
    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_FILE_TYPES: list = ["application/pdf"]
    
    # 翻译配置
    DEFAULT_SOURCE_LANG: str = "en"
    DEFAULT_TARGET_LANG: str = "zh"
    
    # 缓存配置
    CACHE_TTL: int = 3600  # 1小时
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# 创建全局设置实例
settings = Settings()