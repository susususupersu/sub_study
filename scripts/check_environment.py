import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib
from src.visualization.style import configure

def main():
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Provisional Python 3.12 required; team version pending.")
    for mod in ("pandas","numpy","scipy","sqlalchemy","psycopg","streamlit","plotly","ipykernel"):
        importlib.import_module(mod)
    print("Python:", sys.version.split()[0], "font:", configure() or "NOT VERIFIED")
    print("Import check passed. DB and real data are separate tests.")

if __name__ == "__main__":
    main()

