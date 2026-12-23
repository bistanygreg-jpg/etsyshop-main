# Browser steps (steps 2 and 11 of Mack's run)

These use Claude in Chrome on the owner's Mac, where the shop's sign-ins are. Call `list_connected_browsers` first. If no browser is connected, skip every browser step, add one HQ feed line "Mac not reachable, browser steps skipped", and carry on. Tomorrow's run catches up, oldest first.

The detailed how-to, account checks and upload fixes are in `docs/shout-chrome-posting.md`, "Job steps". Follow it for the steps named here, except everything for Instagram, Facebook, Messenger and Meta Business Suite, which is Muse's.

## First pass (step 2)

1. **Posts (Shout).** Schedule every TikTok and Pinterest post dated today or tomorrow that is READY TO POST and not already live or scheduled (steps 0b and 1). Post Mixtape rows (step 1b) and read TikTok Shop health (step 3d) only if the Claude app's built-in browser tools are listed in this run. If not, skip both and say "Mixtape not posted" in the brief. Never use Chrome for the Mixtape account.
2. **Orders (Tally).** Read new orders on Etsy (Shop Manager > Orders) and eBay (ebay.com/mys/sold). For each order not in HQ `shop/sales`:
   - Add it to `orders`: `{channel, order, date, amount, item, costed: false}`, amount paid with shipping and without tax.
   - Add the income and costs to `shop/ledger`, marked confirmed or estimate, then set `costed: true`.
   - Update `shop/goal` `salesToDate`, and add one feed line (shop, product, amount).
   - Check it against its Printify order (product, colour, size, quantity). Read only. A mismatch, or an order still missing from Printify after a day, becomes one HQ approval card.
   - **Shipping:** for each order Printify shows as shipped, check that Etsy or eBay shows the same tracking number and ship date. Read only: never enter tracking or complete an order, because that can stop Printify's own fulfilment. A mismatch becomes one HQ to-do for the owner, with no order number in the repo.
3. **Messages (Cora).** Read Etsy and eBay messages.
   - Send a short thank-you only for orders Tally marked OK (owner's standing approval, Dec 6 for Etsy and Dec 13 for eBay). No links in eBay messages.
   - Never send a refund, delivery date, discount, custom promise or review request. Questions she can't answer go on one HQ to-do, with no buyer name.
4. **Reads (Shout).** The Etsy bestseller read for Reach (step 3e) every day. Etsy stats (step 3) on Mondays and Thursdays. TikTok trends (step 3c) on Mondays. 
5. **TikTok comments (Shout).** Steps 5 and 5b for TikTok and Pinterest only. No links. Stop at the first warning.

## Second pass (step 11)

1. **Schedule** the videos and pins built today for tomorrow (Shout).
2. **Etsy upload queue** (Shout): `listings/etsy-upload-queue.md`, "TODAY FIRST" rows, then at least 5 more, oldest first.
3. **Etsy search upkeep** (Penny): at most 10 listing edits a day, counting the shop refresh (step 1c). Fix missing tags, wrong attributes and keyword-list titles first. Never touch price, sales, ads, renewals or new listings. Re-read each listing after saving, and log it in `hawk/change-tracker.md`.

Close every tab you opened. End with one HQ feed line for each pass.
