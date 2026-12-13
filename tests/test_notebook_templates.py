import ast
from scripts.run_all import starter_scripts

def test_python_templates():
    paths = starter_scripts()
    assert len(paths) == 15
    for path in paths:
        assert path.suffix == ".py"
        ast.parse(path.read_text(encoding="utf-8"))
