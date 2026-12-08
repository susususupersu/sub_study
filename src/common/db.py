import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from src.common.paths import ROOT

def engine():
    load_dotenv(ROOT / ".env")
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL is not configured; see DB guide")
    return create_engine(url, pool_pre_ping=True)

