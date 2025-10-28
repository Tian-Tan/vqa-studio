from __future__ import annotations
from typing import Optional, Dict
from PIL import Image

# A deterministic mock predictor: returns 'one'/'two'/'three' if the question mentions that color; else 'unknown'.
def _answer_for(question: str) -> str:
    q = question.lower()
    if "red" in q: return "three"   # our toy image 0 draws 1 red? (We intentionally mismatch to test eval)
    if "green" in q: return "one"
    if "blue" in q: return "two"
    return "unknown"

class MockVQAPredictor:
    def __init__(self, seed: Optional[int] = None):
        self.seed = seed

    def predict(self, image: Image.Image, question: str, *, seed: Optional[int] = None,
                max_new_tokens: int = 64, temperature: float = 0.0,
                extra: Optional[Dict] = None) -> str:
        return _answer_for(question)
