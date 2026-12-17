# Worked example: cars, Australia, copy versus image

* 48 active Meta ads, 8 brands, 6 ads per brand, national brand pages, collected by hand on 17/12/2026.
* Two runs on the same ads:
  * **Copy test:** masked text plus a neutral description of the visual.
  * **Image test:** masked image only. Cropped to the creative, logos and on image names painted over, no text.
* Open set: the judge was not given the list of brands.
* One model, one run. Brand names are left out on purpose.

| Brand | Copy: correct | Copy: recognised | Image: correct | Image: recognised |
|---|---|---|---|---|
| Brand A | 6 | 6 | 5 | 4 |
| Brand B | 6 | 6 | 5 | 3 |
| Brand C | 5 | 5 | 4 | 0 |
| Brand D | 6 | 4 | 4 | 2 |
| Brand E | 6 | 4 | 3 | 0 |
| Brand F | 5 | 3 | 4 | 3 |
| Brand G | 6 | 0 | 2 | 1 |
| Brand H | 5 | 0 | 5 | 4 |
| **Total** | **45** | **32** | **32** | **17** |

Recognised: correct at 60% confidence or more.

## What it shows

* **Words and pictures carry different brands.** Brand H was never recognised from copy, but scored 4 of 6 from images alone, on car design. Brands C and E were strong in copy and dropped to zero in images.
* **Copy cues were devices:** a line owned for years, one offer template, an anniversary on every ad, a short slogan.
* **Image cues were mostly the product:** a body shape, a light signature, a paint colour. Few brands owned a visual style beyond the car itself.
* **Only Brand A scored high in both.**

## Limits

* Product shape is hard to mask. In this category the image test partly measures car design, not advertising.
* Well known brands have an advantage, because the judge has seen more of them.
* Rerun with a second model before drawing firm conclusions.
