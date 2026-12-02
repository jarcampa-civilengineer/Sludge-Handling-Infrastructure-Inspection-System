import json
from pathlib import Path

DATA_DIR = Path("data")

def save_inspection(record):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / f"sludge_inspection_{record['inspection_id']}.json"
    path.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return str(path)

def load_inspections():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    records = []
    for path in sorted(DATA_DIR.glob("sludge_inspection_*.json")):
        try:
            records.append(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            continue
    return records
