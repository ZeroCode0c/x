import ast
import json
from pathlib import Path
from string import Formatter

root = Path("src/xarchive")


def schema(path):
    return {
        key: sorted(field for _, field, _, _ in Formatter().parse(value) if field)
        for key, value in json.loads(path.read_text()).items()
    }


base = schema(root / "i18n/en.json")
for path in (root / "i18n").glob("*.json"):
    assert schema(path) == base, path
for path in root.glob("*.py"):
    for node in ast.walk(ast.parse(path.read_text())):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "t"
        ):
            assert node.args[0].value in base, node.lineno
