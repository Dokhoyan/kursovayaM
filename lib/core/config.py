from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Online Store API"
    app_version: str = "1.1.0"
    app_description: str = (
        "Service-style CRUD API для интернет-магазина: категории, товары, заказы. "
        "FastAPI + Pydantic + PostgreSQL."
    )
    api_v1_prefix: str = "/api/v1"

    postgres_user: str = Field(default="store_user", alias="POSTGRES_USER")
    postgres_password: str = Field(default="store_password", alias="POSTGRES_PASSWORD")
    postgres_db: str = Field(default="store_db", alias="POSTGRES_DB")
    postgres_host: str = Field(default="localhost", alias="POSTGRES_HOST")
    postgres_port: int = Field(default=5432, alias="POSTGRES_PORT")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


settings = Settings()
