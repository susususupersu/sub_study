from pathlib import Path
import yaml
from src.common.paths import ROOT

def test_skill_contract():
    skills = sorted((ROOT / ".github/skills").glob("*/SKILL.md"))
    assert len(skills) == 16
    for path in skills:
        text = path.read_text(encoding="utf-8")
        assert text.startswith("---\n")
        _, header, content = text.split("---", 2)
        meta = yaml.safe_load(header)
        assert meta["name"] == path.parent.name
        assert meta["description"]
        assert all(section in content for section in ("## 입력", "## 수행 절차", "## 산출물", "## 위험 및 중단 기준", "## 최종 검수"))
