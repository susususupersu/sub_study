"""Discover exact approved subtree using a personal KOSIS API key."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.collection.catalog import discover_scope

if __name__ == "__main__":
    # KOSIS 분류 경로를 정확히 탐색하고, 수집 전에 웹사이트에서 사람이 재확인합니다.
    root, evidence = discover_scope()
    print(json.dumps({"root_id": root, "path": evidence}, ensure_ascii=False, indent=2))
    print("Cross-check with the KOSIS website before collecting.")
