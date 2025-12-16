import os
import sys
from pydantic_settings import BaseSettings

# 添加共享模块路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'shared'))
from ports import ServicePorts

class Settings(BaseSettings):
    """
    全局配置
    """
    
    # 服务端口配置
    PORT: int = ServicePorts.TEXT_TRANSLATION_PORT
    HOST: str = "0.0.0.0"  # 允许外部访问
    
    # API配置
    API_PREFIX: str = "/api/v1"
    TITLE: str = "Text Translation Service"
    DESCRIPTION: str = "文本翻译微服务（供 PDF / Dify 调用）"
    VERSION: str = "1.0.0"
    
    # DashScope（阿里云百炼）
    DASHSCOPE_API_KEY: str

    # 默认模型（可改成 qwen-max / qwen-plus）
    QWEN_MODEL: str = "qwen-plus"

    # 翻译参数
    QWEN_TEMPERATURE: float = 0.2
    QWEN_MAX_TOKENS: int = 2048
    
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