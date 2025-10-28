from __future__ import annotations
import os, json, random
from typing import List
from PIL import Image, ImageDraw
from vqa_studio.schemas import DatasetItem, GroundTruth
from vqa_studio.utils.io import save_image

def make_toy_dataset(out_dir: str, seed: int = 0) -> None:
    random.seed(seed)
    os.makedirs(out_dir, exist_ok=True)
    img_dir = os.path.join(out_dir, "images")
    os.makedirs(img_dir, exist_ok=True)

    # 3 synthetic images with simple colored rectangles and digits
    items: List[DatasetItem] = []
    gts: List[GroundTruth] = []

    colors = [(220,70,70), (70,180,90), (80,120,220)]
    numbers = ["three", "one", "two"]
    prompts = [
        "How many red squares are in the image?",
        "How many green squares are in the image?",
        "How many blue squares are in the image?",
    ]

    for i in range(3):
        w, h = 320, 240
        img = Image.new("RGB", (w, h), (245,245,245))
        draw = ImageDraw.Draw(img)
        # draw i+1 squares of a specific color per image
        for k in range(i+1):
            x0 = 20 + k*30
            y0 = 40 + k*20
            x1 = x0 + 40
            y1 = y0 + 40
            draw.rectangle([x0,y0,x1,y1], fill=colors[i])
        img_path = os.path.join(img_dir, f"toy_{i}.png")
        save_image(img, img_path)

        q = prompts[i]
        ans_word = ["one","two","three"][i]  # ground truth
        item = DatasetItem(id=f"toy-{i}", image_uri=img_path, question=q, split="test")
        gt = GroundTruth(id=item.id, answers=[ans_word])

        items.append(item)
        gts.append(gt)

    # write normalized JSON lines for simplicity (Parquet later)
    with open(os.path.join(out_dir, "items-test.jsonl"), "w") as f:
        for it in items: f.write(it.model_dump_json() + "\n")
    with open(os.path.join(out_dir, "gt-test.jsonl"), "w") as f:
        for gt in gts: f.write(gt.model_dump_json() + "\n")
