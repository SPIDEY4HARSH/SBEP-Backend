from typing import ClassVar
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "supersecret123"
    DATABASE_URL: ClassVar[str] = "mysql+pymysql://root:Harsh417!@127.0.0.1:3306/sbeb_database"
settings = Settings()
