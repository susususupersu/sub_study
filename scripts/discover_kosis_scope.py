"""Discover exact approved subtree using a personal KOSIS API key."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.collection.catalog import discover_scope

if __name__ == "__main__":
    root, evidence = discover_scope()
    print(json.dumps({"root_id": root, "path": evidence}, ensure_ascii=False, indent=2))
    print("Cross-check with the KOSIS website before collecting.")
