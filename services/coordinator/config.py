import os
from pydantic import BaseModel


class Settings(BaseModel):
    # Qwen
    DASHSCOPE_API_KEY: str = os.getenv("DASHSCOPE_API_KEY")

    # 微服务地址
    TEXT_SERVICE_URL: str = os.getenv("TEXT_SERVICE_URL", "http://localhost:8001")
    IMAGE_SERVICE_URL: str = os.getenv("IMAGE_SERVICE_URL", "http://localhost:8002")
    TERM_SERVICE_URL: str = os.getenv("TERM_SERVICE_URL", "http://localhost:8003")
    PDF_SERVICE_URL: str = os.getenv("PDF_SERVICE_URL", "http://localhost:8004")


settings = Settings()
