from pathlib import Path
from pydantic import BaseSettings, AnyUrl, SecretStr


class Settings(BaseSettings):
    secret_key: SecretStr
    debug: bool = False
    allowed_origins: str = "http://localhost:3000,http://localhost"
    db_user: str = "cancionero"
    db_password: str = "cancionero"
    db_name: str = "cancionero"
    db_host: str = "localhost"
    db_port: int = 5432
    database_url: str | None = None
    smtp_host: str | None = None
    smtp_port: int | None = None
    smtp_user: str | None = None
    smtp_password: str | None = None
    smtp_from: str | None = None
    web_port: int = 80

    class Config:
        env_file = Path(__file__).resolve().parents[2] / ".env"
        env_file_encoding = "utf-8"


settings = Settings()
