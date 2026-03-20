import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _normalize_database_url(database_url: str) -> str:
    if database_url.startswith("postgresql://"):
        return database_url.replace("postgresql://", "postgresql+psycopg://", 1)
    return database_url


def _build_database_url() -> str:
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        return _normalize_database_url(database_url)

    backend = os.getenv("DATABASE_BACKEND", "sqlite").lower()
    if backend == "postgresql":
        driver = os.getenv("DB_DRIVER", "psycopg")
        user = os.getenv("POSTGRES_USER", "jobuser")
        password = os.getenv("POSTGRES_PASSWORD", "jobpassword")
        host = os.getenv("DB_HOST", "localhost")
        port = os.getenv("DB_PORT", "5432")
        name = os.getenv("POSTGRES_DB", "jobtracker")
        return f"postgresql+{driver}://{user}:{password}@{host}:{port}/{name}"

    sqlite_path = os.getenv("SQLITE_PATH", "./jobs.db")
    return f"sqlite:///{sqlite_path}"


@dataclass(frozen=True)
class Settings:
    database_url: str


settings = Settings(database_url=_build_database_url())
