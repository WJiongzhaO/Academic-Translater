from pydantic_settings import BaseSettings


class Settings(BaseSettings):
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
