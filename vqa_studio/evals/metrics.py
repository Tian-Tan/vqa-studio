from __future__ import annotations
import re
from typing import List

_WORDS = re.compile(r"\w+")

def normalize(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def exact_match(pred: str, refs: List[str]) -> float:
    pn = normalize(pred)
    for r in refs:
        if pn == normalize(r):
            return 1.0
    return 0.0
