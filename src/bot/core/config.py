# src/bot/core/config.py
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    BOT_TOKEN: str
    ADMIN_IDS: tuple
    DATABASE_URL: str
    LOG_LEVEL: str = "INFO"
    BASE_URL: str = ""

def load_config() -> Config:
    token = os.getenv("BOT_TOKEN") or ""
    admins = tuple(int(x) for x in os.getenv("ADMIN_IDS","").split(",") if x.strip())
    db = os.getenv("DATABASE_URL", "sqlite:///./data/bot.db")
    log = os.getenv("LOG_LEVEL", "INFO")
    base = os.getenv("BASE_URL", "")
    return Config(BOT_TOKEN=token, ADMIN_IDS=admins, DATABASE_URL=db, LOG_LEVEL=log, BASE_URL=base)
