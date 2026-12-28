# eBay channel test (owner, Dec 9, 2026)

> Owner, Dec 9: "Write that up as a task for Mack after the refresh." Owner chose eBay ahead of Amazon and Walmart as the next sales channel.

**Who does it:** the Mac Chrome agent (job step 1d in `docs/shout-chrome-posting.md`), with Penny checking prices and Hawk reporting results.
**When:** do not start until the full shop refresh (step 1c, `listings/shop-refresh-2026-12.md`) has reached every listing **and** Penny has copied Mac's new titles and tags into Printify. The eBay copies must start from the refreshed text.

## Why eBay

- **It's a two-for-one with Facebook Marketplace.** eBay shows eligible eBay listings in Facebook Marketplace's feed at no extra cost, marked with a "partnership" icon. Only listings with a shipping option qualify, and buyers check out on eBay, so Printify fulfils the order as usual. Facebook chooses which listings to show based on interest, trends and listing quality, so it isn't guaranteed. (eBay Seller Center, "More visibility through Facebook Marketplace"; eBay help "eBay listings on Facebook Marketplace".)
- **Listing on Facebook Marketplace directly doesn't work for us:** Facebook bans digital items there, Printify can't connect to it, and its shipping deadlines are too tight for print-on-demand.
- **eBay connects to Printify natively** (Printify help: eBay US is one of its sales channels), so it's the cheapest channel to test. Amazon needs a monthly Professional plan, which is new spending.

## What goes on eBay (pilot)

Physical products only, year-round designs:
- the golf prints and panoramas (4)
- the retail-standard "Society/Club" adult tees and crewnecks that aren't Christmas-themed (for example Seed Starting, Backyard Birding, Soup Season, Snack Board, Mile Club 2027, Sourdough Starter, Puzzle Night, Book Club, Night Shift, Trail Snack, Rest Day)
- the Black Lab Mama tee

Leave off: printables (no digital items), Christmas and Santa designs (the season is over), the big-sibling reveal shirts with "Promoted by Santa" fronts, and the personalised pilot. Start with **about 10 products**, then add more if they get views.

## Steps

1. **eBay account (one owner ask, only if needed).** Check whether Chrome is already signed in to an eBay seller account. If not, check owner to-do `t-ebay-account` on HQ (added Dec 10). Don't add a second one; if it's still open, skip this step for the day. Only the owner can do this (identity and bank details). Don't create the account yourself, and wait for the owner before going on.
2. **Fees check before anything is listed.** Open eBay's current seller fee page and record the listing (insertion) fee and the final value fee for clothing and for art prints on the HQ feed. **If listing the pilot would cost anything up front, stop and post an HQ approval card** (owner rule: new spending needs a tap). Free listings within eBay's monthly allowance need no card.
3. **Connect Printify to eBay.** In Printify → My stores → Add new store → eBay, and authorise it. This makes a third Printify store next to Etsy (29591075) and Mixtape TikTok (29843816). Post the new store id on the HQ feed so the cloud agents can reach it through the API.
4. **Prices (Penny, before publishing).** eBay's fees aren't Etsy's, so Penny reprices each eBay copy to the 20% margin floor using eBay's fee from step 2: price ≥ (Printify cost + fixed per-order fee) ÷ (1 − 0.20 − eBay's % fee), rounded up to .99. Never list below that floor.
5. **Copy and publish the pilot.** Copy each pilot product into the eBay store with the refreshed title and description, adapted for eBay (80-character titles, item specifics such as size, colour, material and theme filled in). Use the real Printify mockups only. Keep the AI line ("AI design tools were used in creating this design") and "Not affiliated with any club or tour" on the golf prints. Every listing must offer shipping, or it can't appear on Facebook Marketplace.
6. **Leave the Facebook Marketplace partnership on** (it's on by default). Never opt out.
7. **Log it:** one row per product in `hawk/change-tracker.md` (date, eBay listing, traffic source it should move: eBay search + Facebook Marketplace), and one HQ feed doc "eBay pilot live <date>: …" with each listing link.

## Measuring it (Hawk)

- Weekly from launch: eBay views, watchers and sales per listing, and whether any views came from Facebook Marketplace (eBay's traffic report shows external sources).
- **Day-30 decision:** if a listing has under 25 views in 30 days, leave it but add no more like it. If any product sells or gets more than 100 views, add 10 more similar products.
- Orders: Printify fulfils them. The Mac counts eBay orders with Etsy orders on its daily count, and they go into the HQ ledger (`shop/ledger`).

## Don't

- Don't put Milestone & Meaning printables or Mixtape products on eBay.
- Don't change the Etsy listings, prices or Printify Etsy products while doing this.
- No paid eBay promotion (Promoted Listings) without an HQ approval card.
