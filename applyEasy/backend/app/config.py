# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    naukri_username: str
    naukri_password: str
    llama_api_url: str

    class Config:
        env_file = ".env"

settings = Settings()
