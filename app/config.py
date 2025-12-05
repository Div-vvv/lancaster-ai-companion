from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    gemini_api_key: str | None = None
    app_name: str = "Lancaster AI Study Companion"
    api_key_token: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
