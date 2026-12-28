# eBay crest line: exact Printify costs (Bob, Dec 15, 2026)

Source: `verified`, the `cost` field of 5 UNPUBLISHED cost-check drafts in the Printify eBay shop (30111742), read by API on Dec 15, 2026, plus `catalog/.../shipping.json`. Nothing published (no `external` link on any draft). Art: Marsh Heron (`marsh-heron_trim_2280px.png`), left chest 3.5 in, cap front 2.25 in tall. Raw data: `cost-check/costs.json`, `cost-check/drafts.json`. Rebuild: `.venv/bin/python tools/shirts/crest_cost_drafts.py --costs`.

Planning landed cost = base (S to XL) + US Standard first item. Standard vs Economy labels are inferred: the higher US profile matches Reach's Standard numbers.

| Garment | Draft id | Blueprint / provider / method | S–XL | 2XL | 3XL | 4XL | 5XL | US ship Std (first / addl) | Economy first | Landed S–XL |
|---|---|---|---|---|---|---|---|---|---|---|
| Golf polo | 6b220e2e4af1ac89d60d4390 | Port Authority K500 (1730) / Printify Choice (99), embroidery `front_left_chest` | $23.02 | $24.88 | $26.75 | $28.61 | $30.49 | $4.95 / $2.40 | $3.99 | **$27.97** |
| Crewneck | 6b220e2f767f25a09b0edff6 | Gildan 18000 (49) / Monster Digital (29), DTG `front` | $19.45 | $22.35 | $23.79 | n/a | n/a | $8.79 / $2.09 | $7.99 | **$28.24** |
| Quarter-zip | 6b220e314af1ac89d60d4397 | Sport-Tek ST357 (1106) / Printify Choice (99), DTF `front` | $24.47 (XS too) | $26.29 | $29.29 White, $29.90 Grey Concrete | $31.70 | n/a | $4.95 / $2.40 | $3.99 | **$29.42** |
| Golf cap | 6b220e324af1ac89d60d439e | Yupoong 6245CM (1447) / Printify Choice (99), embroidery `front` | $21.36 (one size) | | | | | $5.09 / $2.19 | $4.69 | **$26.45** |
| Hoodie | 6b220e34c63a76b21b0a3a2d | Gildan 18500 (77) / Monster Digital (29), DTG `front` | $23.55 | $25.80 | $27.09 | $27.64* | $27.64* | $8.79 / $2.09 | $7.99 | **$32.34** |

*Hoodie 4XL/5XL not enabled on the draft (eBay 24-variant cap); cost read from the full variant list.

## Enabled colours and sizes (24 or fewer per listing)
- Polo: White, Stone, Cool Grey; S–5XL (24). Cost is the same in every colour.
- Crewneck: Ash, Sand, Sport Grey, White; S–3XL (24). Same cost in all 20 colours.
- Quarter-zip: White, Grey Concrete; XS–4XL (16). Some darker colours are $0.50 cheaper per size; light colours cost the figures above.
- Cap: Stone, Khaki, White (3). Same cost in all 11 colours.
- Hoodie: Ash, Sand, Sport Grey, White; S–3XL (24). Same cost in all colours.

## Notes for Penny
- All costs are above Reach's `reported` "From" prices except the crewneck (matches): polo +$3, quarter-zip +$3.50, hoodie +$2 vs the low estimate. Use this table, not the research one.
- Crewneck cost is front print only. Adding the DTF neck label (as on our Etsy crewneck) costs more; not on this draft.
- Handling time from the API: 10 days for every option (production allowance, not the real production time).
- Draft placeholder price is $69.99 on every variant; Penny's prices replace it before any publish.

## Embroidery
- Printify accepted the crest for both embroidery drafts (polo, cap) with no rejection or warning on creation, and built mockups. Whether the provider's digitizer accepts it (thread count, the thin reeds at cap size) is only known after an order or a support check. Not tested.
- Whether embroidered products publish to eBay through Printify is still unverified (needs an owner yes to test-publish one).

## Assumptions
- Print areas are 300 px per inch (left chest 1200 px = 4 in; cap front 1200x675 = 4 x 2.25 in). Placement in the mockups was not looked at in Printify (no browser this job).
- The account's Premium status is unknown; costs are whatever this account is charged today.
