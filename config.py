import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Application configuration loaded from environment variables."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    _raw_db_path = os.getenv("DATABASE_PATH", "lead_tracker.db")
    _db_path = Path(_raw_db_path)
    if not _db_path.is_absolute():
        _db_path = BASE_DIR / _db_path

    SQLALCHEMY_DATABASE_URI = f"sqlite:///{_db_path.as_posix()}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
