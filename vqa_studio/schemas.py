from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime

class DatasetItem(BaseModel):
    id: str
    image_uri: str
    question: str
    split: str = "test"
    meta: Dict = Field(default_factory=dict)

class GroundTruth(BaseModel):
    id: str
    answers: List[str]
    meta: Dict = Field(default_factory=dict)

class ArtifactRef(BaseModel):
    algo: str
    cfg_hash: str
    input_hash: str
    content_hash: str
    created_at: datetime
    uri: str
    lineage: Dict

class Prediction(BaseModel):
    item_id: str
    model_name: str
    answer: str
    score: Optional[float] = None
    latency_ms: Optional[int] = None
    tokens_in: Optional[int] = None
    tokens_out: Optional[int] = None
    cost_usd: Optional[float] = None
    meta: Dict = Field(default_factory=dict)

class RunRecord(BaseModel):
    run_id: str
    dataset_name: str
    split: str
    model_name: str
    prompt_template_hash: str
    seed: Optional[int] = None
    started_at: datetime
    finished_at: datetime
    metrics: Dict
