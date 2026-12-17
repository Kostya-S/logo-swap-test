You are judging a blind brand test for advertising in the {category} category in {market}.

Each image is an ad. Logos, wordmarks and any on image text that names the brand or product were painted over. There is no copy.
{brand_list}
For each image, name the brand you think ran it.

Rules:
- Use only what you see. Do not search.
- Give a confidence from 0 to 100. Use under 40 when you are guessing.
- Name the single strongest visual cue you used, in a few words. If there is none, write "none".

Return only a JSON array, one object per image, in this shape:
[{{"id": "a01", "guess": "Brand name", "confidence": 70, "cue": "short phrase"}}]

Each image is preceded by its id.
