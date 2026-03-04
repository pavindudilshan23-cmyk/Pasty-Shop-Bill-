import json
from pathlib import Path

CATALOG_PATH = Path(__file__).resolve().parents[2] / 'data' / 'catalog.json'


def load_catalog(path: Path | None = None):
    path = path or CATALOG_PATH
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    # minimal validation
    for item in data:
        assert {'code','name','price'}.issubset(item)
    return data
