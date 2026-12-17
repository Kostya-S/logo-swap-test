"""Crop each screenshot to the creative and paint over marked boxes.

boxes.json: {"a01": {"src": "a01.jpg", "crop": [x0,y0,x1,y1], "mask": [[x0,y0,x1,y1], ...]}}
Coordinates are pixels in the source image. Mark boxes by hand.
"""
import json
import statistics
import sys
from pathlib import Path

from PIL import Image, ImageDraw

RING = 3
LONG_SIDE = 600


def ring_colour(img, box, crop):
    x0, y0, x1, y1 = box
    cx0, cy0, cx1, cy1 = crop
    w, h = img.size
    px = img.load()
    pts = [
        px[x, y]
        for y in range(y0 - RING, y1 + RING)
        for x in range(x0 - RING, x1 + RING)
        if not (x0 <= x < x1 and y0 <= y < y1)
        and cx0 <= x < cx1 and cy0 <= y < cy1 and 0 <= x < w and 0 <= y < h
    ]
    if not pts:
        return (128, 128, 128)
    return tuple(int(statistics.median(p[i] for p in pts)) for i in range(3))


def main(boxes_path, src_dir, out_dir):
    boxes = json.loads(Path(boxes_path).read_text())
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for ad_id, spec in boxes.items():
        img = Image.open(Path(src_dir) / spec["src"]).convert("RGB")
        orig = img.copy()
        draw = ImageDraw.Draw(img)
        for box in spec.get("mask", []):
            draw.rectangle([box[0], box[1], box[2] - 1, box[3] - 1], fill=ring_colour(orig, box, spec["crop"]))
        img = img.crop(tuple(spec["crop"]))
        scale = LONG_SIDE / max(img.size)
        img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
        img.save(out / f"{ad_id}.png")
        print(ad_id, img.size)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: python mask_image.py boxes.json src_dir out_dir")
    main(*sys.argv[1:])
