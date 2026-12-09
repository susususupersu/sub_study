import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from src.common.paths import ROOT

def engine():
    """로컬 .env의 DATABASE_URL로 SQLAlchemy 연결 엔진을 만듭니다.

    실제 연결은 엔진을 사용하는 시점에 이루어집니다. 호출 전에 대상 DB가
    localhost의 승인된 개발 DB인지 확인하는 상위 로직을 유지해야 합니다.
    """
    load_dotenv(ROOT / ".env")
    # 접속 주소·계정·비밀번호는 코드에 직접 적지 않습니다.
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL is not configured; see DB guide")
    return create_engine(url, pool_pre_ping=True)

