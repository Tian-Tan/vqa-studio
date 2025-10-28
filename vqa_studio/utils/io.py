from __future__ import annotations
from PIL import Image, ImageDraw, ImageFont
from typing import Union
import io, os
import fsspec

def open_uri(uri: str) -> io.BytesIO:
    with fsspec.open(uri, "rb") as f:
        return io.BytesIO(f.read())

def load_image(uri: str) -> Image.Image:
    bio = open_uri(uri)
    return Image.open(bio).convert("RGB")

def save_image(img: Image.Image, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
