# eBay upkeep (Bob and Penny, step 11 of Mack's run)

Runs in Claude in Chrome. Orders and messages are Tally's and Cora's, in `docs/team-run/browser.md`. The full history is on the Mac in `products/ebay/LISTINGS.md`. Printify's eBay store is `30111742`.

## Every day, only if something is due

Finish approved publishes, and any row in `listings/etsy-upload-queue.md` that names eBay. If nothing is due, skip this file.

**Publish only what the owner approved for eBay.** Before publishing, search Seller Hub (Active, Drafts, Scheduled) so nothing is listed twice.

After every publish or republish from Printify:
1. Move the listing to the free shipping policy **#101267** (Printify makes a new paid or worldwide one each time).
2. General ad at **5%** (eBay pre-fills 12 or 13%, so retype it). Priority stays off.
3. Fill the item specifics.
4. Photo 1 shows a real-looking person wearing it, with no text added. If photo 1 or any other is an AI scene, add "Some lifestyle photos were made with AI tools" to the description. Upload with "Upload from web".
5. Check the page signed out: price, free shipping, no returns.

Never republish with `images: true` once photos have been changed. Never republish the Black Lab Mom (860226208915) or Black Lab Dad (860234788350) shirts, because that brings back the old titles. Never write "eBay" in a Printify description.

**Selling limit:** eBay caps the total value listed each month. Read what's left in Seller Hub first and keep at least $300 unused.

## Every Monday

Read Seller Hub > Performance > Traffic for the last 7 days (impressions, click rate, views, sales) and add it to the HQ "Etsy stats" line for Hawk.

## Due next

| When | What |
|---|---|
| Dec 23 | Front-only Big Brother toddler sweatshirt, $37.99, owner approved Dec 22. Printify draft `6b2a727c4ba992c3f6088a1a` never reached eBay after 3 tries. Check its `external` field first. If empty, publish from Printify's eBay store page in Chrome. Don't send the publish through the API again. **Tried Dec 23 (Penny): Seller Hub has no copy (Active 19, Drafts, Scheduled and Inactive all 0 for it), but Printify was signed out in Chrome, so Publish was not pressed. It needs the owner to sign in to Printify first. The monthly limit had $2,397.89 left; 15 variants at quantity 1 is about $570, and quantity 4 or more each would break the $300 reserve.** **Checked Dec 23, 8:20 AM ET (Bob): `external` still empty, product not locked, price $37.99 on every size (cost $19.89).** Chrome steps: 1) Printify, switch the store picker to the eBay store (30111742). 2) My products, find "Big Brother Sweatshirt Toddler Pregnancy Announcement Promoted by Santa Est 2027". 3) Read its status and copy any error word for word to HQ. 4) First check eBay Seller Hub (active, drafts, unsold) for the same title, so it is not listed twice. 5) If it is not there, open it, change nothing in design, title or price, and press Publish once. 6) Wait 5 minutes and reload; if it is live, post the eBay link on HQ. If it fails again, stop, copy the error and hand it to Printify support. |
| Dec 26 | Take out "Orders placed now may arrive after Christmas" where it still shows. |
| From Jan 1 | The monthly limit resets. Publish the stitched drafts below as far as the limit allows, at the prices in `CLAUDE.md`, best fits first (black lab and heron). Then raise quantities on the listings still at 1. |
| Jan 1 | Compare views and sales with Dec 18 for the Black Lab titles and the heron polo. Give Hawk the result for the eBay test card (closes Jan 4). |

**Stitched drafts (Printify ids).** Crewneck: heron 6b25885f2d1e54fca70f9940, lab 6b25dccadbb74eee3b0bb7b6, pheasant 6b25dcd7dbb74eee3b0bb7be, stag 6b25dce366fc15d0e001e125. Quarter-zip: heron 6b25dcf0f7b3b16fb60a2c49, lab 6b25dcfce5250db0bb07d376, pheasant 6b25dd079ea5887ba20335f4, stag 6b258867b0cb4b41a206971d. Cap: heron 6b220e324af1ac89d60d439e, lab 6b25dd29e5250db0bb07d3a0, pheasant 6b25dd34e3f855b9c100532f, stag 6b25dd3fab6cd885ea0ea20f. The other three polos (lab, pheasant, stag) are unpublished in the same Printify store; find them there.

Remove a row when it's done and log it in `hawk/change-tracker.md`.
