import argparse
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.config import ROOT
from src.repository import publish_candidate
if __name__ == "__main__":
    p=argparse.ArgumentParser()
    for flag in ("csv","evidence","table-id"):
        p.add_argument("--"+flag,required=True)
    p.add_argument("--reviewed-local-only",action="store_true",required=True)
    a=p.parse_args()
    print(publish_candidate(ROOT,a.csv,a.evidence,a.table_id,a.reviewed_local_only))
    print("Review and register manifest before enabling lookup.")
