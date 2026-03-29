from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "AI Money Mentor"
    debug: bool = True

settings = Settings()