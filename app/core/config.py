import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")


class Settings:
    def __init__(self):
        self._mongo_url = None
        self._db_name = None

    @property
    def mongo_url(self):
        if self._mongo_url is None:
            v = os.getenv("MONGO_URL", "mongodb://localhost:27017").strip()
            if not v or not v.startswith("mongodb"):
                raise ValueError("MONGO_URL must be a valid MongoDB connection string")
            self._mongo_url = v
        return self._mongo_url

    @property
    def db_name(self):
        if self._db_name is None:
            self._db_name = os.getenv("DB_NAME", "hrms_lite").strip() or "hrms_lite"
        return self._db_name


@lru_cache
def get_settings():
    return Settings()
