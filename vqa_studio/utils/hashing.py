from __future__ import annotations
import hashlib, json

def sha256_bytes(data: bytes) -> str:
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()

def sha256_json(obj) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",",":")).encode("utf-8")
    return sha256_bytes(payload)

def path_cas_sha256(hexhash: str) -> str:
    # e.g., sha256/ab/cd/<hex>
    return f"sha256/{hexhash[:2]}/{hexhash[2:4]}/{hexhash}"
