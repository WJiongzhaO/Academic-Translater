from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    # 百度图片翻译
    baidu_app_id: str ="20251210002516271"
    baidu_api_key: str ="KVai_d4sgpp3oqtpc2h7pcdg0"
    baidu_secret_key: str ="H6gn6L1uEQgSkDq8f13G"

    # 翻译语言
    source_lang: str = "en"
    target_lang: str = "zh"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
