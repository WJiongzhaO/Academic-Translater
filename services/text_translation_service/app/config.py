from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    全局配置
    """

    # DashScope（阿里云百炼）
    DASHSCOPE_API_KEY: str

    # 默认模型（可改成 qwen-max / qwen-plus）
    QWEN_MODEL: str = "qwen-plus"

    # 翻译参数
    QWEN_TEMPERATURE: float = 0.2
    QWEN_MAX_TOKENS: int = 2048

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
