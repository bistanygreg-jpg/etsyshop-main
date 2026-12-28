# eBay crest line, round 2 (Bob, Dec 18, 2026)

Redo after the owner rejected round 1 ("those crests are SHIT"). Round 1 files in the parent folder are untouched.

**Sheet:** `crest-v2-sheet.png`: for each mark, a large stitched close-up, a polo chest and a crewneck/hoodie crop at true scale, and navy (cream thread) and khaki caps. Then the pairs, the clashes and the 2 culled drafts.
**True-size proof:** `crest-v2-true-size-letter.pdf` / `.png`. Print at 100% to see the real stitch size. Internal only, not for buyers.

## Honest scores (1 to 10: silhouette / elegance / embroidery-ready / premium)
| Mark | Scores | Avg | Bar (8+) |
|---|---|---|---|
| Pointer on Point | 9 / 8 / 9 / 8 | 8.5 | meets |
| Ring-neck Pheasant | 8 / 8 / 8 / 8 | 8.0 | meets |
| Marsh Heron | 8 / 8 / 8 / 8 | 8.0 | meets |
| Rising Trout | 8 / 7 / 9 / 7 | 7.75 | below: fins still a bit crude |
| Highland Stag (+ laurel heritage) | 8 / 7 / 8 / 7 | 7.5 | below: head reads slightly doe-like |
| Running Fox | 7 / 7 / 8 / 7 | 7.25 | below: legs too noodly |
| Oak & Acorn (cut) | 6 / 6 / 7 / 6 | 6.25 | cut |
| Barn Swallow (cut) | 5 / 6 / 8 / 5 | 6.0 | cut |

## Sets
- Go together: **River** (Heron + Trout: navy/slate on white). **Field** (Pointer + Pheasant: forest on stone/sand).
- Clash: **Fox + Heron** (warm rust vs cool navy). **Stag-laurel + Trout** (formal heritage vs sporty).

## Spec
- 1 thread colour each (stag heritage version: 2, forest + gold). Cream-on-navy version for caps.
- Chest: 2.09 to 2.25 in wide (stag 1.74 x 2.50 in, tall mark). Cap: up to 2.40 in wide, 2.2 in tall max.
- Smallest cut-outs are 22 units in the 1000-unit drawing, which is 1.2 to 1.6 mm at chest size. Legs are 24 units or more (1.3 mm or more). Tips taper to a point, which suits satin stitch. The stag-laurel mouth cut is about 0.9 mm at 2.25 in: the digitizer may close it.
- Files per mark: `<mark>.svg` and `<mark>_cream.svg` (vector masters), plus `<mark>[_cream]_chest|cap_<w>in_300dpi.png` (transparent, at stitch size). Stag also has `stag_heritage*`.
- Source: `tools/shirts/crest_marks_v2.py` (the drawings, hand-placed bezier paths), `tools/shirts/crestgeo.py` (curve helpers) and `tools/shirts/crests_v2.py` (build). Run `.venv/bin/python tools/shirts/crests_v2.py`.

## Not done / not tested
- The mockups are renders (simulated satin stitch and fabric), not Printify mockups or a sew-out. Fetching the cost-check drafts' Printify mockup images was skipped: it would have meant downloading files without the owner's OK, and they show the round-1 heron.
- No digitized file was made. Cut-outs are SVG masks: the digitizer should treat them as holes.
- Originality: all art was drawn from scratch in code, with no AI image tools, so no AI-art disclosure is needed for the art itself. No brand, club, course or league marks. QA: 0 FAIL.
