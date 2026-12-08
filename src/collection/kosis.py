"""API credentials stay local. Verify endpoint and table parameters against KOSIS guide."""
import os
import requests
from dotenv import load_dotenv
from src.common.paths import ROOT

def fetch_json(endpoint, params):
    if endpoint not in {"https://kosis.kr/openapi/statisticsList.do", "https://kosis.kr/openapi/Param/statisticsParameterData.do"}:
        raise ValueError("Endpoint not approved")
    load_dotenv(ROOT / ".env")
    key = os.getenv("KOSIS_API_KEY")
    if not key:
        raise RuntimeError("Set KOSIS_API_KEY locally")
    try:
        response = requests.get(endpoint, params={**params, "apiKey": key, "format": "json"}, timeout=30)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        raise RuntimeError("KOSIS request failed; verify endpoint, parameters and key privately") from None
    if isinstance(data, dict) and ("err" in data or "errMsg" in data):
        raise RuntimeError("KOSIS returned an API error; inspect parameter definitions")
    return data

