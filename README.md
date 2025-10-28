# VQA‑Studio (Starter)

This is a minimal, runnable skeleton for your **VQA‑Studio** project: a reusable pipeline for building and evaluating VQA benchmarks.

It includes:
- A content‑addressed **artifact store** (filesystem, SHA‑256 hashed)
- Basic **schemas** (DatasetItem, GroundTruth, Prediction, RunRecord, ArtifactRef)
- A simple **Typer CLI**
- A **mock predictor** adapter to exercise the pipeline without GPUs or APIs
- A tiny **toy dataset** generator and **exact‑match** evaluator
- Basic **run artifacts** and a JSON report

> You can later swap in real extractors (OCR, captions) and real model adapters (vLLM, sglang, API models) behind the same interfaces.

## Quickstart (Poetry)

```bash
# 1) Install deps
poetry install

# 2) Create a toy dataset (3 items)
poetry run vqa-studio ingest-toy --out datasets/toy

# 3) Run a model (mock) and record predictions
poetry run vqa-studio run --dataset datasets/toy --split test --model mock

# 4) Evaluate (exact match) and write metrics
poetry run vqa-studio eval --run-id last

# 5) Inspect run folder
tree runs | less
cat runs/*/metrics.json | jq .
```

## Repo layout (starter)

```
vqa_studio/
  schemas.py
  cli.py
  utils/
    hashing.py
    io.py
  cas/
    store.py
    manifest.py
  data/
    ingest.py
  models/
    caapi.py
    adapters/
      mock.py
  evals/
    metrics.py
Makefile
pyproject.toml
```

## Next steps

- Add **extractors** under `vqa_studio/extractors/` (e.g., `ocr_paddle.py`, `caption_blip.py`) that return `ArtifactRef`s and write Parquet artifacts to the CAS.
- Implement real **model adapters** in `vqa_studio/models/adapters/` using the `VQAPredictor` protocol.
- Replace toy ingest with real dataset loaders (VQAv2, TextVQA, ChartQA) that normalize into Parquet.
- Swap in **content‑addressed manifests** per item (see TODOs in `cas/manifest.py`).
- Build the **leaderboard** (FastAPI or Streamlit) reading `runs/<run_id>/metrics.json`.

Have fun! 🧪
