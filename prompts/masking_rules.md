# Masking rules

## Text

Replace, do not delete. Keep sentence shape so tone and rhythm survive.

| Remove | Replace with |
|---|---|
| Brand name, any spelling, any case | `[BRAND]` |
| Product, range and model names | `[MODEL]` |
| Handles, hashtags with the brand | `[BRAND]` |
| URLs and domains | `[URL]` |
| Named people tied to the brand (founders, ambassadors) | `[PERSON]` |

Keep: prices, offers, claims, slogans without the name, emoji, punctuation. These are the creative. If a slogan contains the brand name, mask only the name.

Check every ad by eye after the automatic pass. Leaks seen so far: model names in capitals inside offers ("WIN A ..."), names inside compound words, names in hashtags.

## Visual description (copy test)

Describe what a viewer sees in one or two plain sentences: format, subject, colours, layout, any on image headline with names masked. Do not describe logos. Do not interpret ("premium", "sporty"). Write it before you look at the answer key.

## Images (image test)

1. Crop to the creative. Remove platform chrome, page name, profile picture and the caption.
2. Mark a box over every logo, badge, wordmark and any on image text that names the brand or model.
3. Fill each box with the median colour of a thin ring around it (see `mask_image.py`). This hides the mark without leaving an obvious black bar.
4. Keep the product itself. A car grille or a mattress fabric is part of the creative. Note it as a known limit when the product shape is iconic.
5. Resize so the longer side is 600 px. Same size for every ad.
