import os
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DB_HOST: str = Field("localhost", description="Адрес хоста базы данных")
    DB_PORT: int = Field(5433, description="Порт базы данных")
    DB_NAME: str = Field("fast_api", description="Имя базы данных")
    DB_USER: str = Field("amin", description="Пользователь базы данных")
    DB_PASSWORD: str = Field(..., description="Пароль пользователя базы данных")  # обязательно через .env
    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env")
    )


settings = Settings()


def get_db_url():
    return (
        f"postgresql+asyncpg://{settings.DB_USER}:{settings.DB_PASSWORD}"
        f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
    )