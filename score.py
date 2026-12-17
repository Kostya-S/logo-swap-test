"""Score judge guesses against the answer key."""
import argparse
import csv
import json
from collections import Counter, defaultdict


def is_match(guess, brand, aliases):
    g = guess.lower()
    return any(name.lower() in g for name in [brand, *aliases] if name)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("answer_key")
    p.add_argument("guesses")
    p.add_argument("--threshold", type=int, default=60)
    p.add_argument("--out", help="write per ad results to this JSON file")
    args = p.parse_args()

    with open(args.answer_key, newline="", encoding="utf-8") as f:
        key = {r["ad_id"]: r for r in csv.DictReader(f)}
    guesses = {str(g["id"]): g for g in json.load(open(args.guesses, encoding="utf-8"))}

    rows, stats, cues = [], defaultdict(Counter), defaultdict(Counter)
    for ad_id, k in key.items():
        g = guesses.get(ad_id, {"guess": "", "confidence": 0, "cue": "missing"})
        aliases = [a.strip() for a in k.get("aliases", "").split("|")]
        correct = is_match(g["guess"], k["brand"], aliases)
        recognised = correct and int(g["confidence"]) >= args.threshold
        s = stats[k["brand"]]
        s["ads"] += 1
        s["correct"] += correct
        s["recognised"] += recognised
        if recognised and g.get("cue", "none").lower() != "none":
            cues[k["brand"]][g["cue"]] += 1
        rows.append({**k, **g, "correct": correct, "recognised": recognised})

    print(f"{'Brand':<20}{'Ads':>5}{'Correct':>9}{'Recognised':>12}  Top cue")
    for brand, s in sorted(stats.items(), key=lambda x: -x[1]["recognised"] / x[1]["ads"]):
        top = cues[brand].most_common(1)
        print(f"{brand:<20}{s['ads']:>5}{s['correct']:>9}{s['recognised']:>12}  {top[0][0] if top else 'none'}")
    total = Counter()
    for s in stats.values():
        total.update(s)
    print(f"{'Total':<20}{total['ads']:>5}{total['correct']:>9}{total['recognised']:>12}")

    if args.out:
        json.dump(rows, open(args.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
