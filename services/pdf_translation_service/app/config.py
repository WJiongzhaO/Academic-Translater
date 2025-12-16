from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SERVICE_NAME: str = "pdf-translation-service"

    TEXT_TRANSLATE_URL: str = ""
    IMAGE_TRANSLATE_URL: str = ""
    TERM_SERVICE_URL: str = ""

    TMP_DIR: str = "./tmp"

    class Config:
        env_file = ".env"

settings = Settings()
