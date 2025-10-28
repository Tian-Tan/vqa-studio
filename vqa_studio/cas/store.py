from __future__ import annotations
import os, io, json, time
from typing import Tuple
from vqa_studio.utils.hashing import sha256_bytes, path_cas_sha256

BASE = os.path.abspath(os.path.join(os.getcwd(), "artifacts", "cas"))

def _ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)

def put_bytes(data: bytes) -> Tuple[str, str]:
    """Store bytes in a content‑addressed location; return (hexhash, fs_path)."""
    hexhash = sha256_bytes(data)
    rel = path_cas_sha256(hexhash)
    full_dir = os.path.join(BASE, os.path.dirname(rel))
    _ensure_dir(full_dir)
    full_path = os.path.join(BASE, rel)
    if not os.path.exists(full_path):
        with open(full_path, "wb") as f:
            f.write(data)
    return hexhash, full_path

def get_path(hexhash: str) -> str:
    rel = path_cas_sha256(hexhash)
    full_path = os.path.join(BASE, rel)
    if not os.path.exists(full_path):
        raise FileNotFoundError(full_path)
    return full_path
