import yaml
from src.config import ROOT

def test_skill_contract():
    skills = sorted((ROOT / ".github/skills").rglob("SKILL.md"))
    expected = {
        "01_project_management": {"project-planning","git-collaboration","project-qa","automation-engineering"},
        "02_data_engineering": {"source-research","data-engineering","python-development"},
        "03_data_analysis": {"eda-analysis","statistical-analysis","data-visualization","business-analysis"},
        "04_delivery": {"dashboard-development","documentation","career-portfolio"},
        "05_learning": {"learning-coach"},
    }
    assert len(skills) == 15
    assert {p.parent.parent.name for p in skills} == set(expected)
    for group,names in expected.items():
        assert {p.parent.name for p in skills if p.parent.parent.name==group}==names
    for path in skills:
        text = path.read_text(encoding="utf-8")
        assert text.startswith("---\n")
        _, header, content = text.split("---", 2)
        meta = yaml.safe_load(header)
        assert meta["name"] == path.parent.name
        assert meta["description"]
        assert all(section in content for section in ("## 입력", "## 수행 절차", "## 산출물", "## 위험 및 중단 기준", "## 최종 검수"))
