from __future__ import annotations
import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

def write_json(results: list[Any], path: str) -> str:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = [asdict(r) for r in results]
    p.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return str(p)
