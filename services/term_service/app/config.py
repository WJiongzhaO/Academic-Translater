from pydantic_settings import BaseSettings
import sys
import os

# 添加共享模块路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'shared'))
from ports import ServicePorts


class Settings(BaseSettings):
    # 服务端口配置
    PORT: int = ServicePorts.TERM_SERVICE_PORT
    HOST: str = "0.0.0.0"  # 允许外部访问
    
    # API配置
    API_PREFIX: str = "/api/v1"
    TITLE: str = "Term Service"
    DESCRIPTION: str = "术语服务"
    VERSION: str = "1.0.0"
    
    # CORS配置
    CORS_ORIGINS: list = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]
    
    # 日志配置
    LOG_LEVEL: str = "info"
    
    # DashScope
    DASHSCOPE_API_KEY: str
    QWEN_MODEL: str = "qwen-plus"

    # 百度翻译
    BAIDU_APP_ID: str="20251210002516271"
    BAIDU_SECRET_KEY: str ="H6gn6L1uEQgSkDq8f13G"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
