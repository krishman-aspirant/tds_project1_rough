from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET: str
    GITHUB_TOKEN: str

settings = Settings()