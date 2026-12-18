# eBay crest line: Printify blueprints and providers (Reach, Dec 15, 2026)

For: Penny (prices), Bob (art specs), Mack (Dec 23 card). Plan: `docs/plans/ebay-crest-line-2026-12.md` (now 5 garments: polo, crewneck, quarter-zip, cap, hoodie; hoodie light colors only).
Method: Printify API, read-only (`tools/printify.py` catalog calls plus GET of our own shop products). Nothing was created or published. No browser was used.

## Evidence labels
- `verified`: from the Printify API today (Dec 15), or the `cost` field of our own live Printify products.
- `reported`: Printify catalog page "From" price as quoted in web-search snippets (cached, undated; "From" = cheapest variant and provider, usually S to XL; method sometimes unclear). Not checked against the live page.
- `unverified`: not found.

**The big gap: base cost by size is verified for only one option (Gildan 18000 DTG, Monster Digital).** The Printify API gives no base costs (LESSONS 2026-11-03). The public catalog page needs a browser (blocked for this job). A direct probe of Printify's site API was blocked by the permission system, so I didn't try it again. **How to fix it before Dec 23:** Bob creates the 5 picks as **unpublished drafts** in the eBay shop (30111742). That's allowed: drafts aren't public. Then `GET /shops/30111742/products/<id>.json` returns the exact `cost` of every size and color. Or the owner opens each catalog page in Chrome. Penny should treat every `reported` number below as a floor, not a final cost.

## Can Printify publish it to our eBay store?
- `verified` by our live eBay shop (Printify shop 30111742, sales channel `ebay`). It already carries products from **Monster Digital (29)** (blueprints 49, 706, 157, 6), **Fulfill Engine (217)** (blueprint 1644) and **Printify Choice (99)** (blueprints 282, 284). Those three providers publish to eBay.
- **Printful-through-Printify (410):** none of our products use it, so eBay publishing is `unverified`. Avoided as a pick.
- **Embroidered products on eBay:** we have none yet, so `unverified` for our store. I found no Printify page that excludes them. The Printify help page on eBay publishing errors returned 403. Its search snippet names only these blockers: selling limits, a first listing that must be made on eBay, a changed password and out-of-stock variants. Run a draft-and-publish test on one embroidered item first (owner yes needed).
- **eBay variation cap:** our live eBay listings have up to 24 enabled variants each and published fine (`verified`). Some blueprints have 200+ variants (Gildan 18000 on Printify Choice: 271). Enable only the chosen colors and sizes, aiming for 24 or fewer, until a bigger listing is proven.
- **Brand screen:** adidas, Under Armour and Champion blanks are excluded. A brand name on the garment or in the title adds trademark-keyword risk on eBay.

## Shipping and timing (all `verified`, API v2, US)
- Standard US transit is 2 to 5 days; Economy US is 4 to 8 days.
- The v1 `handling_time` shows 10 days for every option checked (production allowance).
- Printful (410) Standard shows 10 to 30 days for the US, probably a data quirk. Another reason to avoid it.
- Shipping prices below are **Standard** (first item / each additional). Economy is $0.40 to $2.40 cheaper on the first item.

---

## 1. Golf polo: left-chest crest, embroidery
| Option | Blueprint / provider | Method (left chest) | Colors | Sizes | US std ship | Base cost |
|---|---|---|---|---|---|---|
| **PICK** | Port Authority K500 Silk Touch Polo (1730) / Printify Choice (99) | Embroidery, `front_left_chest` 1200×1200 px | 7: Black, Cool Grey, Navy, Red, Steel Grey, Stone, White | S–5XL | $4.95 / $2.40 | From EUR 19.64 `reported` (USD not found). Printful sells the same blank at $19.99 with embroidery on its own site (`reported`, not Printify) |
| Fallback | Gildan 64800 Pique Polo (1750) / Printify Choice (99) | Embroidery, `front_left_chest` 1200×1200 | 4: Black, Navy, Sport Grey, White | S–4XL | $4.95 / $2.40 | From $19.89 `reported` ($17.91 with Premium) |
| Also seen | JERZEES 443M (1402) / 99 or SwiftPOD 39 | DTG left chest only | 6 | S–3XL | $4.95 / $2.40 | `unverified` |
| Also seen | Sport-Tek ST740 UV Micropique (1984) / Fulfill Engine 217 | Embroidery or DTF | 9 | XS–4XL | $5.39 / $2.19 | `unverified` |

Why the K500: it is the classic golf-club polo fabric. It offers 3 light colors (White, Stone, Cool Grey), so dark crests stay visible. The polo is light, so shipping is $4.95, not $8.79.

## 2. Crewneck sweatshirt: left-chest crest
| Option | Blueprint / provider | Method | Colors | US std ship | Base cost |
|---|---|---|---|---|---|
| **PICK** | Gildan 18000 (49) / Monster Digital (29) | DTG (front placement scaled to left chest) + DTF neck label | 20 (light: Ash, Sand, Sport Grey, White, Light Blue, Light Pink) | $8.79 / $2.09 | **`verified`** (our live Etsy product, front + neck label): **S–XL $19.45, 2XL $22.35, 3XL $23.79**. Front + back + neck = $26.69 / $29.58 / $31.03 |
| Fallback (embroidered look) | Gildan 18000 (49) / Fulfill Engine (217) | Embroidery `front_left_chest` 1200×1200 | 27 | $10.39 / $2.49 | `unverified`. The catalog page "From $17.87 / $12.70 Premium" is `reported` and probably the DTG price |

Notes:
- Already selling on our eBay store through Monster Digital, so this is the lowest-risk garment.
- Bob: the crest goes in the `front` area (3319×3761 px), placed small and high on the left. Monster Digital has no separate left-chest area.
- Printify Choice (99) has no embroidery on this blueprint.

## 3. Quarter-zip pullover: left-chest crest
| Option | Blueprint / provider | Method | Colors | Sizes | US std ship | Base cost |
|---|---|---|---|---|---|---|
| **PICK** | Sport-Tek ST357 (1106) / Printify Choice (99) | DTF, `front` 1200×1200 (a left-chest-size area) | 8: Atomic Blue, Black, Grey Concrete, Iron Grey, True Navy, True Red, True Royal, White | XS–4XL | $4.95 / $2.40 | From EUR 20.85 `reported` (USD not found). Printful's own price for the same blank is $23.74 (`reported`, not Printify) |
| Fallback | Independent Trading SS4600QZ (2397) / Printify Choice (99) | DTF `left_chest` 1200×1050 | 8: Alpine Green, Asphalt, Black, Bone, Brown, Cement, Classic Navy, Grey Heather | S–3XL | $8.79 / $2.09 | From EUR 24.40 `reported` |
| Premium (embroidered) | Sport-Tek ST850 (2023) / Fulfill Engine (217) | Embroidery `front_left_chest` | 11 | XS–4XL | $10.39 / $2.49 | From $41.51 `reported`, so about $52 landed. Too costly for the 20% margin target at a normal eBay price |

**No affordable embroidered quarter-zip exists** on an eBay-proven provider. ST357 is a light, golf-style performance pullover and ships for $4.95. SS4600QZ is a fleece with warmer colors (Bone, Cement), but shipping costs $3.84 more.

## 4. Golf cap: front crest, embroidery
| Option | Blueprint / provider | Method | Colors | US std ship | Base cost |
|---|---|---|---|---|---|
| **PICK** | Yupoong 6245CM Classic Dad Cap (1447) / Printify Choice (99) | Embroidery `front` 1200×675 px | 11: Black, Cranberry, Dark Grey, Green Camo, Khaki, Light Blue, Navy, Pink, Spruce, Stone, White | $5.09 / $2.19 | From $21.36 `reported` ($15.79 with Premium) |
| Same cap, other provider | 1447 / Fulfill Engine (217) | Embroidery `front` | 10 (no Cranberry) | $4.99 / $2.19 | `unverified` |
| Fallback | OTTO 104-1018 Distressed Dad Hat (1729) / Printify Choice (99) | Embroidery `front` 1650×600 | 4: Black, Charcoal Grey, Dark Navy, Khaki | $5.09 / $2.19 | From $18.28 `reported` ($16.69 Premium). Blank made in China (`reported`) |

One size; light colors: Stone, Khaki, White. Embroidery suits simple shapes, so Bob's crests need few colors and no fine lines (Printify's guidance, `reported`).

## 5. Hoodie (added Dec 15): left-chest crest, light colors only
| Option | Blueprint / provider | Method | Light colors offered | US std ship | Base cost |
|---|---|---|---|---|---|
| **PICK** | Gildan 18500 (77) / Monster Digital (29) | DTG `front` (crest small, left chest) | Ash, Sand, Sport Grey, White (also Light Blue, Light Pink) | $8.79 / $2.09 | `unverified`. Catalog "From $21.58 / $15.89 Premium" `reported`; Printify's hoodie page says $23.20 `reported` |
| Fallback (embroidered) | Gildan 18500 (77) / Fulfill Engine (217) | Embroidery `front_left_chest` | Sand, Sport Grey, White (also Light Blue, Light Pink). **No Ash** | $10.39 / $2.49 | `unverified` |
| Widest light range | Gildan 18500 (77) / Printify Choice (99) | DTG only | Ash, Sand, Sport Grey, White, Light Blue, Light Pink, Mint Green, Azalea | $8.79 / $2.09 | `unverified` |
| Not recommended | Comfort Colors 1567 (1298) / Monster Digital 29 or SwiftPOD 39 | DTG only | Grey, White (no cream or sand) | $8.79 / $2.09 | `unverified` |

**About "cream": none of the eBay-proven hoodie options offers cream or ivory.** The closest is **Sand**, available on every 18500 provider. Use Sand, Ash or Sport Grey, and White. Monster Digital matches the crewneck pick, so both sweatshirts come from the same provider and the colors match.

---

## Summary for Penny (planning cost = base + US Standard first-item shipping)
| Garment | Pick | Base (S–XL) | Ship | Landed (planning) | Label |
|---|---|---|---|---|---|
| Polo | K500 / Choice (99), embroidery | about $20 (EUR 19.64 Printify; Printful's own $19.99) | $4.95 | about $25 | reported, USD not found |
| Crewneck | Gildan 18000 / Monster Digital (29), DTG | $19.45 (2XL $22.35, 3XL $23.79) | $8.79 | **$28.24** | **verified** |
| Quarter-zip | Sport-Tek ST357 / Choice (99), DTF | about $21 (EUR 20.85 Printify) | $4.95 | about $26 | reported, USD not found |
| Cap | Yupoong 6245CM / Choice (99), embroidery | $21.36 | $5.09 | $26.45 | reported |
| Hoodie | Gildan 18500 / Monster Digital (29), DTG | $21.58 to $23.20 | $8.79 | $30.37 to $31.99 | reported |

- 2XL and up cost more. On the crewneck the step is +$2.90 (2XL) and +$4.34 (3XL), `verified`. Assume similar steps on the others until the drafts show them.
- Whether the Printify account is on Premium is `unverified`. Our verified crewneck cost is above the `reported` non-Premium "From", which suggests it is not on Premium (an inference).

## What Shout and Hawk would challenge
- **Weakest assumption:** that embroidered products publish to eBay through Printify. Our store has none yet. Proof I'm wrong: the first embroidered draft fails to publish, or eBay rejects it. Then the polo and cap fall back to DTG (JERZEES 443M left chest) and the crest look gets weaker.
- **Mixed decoration:** the polo and cap are embroidered; the crewneck, hoodie and quarter-zip are printed (DTG or DTF). Buyers who compare across the line may notice. Hawk may flag "embroidered" wording; Penny must name the method per listing.
- **Cost risk:** four of the five base costs are `reported` "From" prices, not our real costs. If the drafts come back $3 to $5 higher, the prices on the Dec 23 card move.

## What I'm not sure about
- USD base costs for the K500 and ST357, and every size step except the crewneck's.
- Whether Printful (410) and embroidery work in our eBay channel. Not tested.
- Whether the eBay integration uses Standard or Economy shipping rates. I priced Standard, the safer case.
- Production days: the API gives one 10-day handling value for all options. Real per-provider production times (shown on the catalog page) were not visible without a browser.

## Sources
- Printify API v1/v2 (read-only): catalog blueprints, `print_providers`, `variants` (colors, sizes, placeholders with `decoration_method`), v1 and v2 `shipping`. Our shops' products (`cost` field). Pulled Dec 15, 2026.
- [Printify K500 embroidery page](https://printify.com/app/products/1730/port-authority/unisex-polo-shirt-embroidery), [Printful K500](https://www.printful.com/custom/mens/embroidered-shirts/premium-polo-shirt-port-authority)
- [Printify Gildan 64800 embroidery](https://printify.com/app/products/1750/gildan/unisex-pique-polo-shirt-embroidery)
- [Printify Gildan 18000](https://printify.com/app/products/49/gildan/unisex-heavy-blendtm-crewneck-sweatshirt)
- [Printify Gildan 18500](https://printify.com/app/products/77/gildan/unisex-heavy-blendtm-hooded-sweatshirt), [Printify custom embroidered hoodies](https://printify.com/custom-embroidered-hoodies/), [Printify embroidery cost blog](https://printify.com/blog/how-much-does-embroidery-cost)
- [Printify Sport-Tek ST357](https://printify.com/app/products/1106/sport-tek/unisex-quarter-zip-pullover), [Printful ST357](https://www.printful.com/custom/product/903), [Printify SS4600QZ](https://printify.com/app/products/2397/independent-trading-company/unisex-midweight-quarter-zip-pullover), [Printify ST850](https://printify.com/app/products/2023/sport-tek/men-s-sport-wick-stretch-quarter-zip-pullover-embroidery)
- [Printify Yupoong 6245CM](https://printify.com/app/products/1447/yupoong/classic-dad-cap), [Printify OTTO 104-1018](https://printify.com/app/products/1729/otto-cap/distressed-dad-hat-embroidery)
- [Printify help: why can't I publish to eBay US](https://help.printify.com/hc/en-us/articles/4483625269393) (403 on fetch; search snippet only), [Printify eBay selling limits](https://help.printify.com/hc/en-us/articles/4483608584593-What-are-eBay-selling-limits-and-how-can-I-increase-them)
