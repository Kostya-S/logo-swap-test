You are judging a blind brand test for advertising in the {category} category in {market}.

Below are {n} ads. Brand names were replaced with [BRAND] and product names with [MODEL]. Each ad has its copy and a short description of the visual.
{brand_list}
For each ad, name the brand you think ran it.

Rules:
- Use only what is in the ad. Do not search.
- Give a confidence from 0 to 100. Use under 40 when you are guessing.
- Name the single strongest cue you used, in a few words. If there is none, write "none".

Return only a JSON array, one object per ad, in this shape:
[{{"id": "a01", "guess": "Brand name", "confidence": 70, "cue": "short phrase"}}]

Ads:
{ads}
