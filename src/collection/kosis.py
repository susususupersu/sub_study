"""API credentials stay local. Verify endpoint and table parameters against KOSIS guide."""
import os
import requests
from dotenv import load_dotenv
from src.common.paths import ROOT

def fetch_json(endpoint, params):
    """허용 목록에 등록된 KOSIS API에서 JSON을 가져옵니다.

    API 키는 저장소에 넣지 않고 프로젝트 루트의 로컬 .env에서 읽습니다.
    endpoint와 params는 호출자가 공식 API 정의를 확인해 전달해야 합니다.
    """
    if endpoint not in {"https://kosis.kr/openapi/statisticsList.do", "https://kosis.kr/openapi/Param/statisticsParameterData.do"}:
        raise ValueError("Endpoint not approved")
    # .env는 개인 PC 전용 파일이며 Git에 커밋하지 않습니다.
    load_dotenv(ROOT / ".env")
    key = os.getenv("KOSIS_API_KEY")
    if not key:
        raise RuntimeError("Set KOSIS_API_KEY locally")
    try:
        # API 키는 요청에만 사용하고 오류 메시지/로그에 출력하지 않습니다.
        response = requests.get(endpoint, params={**params, "apiKey": key, "format": "json"}, timeout=30)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        raise RuntimeError("KOSIS request failed; verify endpoint, parameters and key privately") from None
    if isinstance(data, dict) and ("err" in data or "errMsg" in data):
        raise RuntimeError("KOSIS returned an API error; inspect parameter definitions")
    return data

