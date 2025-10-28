from __future__ import annotations
from typing import Protocol, Optional, Dict, List
from PIL import Image
import time
from vqa_studio.schemas import DatasetItem, Prediction

class VQAPredictor(Protocol):
    def predict(self,
                image: Image.Image,
                question: str,
                *,
                seed: Optional[int] = None,
                max_new_tokens: int = 64,
                temperature: float = 0.2,
                extra: Optional[Dict] = None) -> str: ...

def run_batch(predictor: VQAPredictor, items: List[DatasetItem], *, model_name: str) -> List[Prediction]:
    preds: List[Prediction] = []
    from vqa_studio.utils.io import load_image
    for it in items:
        t0 = time.time()
        img = load_image(it.image_uri)
        ans = predictor.predict(img, it.question)
        latency = int(1000*(time.time()-t0))
        preds.append(Prediction(
            item_id=it.id, model_name=model_name, answer=ans, latency_ms=latency
        ))
    return preds
