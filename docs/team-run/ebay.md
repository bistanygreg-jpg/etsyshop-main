# eBay upkeep (Bob and Penny, step 11 of Mack's run)

Runs in Claude in Chrome. Orders and messages are Tally's and Cora's, in `docs/team-run/browser.md`. The full history is on the Mac in `products/ebay/LISTINGS.md`. Printify's eBay store is `30111742`.

## Every day, only if something is due

Finish approved publishes, and any row in `listings/etsy-upload-queue.md` that names eBay. If nothing is due, skip this file.

**Publish only what the owner approved for eBay.** Before publishing, search Seller Hub (Active, Drafts, Scheduled) so nothing is listed twice.

After every publish or republish from Printify:
1. Move the listing to the free shipping policy **#101267** (Printify makes a new paid or worldwide one each time).
2. General ad at **5%** (eBay pre-fills 12 or 13%, so retype it). Priority stays off.
3. Fill the item specifics.
4. Photos (owner, Dec 23): the existing main photo stays in slot 1; person-wearing-it photos are backups in slots 2+, with no text added. If any photo is an AI scene, add "Some lifestyle photos were made with AI tools" to the description. Upload with "Upload from web".
5. Check the page signed out: price, free shipping, no returns.

Never republish with `images: true` once photos have been changed. Never republish the Black Lab Mom (860226208915) or Black Lab Dad (860234788350) shirts, because that brings back the old titles. Never write "eBay" in a Printify description.

**Selling limit:** eBay caps the total value listed each month. Read what's left in Seller Hub first and keep at least $300 unused.

## Every Monday

Read Seller Hub > Performance > Traffic for the last 7 days (impressions, click rate, views, sales) and add it to the HQ "Etsy stats" line for Hawk.

## Due next

| When | What |
|---|---|
| Blocked: Printify support | Front-only Big Brother toddler sweatshirt, $37.99, owner approved Dec 22. Printify product `6b2a727c4ba992c3f6088a1a`. **Not on eBay. Don't press Publish or use the API again until Printify support answers.** Published once from Printify's website on Dec 23, 8:53 AM ET (signed in, eBay store, 15 variants, quantity 1). Still not live 5 minutes later: `external` id empty, no copy in Seller Hub. Exact error, shown before and after the try: "Unexpected error occurred. Please contact support for help." Not the selling limit ($2,397.89 left; Printify said $1,828.04 would remain). **Pattern:** the Personalized Big Sister sweatshirt (`6b1fde13890bdef06d0720bb`) also has an empty eBay id, and both use blueprint 1644 with provider 217 (Fulfill Engine). None of our live eBay listings comes from provider 217. If it goes live later, do steps 1 to 5 above. |
| **Dec 24, 1:12 PM run** (by Sat Dec 26, 8 PM, when its Pinterest pin goes out) | Black Lab Mama 860226208915: the page shows "Last one" for Ivory, the colour in the pin. In Seller Hub, use Revise to raise Ivory to 3 per size where it is at 1 (made to order). Read the selling limit first and keep at least $300 unused. Change only the quantity; never republish from Printify. |
| Dec 26 | Take out "Orders placed now may arrive after Christmas" where it still shows. |
| From Jan 1 | The monthly limit resets. Publish the stitched drafts below as far as the limit allows, at the prices in `CLAUDE.md`, best fits first (black lab and heron). Then raise quantities on the listings still at 1. **The crewneck and quarter-zip drafts use provider 217, which has not published to eBay yet (see the blocked row). Try one of them first, once; the caps and polos use provider 99, which works.** |
| Jan 1 | Compare views and sales with Dec 18 for the Black Lab titles and the heron polo. Give Hawk the result for the eBay test card (closes Jan 4). |

**Stitched drafts (Printify ids).** Crewneck: heron 6b25885f2d1e54fca70f9940, lab 6b25dccadbb74eee3b0bb7b6, pheasant 6b25dcd7dbb74eee3b0bb7be, stag 6b25dce366fc15d0e001e125. Quarter-zip: heron 6b25dcf0f7b3b16fb60a2c49, lab 6b25dcfce5250db0bb07d376, pheasant 6b25dd079ea5887ba20335f4, stag 6b258867b0cb4b41a206971d. Cap: heron 6b220e324af1ac89d60d439e, lab 6b25dd29e5250db0bb07d3a0, pheasant 6b25dd34e3f855b9c100532f, stag 6b25dd3fab6cd885ea0ea20f. The other three polos (lab, pheasant, stag) are unpublished in the same Printify store; find them there.

Remove a row when it's done and log it in `hawk/change-tracker.md`.
