# Logo swap test

A blind test of brand distinctiveness, run by an AI judge.

Take live ads from one category. Remove every brand and product name. Ask a model that has never seen the answer key to name the brand. Count how often it is right, and how sure it is.

If the model still finds the brand, the creative carries its own signature. If it cannot, the ad could belong to anyone in the category.

## Why

Most creative reviews ask "is it good?". This asks a harder question: "would anyone know it was yours?". It is cheap, repeatable and works in any category with public ad libraries.

## Method

1. **Pick a category.** 5 to 8 brands that compete for the same buyer.
2. **Collect ads by hand.** 6 or more active ads per brand from public ad libraries (Meta Ad Library, Google Ads Transparency Center). Browse at human pace. Do not scrape. Record the ad ID, the primary text and a screenshot for your own reference.
3. **Mask.** Follow [prompts/masking_rules.md](prompts/masking_rules.md). Brand becomes `[BRAND]`, product and model names become `[MODEL]`. Images: crop to the creative, paint over logos and any on image text that names the brand.
4. **Shuffle.** Give each ad a neutral ID. The judge never sees the order or the answer key.
5. **Judge.** Run [judge.py](judge.py) twice:
   * Copy test: masked text plus a neutral description of the visual.
   * Image test: masked images only, no text.
6. **Score.** Run [score.py](score.py). An ad counts as **recognised** when the guess is correct at 60% confidence or higher. Correct but unsure guesses are reported, not counted.
7. **Compare the two runs.** A brand found from copy but not from images lives in its words. The reverse means it lives in its product or visual style. See [examples/cars.md](examples/cars.md).
8. **Read the cues.** The judge names the cue it used for each ad. Group by brand to see what actually carries the brand: a line, a colour, a price device, a product shape.

## Run it

```bash
pip install anthropic pillow
ant auth login            # or set ANTHROPIC_API_KEY

# 1. mask images (optional, image test only)
python mask_image.py sample/boxes.json sample/shots sample/masked

# 2. judge
python judge.py --mode copy  --ads sample/ads.csv --brands "Brand A,Brand B,Brand C" > out/guesses_copy.json
python judge.py --mode image --ads sample/ads.csv --images sample/masked --brands "Brand A,Brand B,Brand C" > out/guesses_image.json

# 3. score
python score.py sample/answer_key.csv out/guesses_copy.json
```

`--brands` is optional. Without it the judge names brands from its own knowledge, which is the harder test. With it, the test is a closed set, which is fairer when brands are small or local.

## Files

| Path | What |
|---|---|
| `prompts/masking_rules.md` | What to remove from text and images |
| `prompts/judge_copy.md` | Judge prompt for the copy test |
| `prompts/judge_image.md` | Judge prompt for the image test |
| `judge.py` | Sends masked ads to Claude, returns a JSON array of guesses |
| `mask_image.py` | Crops and paints over logo boxes you mark by hand |
| `score.py` | Per brand table: correct, recognised, top cue |
| `template/visual.html` | 1080x1350 results card, render with headless Chrome |
| `sample/` | Format examples with invented ads |
| `examples/cars.md` | Copy versus image, brands anonymised |
| `examples/mattress.md` | Copy only, brands anonymised |

## Input format

`ads.csv`

| column | example |
|---|---|
| `ad_id` | `a01` (neutral, shuffled) |
| `copy` | masked primary text |
| `visual` | neutral description of the image, masked |
| `image` | file name in the masked images folder |

`answer_key.csv`: `ad_id,brand,aliases,library_id`. Keep it away from the judge.

## Rules

* Collect by hand, at human pace. Many ad libraries forbid automated collection in their terms. This repo has no scraper and never will.
* Do not republish other brands' ads. Share results, cues and your own artwork.
* One model and one run is a signal, not proof. Rerun with a second model, or shuffle and run again, before you draw conclusions.
* The judge knows public brands from its training. A strong score can mean distinctive creative, or simply a famous brand. Read the cues, not only the score.
* Masking leaks. Product names, slogans, prices and URLs can give the brand away. Check every masked ad before the run.

## Results so far

| Category | Ads | Brands | Copy test, recognised | Image test, recognised |
|---|---|---|---|---|
| Cars (AU) | 48 | 8 | 32/48 (45 correct) | 17/48 (32 correct) |
| Mattress in a box (AU) | 36 | 5 | 23/36 (30 correct) | not run |

Brand names are left out on purpose. The point is the method.

## Licence

MIT
