# Browser steps (steps 2 and 11 of Mack's run)

These use Claude in Chrome on the owner's Mac, where the shop's sign-ins are. Call `list_connected_browsers` first. If no browser is connected, go on with the other agents and check again at step 11; if it is back, do both passes then. If it is still not connected, skip the browser steps and add one HQ feed line "Mac not reachable, browser steps skipped". Tomorrow's run catches up, oldest first.

The detailed how-to, account checks and upload fixes are in `docs/shout-chrome-posting.md`, "Job steps". Follow it for the steps named here, except everything for Instagram, Facebook, Messenger and Meta Business Suite and TikTok @milestonemeaning, which are Muse's (TikTok since Dec 23, owner). **Never open TikTok Studio or type on that TikTok account.** Its videos go on `docs/muse-tasks.md`, not on the upload list.

**TikTok typing (Mixtape only):** letters typed outside a text box are shortcuts there (on Dec 23 a slip reposted and liked a stranger's video). Click into the comment box and check the cursor is in it before typing. If you can't confirm it, don't type.

## File uploads (after step 11)

The run's own Chrome tools can't upload files. During both passes, put every video, photo or PDF that needs uploading on one list. After step 11, if the list isn't empty, Mack starts **one** Remote Control session on the Mac with `start_remote_control` and the folder `list_devices` shows as approved, as on Dec 23. Its instructions: only the uploads listed, each with its public file link, account, exact caption, date and time; posts due soonest first; check nothing is already scheduled; the limits from `docs/mack-daily-run.md`; report each item as done or not done.

**Mixtape:** if a Mixtape row is due and this run has no built-in browser, add it to the same session. It posts the row only if the Claude app's built-in browser is available there, already signed in to Mixtape Mercantile, and can attach the video. Otherwise it reports "Mixtape not posted" and why. Never sign in, and never use Chrome for it.

If the Mac can't be reached, name the uploads and their deadlines under "Needs you" in the brief. Stop the session when it has reported.

## First pass (step 2)

1. **Posts (Shout).** Schedule every Pinterest post dated today or tomorrow that is READY TO POST and not already live or scheduled (steps 0b and 1). Include today's humor pin on Pinterest (step 5c; the Facebook half is Muse's). Post Mixtape rows (step 1b) and read TikTok Shop health (step 3d) only if the Claude app's built-in browser tools are listed in this run. If not, skip both and say "Mixtape not posted" in the brief. Never use Chrome for the Mixtape account.
2. **Orders (Tally).** Read new orders on Etsy (Shop Manager > Orders) and eBay (ebay.com/mys/sold). For each order not in HQ `shop/sales`:
   - Add it to `orders`: `{channel, order, date, amount, item, costed: false}`, amount paid with shipping and without tax.
   - Add the income and costs to `shop/ledger`, marked confirmed or estimate, then set `costed: true`.
   - Update `shop/goal` `salesToDate`, and add one feed line (shop, product, amount).
   - Check it against its Printify order (product, colour, size, quantity). Read only. A mismatch, or an order still missing from Printify after a day, becomes one HQ approval card. **Orders go to print 1 hour after they arrive (Dec 26; was 24), so a cancellation or address change can only be caught within that hour.** Order routing is on: also check that the order's Printify cost is at most $2.00 per item above normal.
   - **Look again at open orders:** repeat that check for every order marked at risk or mismatched, until it is OK. If a logged order was cancelled or refunded, change its `amount` to what we kept, say so in `item`, and put it in the brief.
   - Never report "no new orders" for a shop you could not read. Say "not read".
   - **Shipping:** for each order Printify shows as shipped, check that Etsy or eBay shows the same tracking number and ship date. Read only: never enter tracking or complete an order, because that can stop Printify's own fulfilment. Flag an order that is past its ship-by date. A mismatch becomes one HQ to-do for the owner, with no order number in the repo.
3. **Messages (Cora).** Read Etsy and eBay messages.
   - Send a short thank-you only for orders Tally marked OK (owner's standing approval, Dec 6 for Etsy and Dec 13 for eBay). No links in eBay messages. For made-to-order items say it's being made, never that it has arrived.
   - Never send a refund, delivery date, discount, custom promise or review request. Questions she can't answer go on one HQ to-do, with no buyer name.
4. **Reads (Shout).** The Etsy bestseller read for Reach (step 3e) every day. Etsy stats (step 3) on Mondays and Thursdays. TikTok trends (step 3c, the public Creative Center page) on Mondays.
5. **Pinterest (Shout).** Steps 5 and 5b for Pinterest only: read and answer comments and messages, then the daily saves. No links. Stop at the first warning.

## Second pass (step 11)

1. **Schedule** the pins built today for tomorrow (Shout).
2. **Etsy upload queue** (Shout): `listings/etsy-upload-queue.md`, "TODAY FIRST" rows, then at least 5 more, oldest first.
3. **Etsy search upkeep** (Penny): `docs/team-run/etsy-search.md`, at most 10 listing edits.
4. **eBay** (Bob, Penny): `docs/team-run/ebay.md`, only if something is due.
5. **Second look for orders** (Tally): open Etsy and eBay orders once more, and record anything new the same way as in the first pass. This replaces the old 8 PM check.
6. **Only if there is time:** the next gift guide scene (step 0a2), with free credits only.

Close every tab you opened. End with one HQ feed line for each pass.
