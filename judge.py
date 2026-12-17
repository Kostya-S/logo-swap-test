"""Blind brand judge. Sends masked ads to Claude and prints a JSON array of guesses."""
import argparse
import base64
import csv
import json
import mimetypes
import sys
from pathlib import Path

import anthropic

MODEL = "claude-opus-5-5"
HERE = Path(__file__).parent


def load_ads(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def brand_line(brands):
    if not brands:
        return ""
    return "\nThe brand is one of: " + ", ".join(brands) + ".\n"


def copy_content(ads, args):
    lines = []
    for i, ad in enumerate(ads, 1):
        lines.append(f"{ad['ad_id']}. COPY: {ad['copy']}")
        if ad.get("visual"):
            lines.append(f"   VISUAL: {ad['visual']}")
    prompt = (HERE / "prompts/judge_copy.md").read_text().format(
        category=args.category, market=args.market, n=len(ads),
        brand_list=brand_line(args.brands), ads="\n".join(lines),
    )
    return [{"type": "text", "text": prompt}]


def image_content(ads, args):
    prompt = (HERE / "prompts/judge_image.md").read_text().format(
        category=args.category, market=args.market, brand_list=brand_line(args.brands),
    )
    content = [{"type": "text", "text": prompt}]
    for ad in ads:
        path = Path(args.images) / ad["image"]
        media = mimetypes.guess_type(path)[0] or "image/png"
        data = base64.standard_b64encode(path.read_bytes()).decode()
        content.append({"type": "text", "text": f"id: {ad['ad_id']}"})
        content.append({"type": "image", "source": {"type": "base64", "media_type": media, "data": data}})
    return content


def parse_array(text):
    start, end = text.find("["), text.rfind("]")
    if start < 0 or end < start:
        raise ValueError("no JSON array in response")
    return json.loads(text[start:end + 1])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["copy", "image"], required=True)
    p.add_argument("--ads", required=True)
    p.add_argument("--images", default="masked")
    p.add_argument("--category", default="advertising")
    p.add_argument("--market", default="Australia")
    p.add_argument("--brands", type=lambda s: [b.strip() for b in s.split(",") if b.strip()], default=[])
    p.add_argument("--batch", type=int, default=12, help="images per request in image mode")
    args = p.parse_args()

    ads = load_ads(args.ads)
    client = anthropic.Anthropic()
    batches = [ads] if args.mode == "copy" else [ads[i:i + args.batch] for i in range(0, len(ads), args.batch)]
    build = copy_content if args.mode == "copy" else image_content

    guesses = []
    for batch in batches:
        with client.beta.messages.stream(
            model=MODEL,
            max_tokens=32000,
            output_config={"effort": "high"},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            messages=[{"role": "user", "content": build(batch, args)}],
        ) as stream:
            msg = stream.get_final_message()
        if msg.stop_reason == "refusal":
            sys.exit(f"refused: {msg.stop_details}")
        text = "".join(b.text for b in msg.content if b.type == "text")
        guesses.extend(parse_array(text))

    json.dump(guesses, sys.stdout, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
