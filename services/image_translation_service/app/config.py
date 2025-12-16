import os
import sys
from pydantic_settings import BaseSettings
from pydantic import Field

# 添加共享模块路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'shared'))
from ports import ServicePorts

class Settings(BaseSettings):
    # 服务端口配置
    PORT: int = ServicePorts.IMAGE_TRANSLATION_PORT
    HOST: str = "0.0.0.0"  # 允许外部访问
    
    # API配置
    API_PREFIX: str = "/api/v1"
    TITLE: str = "Image Translation Service"
    DESCRIPTION: str = "图片翻译微服务"
    VERSION: str = "1.0.0"
    
    # 百度图片翻译
    baidu_app_id: str = "20251210002516271"
    baidu_api_key: str = "KVai_d4sgpp3oqtpc2h7pcdg0"
    baidu_secret_key: str = "H6gn6L1uEQgSkDq8f13G"

    # 翻译语言
    source_lang: str = "en"
    target_lang: str = "zh"
    
    # 日志配置
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    # CORS配置
    CORS_ORIGINS: list = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()