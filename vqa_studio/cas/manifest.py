from __future__ import annotations
import os, json
from typing import Dict, Any

MANIFEST_DIR = os.path.abspath(os.path.join(os.getcwd(), "artifacts", "manifests"))

def _path_for(item_id: str) -> str:
    return os.path.join(MANIFEST_DIR, f"{item_id}.json")

def load_manifest(item_id: str) -> Dict[str, Any]:
    path = _path_for(item_id)
    if not os.path.exists(path):
        return {}
    with open(path, "r") as f:
        return json.load(f)

def save_manifest(item_id: str, data: Dict[str, Any]) -> None:
    os.makedirs(MANIFEST_DIR, exist_ok=True)
    path = _path_for(item_id)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, sort_keys=True)
