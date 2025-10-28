from __future__ import annotations
import os, sys, json, uuid, time
from typing import List
import typer
from rich import print
from vqa_studio.schemas import DatasetItem, GroundTruth, RunRecord
from vqa_studio.data.ingest import make_toy_dataset
from vqa_studio.models.caapi import run_batch
from vqa_studio.evals.metrics import exact_match

app = typer.Typer(help="VQA‑Studio CLI (starter)")

@app.command()
def ingest_toy(out: str = typer.Option("datasets/toy", help="Output directory")):
    """Create a tiny synthetic dataset (3 items)."""
    make_toy_dataset(out)
    print(f"[green]Wrote toy dataset to[/green] {out}")

def _load_jsonl(path: str) -> List[dict]:
    with open(path, "r") as f:
        return [json.loads(line) for line in f]

def _load_split(dataset: str, split: str) -> tuple[list[DatasetItem], dict]:
    items = [DatasetItem.model_validate(x) for x in _load_jsonl(os.path.join(dataset, f"items-{split}.jsonl"))]
    gt_rows = [GroundTruth.model_validate(x) for x in _load_jsonl(os.path.join(dataset, f"gt-{split}.jsonl"))]
    gt = {g.id: g for g in gt_rows}
    return items, gt

@app.command()
def run(dataset: str = typer.Option(..., help="Dataset folder"),
        split: str = typer.Option("test"),
        model: str = typer.Option("mock"),
        run_id: str = typer.Option(None, help="Optional run id")):
    """Run a predictor on a split and save predictions under runs/<run_id>."""
    items, _gt = _load_split(dataset, split)
    if model == "mock":
        from vqa_studio.models.adapters.mock import MockVQAPredictor
        predictor = MockVQAPredictor()
        model_name = "mock@0.0.1"
    else:
        print(f"[red]Unknown model adapter:[/red] {model}"); raise typer.Exit(1)

    preds = run_batch(predictor, items, model_name=model_name)

    rid = run_id or time.strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:6]
    outdir = os.path.join("runs", rid)
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "preds.jsonl"), "w") as f:
        for p in preds:
            f.write(p.model_dump_json() + "\n")
    # Save simple run meta
    meta = {"dataset": dataset, "split": split, "model": model_name, "created_at": time.time()}
    with open(os.path.join(outdir, "run.json"), "w") as f:
        json.dump(meta, f, indent=2, sort_keys=True)
    print(f"[green]Saved predictions to[/green] {outdir}")

@app.command()
def eval(run_id: str = typer.Option("last", help="Run id or 'last'")):
    """Evaluate a run (exact match) and write metrics.json."""
    # Resolve run directory
    runs = sorted([d for d in os.listdir("runs") if os.path.isdir(os.path.join("runs", d))])
    if not runs:
        print("[red]No runs found. Please run 'vqa-studio run' first.[/red]"); raise typer.Exit(1)
    rid = runs[-1] if run_id == "last" else run_id
    rdir = os.path.join("runs", rid)
    with open(os.path.join(rdir, "run.json"), "r") as f:
        meta = json.load(f)

    dataset = meta["dataset"]; split = meta["split"]
    items, gt = _load_split(dataset, split)

    preds = []
    with open(os.path.join(rdir, "preds.jsonl"), "r") as f:
        for line in f: preds.append(json.loads(line))

    # Compute EM
    correct = 0; total = 0
    per_item = []
    for it in items:
        p = next((x for x in preds if x["item_id"] == it.id), None)
        if p is None: continue
        score = exact_match(p["answer"], gt[it.id].answers)
        correct += score; total += 1
        per_item.append({"id": it.id, "pred": p["answer"], "refs": gt[it.id].answers, "em": score})

    acc = (correct/total) if total else 0.0
    metrics = {"accuracy_em": acc, "total": total, "correct": int(correct), "per_item": per_item}
    with open(os.path.join(rdir, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2)
    print(f"[bold]EM accuracy:[/bold] {acc:.3f} ({int(correct)}/{total})\n[dim]Run:[/dim] {rid}")

if __name__ == "__main__":
    app()
