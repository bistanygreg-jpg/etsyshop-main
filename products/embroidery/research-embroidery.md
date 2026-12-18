# Stitched golf line, step 1: embroidered blanks and providers (Reach, Dec 18, 2026; due Dec 20)

For: Bob (art specs, mockups), Penny (prices), Mack (Printify editor check and the Dec 23 card).
Scope (owner, Dec 18): 16 embroidered products for eBay through Printify's eBay store (shop 30111742). The garments are a golf polo, a crewneck sweatshirt, a quarter-zip and a golf cap, each in 4 crests. No samples will be ordered, so provider reviews count heavily. Nothing published, ordered or spent.

## Evidence labels
- `verified`: read today from the Printify API. Base costs come from the `cost` field of our own unpublished drafts. US shipping and decoration method come from the catalog endpoints.
- `reported`: a Printify guide or third-party page, as fetched or seen in a search snippet on Dec 18.
- `unverified`: not found or not testable without a browser or a publish.

## What changed since Dec 15
- **The crewneck and quarter-zip picks from Dec 15 were not embroidered** (Gildan 18000 on Monster Digital is DTG; Sport-Tek ST357 is DTF only on both providers, `verified`). Both are replaced below with real embroidery blanks.
- **I made 13 new UNPUBLISHED cost-check drafts** in shop 30111742 (list at the end). They use Bob's v2 Marsh Heron at true stitch size: chest 2.09 in wide, cap 1.82 in wide. Every draft was read back with `external` empty, so none is published. Script: `tools/shirts/embroidery_cost_drafts.py`. Raw data: `cost-check/embroidery-drafts.json`, `cost-check/embroidery-costs.json`.
- **I scanned the full catalog** for every polo, crewneck, quarter-zip/pullover and cap blueprint and its providers, keeping only placements with `decoration_method = embroidery`. That gave 88 blueprint/provider pairs. Some calls hit the rate limit (429), and I re-ran the ones that failed. Pullovers named something other than "quarter-zip", "1/4-zip" or "pullover" may have been missed.
- **Provider ratings and review counts are still `unverified`.** They only show on Printify's catalog page, which is JavaScript-rendered: a plain fetch returned "Loading…" and Chrome was off-limits for this job. Mack's editor check has to fill this column (see the checklist at the end) **before the Dec 23 card**.

## The picks (2 per garment)
Base cost = the provider's charge for the blank plus embroidery of one left-chest or cap-front crest (it includes the embroidery fee; there is no separate line). Ship = US Standard, first item / each additional (`verified`, API v2, Dec 18). Indicative price floor = (base + ship + $0.40) ÷ 0.614. That keeps 20% profit after an assumed 13.6% eBay fee and the 5% promoted-listing fee. **Penny owns the real prices and must check today's eBay clothing fee.**

| Garment | Rank | Blank (blueprint) / provider (id), location | Method and area | Base cost by size (`verified`) | US Std ship | Landed S–XL | Floor price S–XL | Colours (light first) | Draft id | eBay-publishable |
|---|---|---|---|---|---|---|---|---|---|---|
| **Polo** | 1 | Port Authority K500 Silk Touch (1730) / Printify Choice (99), Miami FL | Embroidery `front_left_chest`, 1200×1200 px = 4×4 in | S–XL $23.02 · 2XL $24.88 · 3XL $26.75 · 4XL $28.61 · 5XL $30.49 | $4.95 / $2.40 | $27.97 | ~$46.21 | 7: White, Stone, Cool Grey, Steel Grey, Navy, Red, Black | 6b220e2e4af1ac89d60d4390 (Dec 15) | Provider yes (our 4 golf prints, live). Embroidery: `unverified` |
| Polo | 2 | Gildan 64800 Pique (1750) / Printify Choice (99) | Embroidery `front_left_chest`, 4×4 in | S–XL $19.89 · 2XL $21.75 · 3XL $23.63 · 4XL $25.50 | $4.95 / $2.40 | $24.84 | ~$41.11 | 4: White, Sport Grey, Navy, Black | 6b258850c6d0c379c204bc58 | Provider yes. Embroidery `unverified` |
| **Crewneck** | 1 | Gildan 18000 (49) / Fulfill Engine (217), Monroe NC | Embroidery `front_left_chest`, 4×4 in (also `front_center_chest`) | S–XL $21.96 (L Ash $21.30, a duplicate variant) · 2XL $26.13 · 3XL $28.63 · 4XL–5XL $31.25 | $10.39 / $2.49 | $32.35 | ~$53.34 | 27+ (27 in the catalog list, more on the draft): Sand, Ash, Sport Grey, White, Light Blue, Light Pink, Navy, Forest Green, Maroon… | 6b25885f2d1e54fca70f9940 | Provider yes (Big Sister sweatshirt, live). Embroidery `unverified` |
| Crewneck | 2 | Lane Seven LS11004 Nantucket (1687) / Printify Choice (99) | Embroidery `front_left_chest`, 4×4 in | XS–XL $27.37 · 2XL $28.92 · 3XL $30.47 | $8.79 / $2.09 | $36.16 | ~$59.54 | 4: Salt and Pepper, Navy Blue, Terra Brown, Ice Purple (no white, sand or cream) | 6b25889d31bc5233ce0bcc96 | Provider yes. Embroidery `unverified` |
| **Quarter-zip** | 1 | Sport-Tek ST407 PosiCharge Tri-Blend Wicking 1/4-Zip (2017) / Fulfill Engine (217) | Embroidery `front_left_chest`, 1200×1050 px = 4×3.5 in | XS–XL $27.42 (Black Triad $29.24) · 2XL $29.06 · 3XL $32.35 · 4XL $34.00 | $10.39 / $2.49 | $37.81 | ~$62.23 | 6 heathers: Light Grey, Dark Grey, Pond Blue, True Navy, True Royal, Black Triad | 6b258867b0cb4b41a206971d | Provider yes. Embroidery `unverified` |
| Quarter-zip | 2 (premium) | Sport-Tek ST850 Sport-Wick Stretch 1/4-Zip (2023) / Fulfill Engine (217) | Embroidery `front_left_chest`, 4×3.5 in | XS–XL $41.51 · 2XL $43.16 · 3XL $46.45 · 4XL $48.09 | $10.39 / $2.49 | $51.90 | ~$85.18 | 11: White, Charcoal Grey (+Heather), True Navy (+Heather), Forest Green, Maroon, True Red, True Royal (+Heather), Black | 6b258865c6d0c379c204bc76 | Provider yes. Embroidery `unverified` |
| **Cap** | 1 | Yupoong 6245CM Classic Dad Cap (1447) / Printify Choice (99) | Embroidery `front`, 1200×675 px = 4×2.25 in (side and back areas 600×300 also offered) | One size $21.36 | $5.09 / $2.19 | $26.45 | ~$43.73 | 11: Stone, Khaki, White, Light Blue, Navy, Spruce, Cranberry, Dark Grey, Pink, Green Camo, Black | 6b220e324af1ac89d60d439e (Dec 15) | Provider yes. Embroidery `unverified` |
| Cap | 2 | Comfort Colors CCWC0 Coastal Washed Cap (6598) / Printify Choice (99) | Embroidery `front_embroidery`, 1350×705 px = 4.5×2.35 in | Adjustable $19.79 | $5.09 / $2.19 | $24.88 | ~$41.17 | 11: Ivory, Sandstone, Butter, Granite, Blue Jean, Chalky Mint, Hydrangea, Orchid, Peachy, Crimson, Black | 6b2588711e0755b98c0523ca | Provider yes. Embroidery `unverified` |

Why these:
- **Polo:** the K500 is the classic clubhouse polo and has 3 light colours (White, Stone, Cool Grey) for dark thread. The Gildan 64800 is the value option, about $3 cheaper per unit. Both come from the same provider as our live golf prints.
- **Crewneck:** the Gildan 18000 on Fulfill Engine is the cheapest embroidered crewneck on a provider that is already publishing to our eBay store, and it has the widest light-colour range (Sand, Ash, Sport Grey, White). The Lane Seven is the premium, heavier "clubhouse" sweatshirt, but it has only 4 dark-ish colours, so it needs Bob's cream-thread versions.
- **Quarter-zip:** the ST407 is the cheapest embroidered quarter-zip I found in the catalog. Its golf-style performance knit is the natural partner for the polo. The ST850 is the upgrade, a stretch golf pullover with 11 colours including White, but its floor price is about $85.
- **Cap:** the 6245CM is the standard dad cap with neutral colours, and our Dec 15 draft already exists. The Comfort Colors washed cap is the cheapest embroidered cap I found, and it has Ivory and Sandstone, which suit the cream look and the Comfort Colors house standard.

## Runners-up (all costed by draft unless noted)
| Garment | Option | Base S–XL | Ship | Why not picked |
|---|---|---|---|---|
| Polo | Sport-Tek ST740 UV Micropique (1984) / Fulfill Engine (217), draft 6b25885cb0cb4b41a206970a | $28.64 | $5.39 | True performance golf polo with 9 colours, but about $9 dearer than the 64800. **Swap it in for pick 2 if Mack finds Printify Choice's embroidery rating weak**, because it's the only polo on a different provider |
| Polo | Vansport Omega Mesh Tech (11511) / 99 or Vantage (491) | not costed | $4.95 (99) | 181 variants, so too many to trim to eBay's 24; Vantage is not proven on eBay |
| Polo | Port Authority K582 (3275) / 99 or 217 | not costed | | Catalog lists no L or XL (only XS, S, M, 3XL, 4XL), so not sellable |
| Crewneck | Gildan 18000 (49) / Dimona Tee (61), Dania Beach FL, draft 6b25889f31bc5233ce0bcc96 | $19.98 | $8.79 | Cheapest landed ($28.77), but Dimona has never published to our eBay store (`unverified`), and 2XL jumps to $27.51 and 3XL to $31.66 |
| Crewneck | Comfort Colors 1566 (1296) / Monster Digital (29), draft 6b2588622d1e54fca70f9942 | $41.97 | $8.79 | Matches the house garment-dyed standard, but the floor price is about $83 |
| Quarter-zip | Port Authority Cozy 1/4-Zip Fleece (3625) / 99, draft 6b25886adaf5538adb07b396 | $52.51 | $8.79 | Oatmeal Heather is lovely, but the floor price is about $100 |
| Quarter-zip | Swannies Emery SWE500 (10358) / 217, draft 6b25886c2e20311ee50f864d | $115.82 | $10.39 | Far too costly |
| Quarter-zip | Port Authority Value Fleece (3630) / 217 | not costed | $10.39 | Black, Iron Grey and Navy only |
| Quarter-zip | adidas A401 (1732) | | | Brand screen: excluded |
| Cap | Yupoong 6245CM / Fulfill Engine (217), draft 6b25886fa016c2dc4408aed5 | $21.07 | $4.99 | Same cap, $0.39 cheaper landed, no Cranberry. **Use it if Mack finds Fulfill Engine's cap rating higher than Choice's** |
| Cap | Port Authority C934 Flexfit Pique (5219) / 217, draft 6b258873daf5538adb07b39e | $25.74 | $4.99 | Golf-performance fitted cap, but about $5 dearer; colours are White, Silver, Navy, Red, Royal, Black |

## Thread colours and stitch limits (for Bob)
- **Palette:** Printify's guide lists **15 thread colours** (Madeira): White, Black, Grey #96A1A8, Navy #333366, Aqua/Teal, Purple, Maroon #660000, Red, Flamingo, Orange, Gold #FFCC00, Old Gold #A67843, Kiwi Green, Kelly Green #01784E, Royal. `reported`, [Printify embroidery guide](https://printify.com/guide/embroidery-guide/). Uploaded art is snapped to the nearest thread. **There is no cream, forest or rust thread.** Bob's "cream" will stitch as White (or Old Gold), "forest" as Kelly Green and "rust" as Orange or Maroon, so the Fox + Heron clash palette changes. Whether every provider uses this same palette is `unverified`; Mack checks the thread swatches in the editor.
- **Maximum 6 colours per design, and no gradients** (`reported`, same guide). Our 1 to 3 colour crests are fine.
- **Minimum line or shape: 0.05 in (1.27 mm).** Bob's v2 smallest cut-outs are 1.2 to 1.6 mm, right at the floor, so the 1.2 mm ones may fill in. The stag-laurel mouth (about 0.9 mm) will close.
- **Text:** lowercase from 0.25 in, capitals from **0.3 in (7.6 mm)**, and anything under 0.18 in is resized or removed (`reported`, same guide). **This matters for the club name and the "Est." line:** on a 2.1 to 2.25 in chest mark, a ring of 0.3 in capitals takes up most of the badge. Either keep the name short and under the mark, or make the crest about 3–3.5 in (the areas allow 4×4 in chest and 4×2.25 in cap). Owner taste (Dec 18) leans to small one-thread silhouettes, so Bob should mock up both ways.
- **Areas:** chest 4×4 in (polo, crewneck) or 4×3.5 in (quarter-zips). Cap front 4×2.25 in (6245CM) or 4.5×2.35 in (CCWC0). Assumes 300 px per inch, which matches Printify's guide (left chest 4×4 in = 1200 px).
- Digitizing is free and takes up to 36 hours before production (`reported`, guide).

## Timing
- **Production:** the API gives only a flat 10-day `handling_time` for every option (`verified`, not real production time). Printify says embroidered products typically ship in 2 to 7 business days (`reported`, [custom embroidery page](https://printify.com/custom-embroidery/)). Fulfill Engine's own site says 5 business days standard (`reported`, [fulfillengine.com/pages/pricing](https://fulfillengine.com/pages/pricing)). Per-provider averages are on the catalog page: `unverified`, for Mack's check.
- **US transit:** Standard 2 to 5 days, Economy 4 to 8 days (`verified`, v2). Economy is cheaper by $0.40 (caps) to $2.40 (crewneck and quarter-zip on Fulfill Engine).
- **Father's Day 2027 is Sunday June 20.** To make it there, listings should be live by early May at the latest (my estimate: 2 to 7 days production plus up to 5 days Standard transit, plus time for eBay to start showing them). The January launch is comfortably ahead.

## eBay-publishable status
- `verified`: Printify Choice (99), Fulfill Engine (217) and Monster Digital (29) already publish to our eBay store (live products on each).
- `unverified`: **no embroidered product has ever been published to our eBay store.** No Printify page says that embroidery is excluded from eBay, and none says it's supported either. The eBay help articles return 403 to fetches. This is the line's single biggest risk. **Proposal for the Dec 23 card:** once the owner says yes, publish 1 product first (polo pick 1). Check that it reaches eBay with the thread colours and photos right, then publish the other 15.
- Keep each listing at **24 enabled variants or fewer** (proven on our store). Gildan 18000 on Fulfill Engine has 166 variants, so trim it to about 4 colours × 6 sizes.
- Never write "eBay" in a Printify description (LESSONS, Dec 15).

## Club-name check
Bob's v2 crests (`v2/README.md`) carry **no club names yet**. They are marks only: Pointer on Point, Ring-neck Pheasant, Marsh Heron, Rising Trout, Highland Stag, Running Fox. I web-searched the names they suggest (Dec 18; a search, not a trademark clearance):

| Name or root | Finding | Advice |
|---|---|---|
| "Heron Hollow Golf Club" (the brief's example) | No real club found. But many real Heron clubs exist: Heron Creek (IN; also a Heron Creek G&CC), Heron Landing, Herons Glen (FL), Heron Banks, Heron Ridge, Heron Lakes, Heron Golf Course (FL) | Usable. Avoid Creek, Landing, Glen, Banks, Ridge, Lakes |
| Pheasant Run | **Real**: several Pheasant Run golf clubs (Ontario, Oklahoma, St. Louis area, others) | Do not use "Pheasant Run" |
| Highland Stag | Name of a well-known stag sculpture at the 18th of Moray Old Course, Scotland | Avoid as a club name |
| Rising Trout, Running Fox, Pointer on Point | No golf club found. Nearby real names: The Trout Club (OH), Brown Trout Golf Club (N. Ireland), Fox Golf Club (Canada), Fox Hopyard (CT) | Usable, but avoid those exact names |

- **USPTO trademark search was not run** (it needs the browser), so trademark status is `unverified` for every name. Mack or Hawk should run a USPTO search on the 4 names the owner picks, in class 25 (clothing) and class 41 (golf clubs), before listing.
- Once Bob adds names, I re-check each exact name the same day.

## What Shout and Hawk would challenge
- **Weakest assumption: embroidery publishes to eBay through Printify.** What would prove me wrong: the first single-product publish fails or arrives with broken variants or photos. Fallback: DTF left-chest versions (K500 has none; ST740 has DTF chest placements, Gildan 18000 has DTG front), which weakens the "stitched" promise.
- **Reviews were not weighed, despite the brief.** I could not see provider ratings without a browser. If Mack finds Printify Choice's embroidery rating weak, 3 of my 8 picks move (polos and caps). The named Fulfill Engine alternates are already costed (ST740 polo, 6245CM on 217).
- **Price realism:** floor prices of about $53 for the crewneck and $62 for the quarter-zip need eBay sold-listing proof (Penny's benchmark). Unbranded embroidered golf quarter-zips that sell at $62 or more on eBay are `unverified`. If they don't, the quarter-zip is the garment to drop or swap. A cheaper DTF quarter-zip would break the "all embroidered" rule.
- **Shout's angle:** Father's Day plus the stitched close-up is the hook. But Printify mockups simulate thread, so macro "stitch" shots need care. Never present a render as a photo of a sewn sample.

## For Mack: Printify editor check ("Stitched line check <date>", due Dec 20)
For each of the 8 picks plus the 2 alternates (ST740 polo on 217, 6245CM cap on 217), open the catalog page `printify.com/app/products/<blueprint>/…`, click "Choose manually", and record:
1. **Provider score and review count** (rating stars and number) for the picked provider, plus any review lines about embroidery, puckering, thread colour or placement.
2. **Average production time** shown for that provider.
3. **Is "eBay" offered or greyed out** for that blueprint and provider when the eBay store is selected (any "not available for this store" note)?
4. Open each draft (ids above) in the editor: **is the heron's embroidery preview clean** (no "design too detailed" or "thin lines" warning)? Which **thread colours does the editor assign**? Is the crest centred on the left chest or cap front?
5. On the CCWC0 cap and the Lane Seven crewneck: **is there a visible brand patch or label** on the outside that would clash with an invented club crest?
6. Is Printify Premium on? (It changes every base cost above.)

## What I'm not sure about
- Provider ratings, review themes and real production times (catalog page only).
- Whether embroidered products publish to eBay at all.
- Whether every provider uses the 15-thread palette, or a provider-specific one.
- The duplicate "L / Ash" variant on the Gildan 18000 / Fulfill Engine blank ($21.30 and $21.96). It looks like a catalog quirk. Enable only one.
- The eBay final value fee for clothing on our account (assumed 13.6% + $0.40). Penny confirms it.

## Drafts in shop 30111742 (all UNPUBLISHED, `external` empty on Dec 18)
Dec 15 (Bob): 6b220e2e4af1ac89d60d4390 polo K500/99 · 6b220e324af1ac89d60d439e cap 6245CM/99 · 6b220e2f767f25a09b0edff6 crewneck DTG · 6b220e314af1ac89d60d4397 quarter-zip DTF · 6b220e34c63a76b21b0a3a2d hoodie DTG (the last three are now out of scope: not embroidered, or hoodie dropped).
Dec 18 (Reach): 6b258850c6d0c379c204bc58 polo 64800/99 · 6b25885cb0cb4b41a206970a polo ST740/217 · 6b25885f2d1e54fca70f9940 crew 18000/217 · 6b2588622d1e54fca70f9942 crew CC1566/29 · 6b25889d31bc5233ce0bcc96 crew Lane Seven/99 · 6b25889f31bc5233ce0bcc98 crew 18000/61 · 6b258865c6d0c379c204bc76 qz ST850/217 · 6b258867b0cb4b41a206971d qz ST407/217 · 6b25886adaf5538adb07b396 qz Cozy Fleece/99 · 6b25886c2e20311ee50f864d qz Swannies/217 · 6b25886fa016c2dc4408aed5 cap 6245CM/217 · 6b2588711e0755b98c0523ca cap CCWC0/99 · 6b258873daf5538adb07b39e cap C934/217.
The non-picked drafts can be deleted after the Dec 23 card. I deleted nothing. Their placeholder price is $69.99, which Penny replaces before any publish.

## Sources
- Printify API v1 and v2, read Dec 18, 2026: catalog blueprints, providers (locations), variants (placeholders with `decoration_method`), shipping (`/v2/.../shipping/standard|economy`), and our own products' `cost` field.
- [Printify embroidery guide](https://printify.com/guide/embroidery-guide/): palette, colour limit, line and text minimums, areas, digitizing time.
- [Printify custom embroidery](https://printify.com/custom-embroidery/): 2–7 business days, stitch pricing.
- [Fulfill Engine pricing page](https://fulfillengine.com/pages/pricing) and [Brikl partner page](https://brikl.com/partners/fulfill-engine): own claims, 5-day standard and a QA process (self-reported).
- Printify app reviews on [Shopify App Store](https://apps.shopify.com/reviews/1856440) and [AppNavigator](https://appnavigator.io/app/printify/reviews/868757): individual complaints about embroidery digitization failures and support (anecdotal, `reported`).
- Club-name searches: [GolfAdvisor Heron Creek](https://www.golfadvisor.com/courses/561-heron-creek-golf-club), [GolfPass Heron Landing](https://www.golfpass.com/courses/27390-heron-landing-golf-course/), [Chronogolf Pheasant Run OK](https://www.chronogolf.ca/club/pheasant-run-golf-club-oklahoma), [GolfPass Pheasant Run Ontario](https://www.golfpass.com/travel-advisor/courses/27842-pheasant-run-golf-club-highlands), [The Highland Stag, Moray](https://higalv.co.uk/?p=3363), [AllSquare Fox Hopyard](https://www.allsquaregolf.com/golf-courses/united-states/fox-hopyard-golf-club/albums), [AllSquare Brown Trout GC](https://www.allsquaregolf.com/golf-courses/northern-ireland/brown-trout-golf-club/albums).
