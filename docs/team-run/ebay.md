# eBay upkeep (Bob and Penny, step 11 of Mack's run)

Runs in Claude in Chrome. Orders and messages are Tally's and Cora's, in `docs/team-run/browser.md`. The full history is on the Mac in `products/ebay/LISTINGS.md`. Printify's eBay store is `30111742`.

## Every day, only if something is due

Finish approved publishes, and any row in `listings/etsy-upload-queue.md` that names eBay. If nothing is due, skip this file.

**Publish only what the owner approved for eBay.** Before publishing, search Seller Hub (Active, Drafts, Scheduled) so nothing is listed twice.

After every publish or republish from Printify:
1. Move the listing to the free shipping policy **#101267** (Printify makes a new paid or worldwide one each time). Its handling time is **7 business days** (owner's OK, Dec 26; it was 15). If Printify puts it back to 15, reset it to 7. **Exception:** the wedding couple tube people (https://www.ebay.com/itm/860274781859) is not a Printify item. It keeps its own 15-day policy, no ads, and its orders must be placed by hand with the maker (`listings/tube-people-wedding-couple-ebay.md`).
2. General ad at **5%** (eBay pre-fills 12 or 13%, so retype it). Priority stays off.
3. Fill the item specifics.
4. Photos (owner, Dec 23): the existing main photo stays in slot 1; person-wearing-it photos are backups in slots 2+, with no text added. If any photo is an AI scene, add "Some lifestyle photos were made with AI tools" to the description. Upload with "Upload from web".
5. Check the page signed out: price, free shipping, no returns.

Never republish with `images: true` once photos have been changed. Never republish the Black Lab Mom (860226208915) or Black Lab Dad (860234788350) shirts, because that brings back the old titles. Never write "eBay" in a Printify description.

**Selling limit:** eBay caps the total value listed each month. Read what's left in Seller Hub first and keep at least $300 unused.

**Text change on many listings:** Seller Hub > Active > Bulk edit > Item description > "Find text and replace it" (free; used on 18 listings Dec 26). **Watch for the warning icon: bulk edit drops any size with quantity 0.** Take that listing out of the bulk edit and revise it on its own. Public descriptions can show the old text for hours after a save; check the saved text in Revise.

## Every Monday

Read Seller Hub > Performance > Traffic for the last 7 days (impressions, click rate, views, sales) and add it to the HQ "Etsy stats" line for Hawk.

## Due next

| When | What |
|---|---|
| Blocked: Printify support (**first contacted Dec 26**, with the owner's OK, through the help center form; answer appears in Printify Help > My Requests and by email) | Front-only Big Brother toddler sweatshirt, $37.99, owner approved Dec 22. Printify product `6b2a727c4ba992c3f6088a1a`. **Not on eBay. Don't press Publish or use the API again until Printify support answers.** Published once from Printify's website on Dec 23, 8:53 AM ET (signed in, eBay store, 15 variants, quantity 1). Still not live 5 minutes later: `external` id empty, no copy in Seller Hub. Exact error, shown before and after the try: "Unexpected error occurred. Please contact support for help." Not the selling limit ($2,397.89 left; Printify said $1,828.04 would remain). **Pattern:** the Personalized Big Sister sweatshirt (`6b1fde13890bdef06d0720bb`) also has an empty eBay id, and both use blueprint 1644 with provider 217 (Fulfill Engine). None of our live eBay listings comes from provider 217. If it goes live later, do steps 1 to 5 above. |
| When next signed out | Black Lab Mama still says "Last one" signed in (Dec 26). The saved quantities are right: Ivory 3 in every size; Bay S, M, XL, 2XL, 3XL 1 each, L 0; 23 in all. So it is eBay's display. Don't change the quantities. |
| From Jan 1 | The monthly limit resets. Publish the stitched drafts below as far as the limit allows, at the prices in `CLAUDE.md`, best fits first (black lab and heron). Then raise quantities on the listings still at 1. **The crewneck and quarter-zip drafts use provider 217, which has not published to eBay yet (see the blocked row). Try one of them first, once; the caps and polos use provider 99, which works.** |
| Jan 1 | Compare views and sales with Dec 18 for the Black Lab titles and the heron polo. Give Hawk the result for the eBay test card (closes Jan 4). |

**Stitched drafts (Printify ids).** Crewneck: heron 6b25885f2d1e54fca70f9940, lab 6b25dccadbb74eee3b0bb7b6, pheasant 6b25dcd7dbb74eee3b0bb7be, stag 6b25dce366fc15d0e001e125. Quarter-zip: heron 6b25dcf0f7b3b16fb60a2c49, lab 6b25dcfce5250db0bb07d376, pheasant 6b25dd079ea5887ba20335f4, stag 6b258867b0cb4b41a206971d. Cap: heron 6b220e324af1ac89d60d439e, lab 6b25dd29e5250db0bb07d3a0, pheasant 6b25dd34e3f855b9c100532f, stag 6b25dd3fab6cd885ea0ea20f. The other three polos (lab, pheasant, stag) are unpublished in the same Printify store; find them there.

Remove a row when it's done and log it in `hawk/change-tracker.md`.

## eBay photo order: how to change it without dragging

**Done Dec 26 (Penny): all 13 listings now lead with the mockup, with the person photos right after it.** Checked on every public page after a reload. All 19 live listings are at 5% general, Priority off.

Use this for the Jan 1 drafts too:
1. Revise > Variations > Edit > Default photos. **Look at what is there first**; the heron polo has two lifestyle photos.
2. Add > Upload from web: the mockup link, Done. Then the person photo link, Done. New photos go to the end.
3. Point at the old first photo and press its bin icon. The mockup moves into the Main slot and the new copy of the person photo stays second.
4. Save and close. Check photo order, price, quantity and the 5% rate on the form, then Revise it.

eBay refuses links to its own server (i.ebayimg.com), so host the photo first. Copies of the person photos: `listings/images/ebay-worn/<item id>.jpg` (raw GitHub link), and `listings/images/ebay-black-lab-mama-worn.jpg`.
