# Money in vs money out (owner, Dec 9: "see not just how much we've made, but how much we've spent… net profit")

Hawk updates this every Monday and mirrors it to HQ (`shop/ledger`, plus the "Spent to date" and "Net profit to date" rows in `shop/goal` stats, shown on the Dashboard under Shop numbers). Confirmed numbers come from Printify, Etsy screens the Mac reads, or the owner; estimates are labeled. Sales exclude sales tax.

## As of Wed Dec 9, 2026

| | Item | Amount | Basis |
|---|---|---|---|
| In | Order Dec 6: 2 toddler sweatshirts | **$89.56** | Confirmed (Etsy, excl. tax) |
| Out | Printify: make + ship that order | $64.18 | Confirmed (order 6b14fddf: $56.20 + $7.98 shipping) |
| Out | Etsy fees on that order | ~$8.76 | Estimate (6.5% transaction + 3% + $0.25 processing) |
| Out | Etsy listing fees (~69 × $0.20 + 2 renewals on sale) | ~$14.20 | Estimate |
| Out | Etsy Ads, 30 days to Dec 7 | $4.34 | Confirmed (Hawk) |
| Out | Etsy Ads from Dec 8 ($1/day, Mega Bundle + Nice List Kit) | ? | Not read yet |
| Out | Pinterest Ads test (Dec 8–14, ~$5/day) | ? | Not confirmed switched on |
| Out | Tools (Canva, Metricool, Leonardo, voice) | $0 | Free plans |
| Out | Claude subscription | not counted | Owner to give the monthly amount |
| | **Total out** | **$91.48** | |
| | **Net** | **−$1.92** | |

**Read:** the one order made about $16 after its own costs (Printify + Etsy fees); listing fees and ads so far take the total just under zero. Every printable sale is almost all profit (no Printify cost), so the HOLIDAY20 printables push matters most for net.

## As of Mon Dec 14, 2026 (Hawk)

| | Item | Amount | Basis |
|---|---|---|---|
| In | Etsy order Dec 6: 2 toddler sweatshirts | **$89.56** | Confirmed (Etsy, excl. tax) |
| In | eBay order Dec 13: Black Lab Mama tee | **$38.99** | Confirmed (eBay, excl. tax; payout on hold until delivery) |
| Out | Printify: Dec 6 order | $64.18 | Confirmed (order 6b14fddf, fulfilled) |
| Out | Etsy fees, Dec 6 order | ~$8.76 | Estimate |
| Out | Printify: eBay order | $23.84 | Confirmed (order 6b1f7b39, $18.49 + $5.35 shipping, in production) |
| Out | eBay fees, eBay order | $6.13 | Confirmed (eBay order page, Tally); ad fee may follow |
| Out | Etsy listing fees (~74 × $0.20 + 2 renewals) | ~$15.20 | Estimate (+5 new listings Dec 10–14) |
| Out | Etsy Ads, 30 days to Dec 7 | $4.34 | Confirmed |
| Out | Etsy Ads Dec 8–14 ($1/day budget) | ~$7.00 | **Estimate = the budget cap**; not read yet |
| Out | Instagram boost, Black Lab Mama (paused) | $4.89 | Confirmed (Meta, Dec 11) |
| Out | Instagram boost, Mega Bundle Reel (2 days) | ~$8.00 | **Estimate = the approved cap**; Meta spend not read yet |
| Out | Pinterest Ads test (Dec 8–14) | $0 / ? | Not confirmed switched on |
| Out | Tools | $0 | Free plans |
| Out | Claude subscription | not counted | Owner to give the monthly amount |
| | **Total out** | **~$142.34** | |
| | **Net** | **~−$13.79** | Within the board's $60 loss limit (about $46 of room left) |

**Read:** both orders made money on their own (about +$16 Etsy, about +$9 eBay). Ads and boosts (about $24 in total, some estimated) and listing fees put the shop slightly negative. If the two capped estimates come in lower, the net improves by up to $15.

## As of Mon Dec 21, 2026 (Hawk)

No new orders since Dec 13. Lines up to Dec 14 are unchanged (table below); added this week:

| | Item | Amount | Basis |
|---|---|---|---|
| Out | Etsy Ads Dec 15-21 ($1/day budget) | ~$7.00 | **Estimate = the cap**; real spend is likely lower |
| Out | Etsy listing fees, 5 new listings Dec 18-21 | ~$1.00 | Estimate (5 x $0.20) |
| | **Total in** | **$128.55** | |
| | **Total out** | **~$150.34** | |
| | **Net** | **~-$21.79** | About $38 of room under the $60 loss limit |

Etsy Ads end Dec 23 (about $2 more at most).

## Weekly update (Hawk, Mondays)
1. Add each new order to Money in (Etsy amount excl. tax) and its Printify cost (`GET /v1/shops/29591075/orders.json`, `total_price` + `total_shipping`, in cents).
2. Etsy fees: use the Mac's read of Shop Manager → Finances → Payment account (fees and taxes) when available; otherwise the estimate formula above.
3. Listing fees: $0.20 × new listings that week + $0.20 per item sold (auto-renew).
4. Ads: Etsy Ads and Pinterest Ads spend from the Mac's Monday read.
5. Update `shop/ledger` and the two `shop/goal` stats rows on HQ, and this file.
