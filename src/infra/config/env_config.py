from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PYTHON_ENV: str = Field(default='local')
    POSTGRES_URL: str = Field()
    DEBUG_MODE: bool = Field(default=False)
    SERVICE_NAME: str = Field(default='fastapi')
    AWS_REGION: str = Field()
    AUTH0_DOMAIN: str = Field()
    AUTH0_API_AUDIENCE: str = Field()

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra="ignore",
        validate_default=True
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
