# eBay upkeep (Bob and Penny, step 11 of Mack's run)

Runs in Claude in Chrome. Orders and messages are Tally's and Cora's, in `docs/team-run/browser.md`. The full history is on the Mac in `products/ebay/LISTINGS.md`. Printify's eBay store is `30111742`.

## Every day, only if something is due

Finish approved publishes, and any row in `listings/etsy-upload-queue.md` that names eBay. If nothing is due, skip this file.

**Publish only what the owner approved for eBay.** Before publishing, search Seller Hub (Active, Drafts, Scheduled) so nothing is listed twice.

After every publish or republish from Printify:
1. Move the listing to the free shipping policy **#101267** (Printify makes a new paid or worldwide one each time). Its handling time is **7 business days** (owner's OK, Dec 26; it was 15). If Printify puts it back to 15, reset it to 7.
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
| Done Dec 29 | **Cause found: toddler sizes 5/6 Years and 7T.** Printify's eBay publish fails with "Unexpected error occurred" when either is on. Printify support's two fixes (duplicate, recreate) both failed with all 5 sizes; the same sweatshirt with only 2T, 3T and 4T published. **Live: front-only Big Brother toddler sweatshirt, $37.99, https://www.ebay.com/itm/860275861772**, Printify `6b344fd44fcd771e6e09f9f3`, free shipping policy #101267. No 5% ad on it (owner, Dec 28: no paid ads). **Don't publish the old copy `6b2a727c4ba992c3f6088a1a`: it would make a second listing.** **Live Dec 29 (owner's OK): Personalized Big Sister, $51.99, 2T to 4T, https://www.ebay.com/itm/860275978941**, Printify `6b1fde13890bdef06d0720bb`, free shipping policy #101267, no ad. **On every eBay order for it:** Printify should hold the order for review (personalization is on; not tested by a real order yet), so check at once that it is held. The name comes by eBay message; if none came, message the buyer the same day (Cora). Then change Name and Year in Printify's order review, approve and submit. Never approve it with the sample "Mia, 2027". eBay's own name box didn't show on the buyer page on Dec 29, although Personalize and its instructions are saved; look again signed out. |
| When next signed out | Black Lab Mama still says "Last one" signed in (Dec 26). The saved quantities are right: Ivory 3 in every size; Bay S, M, XL, 2XL, 3XL 1 each, L 0; 23 in all. So it is eBay's display. Don't change the quantities. |
| Next run | **Publish the other 9 stitched drafts; they all fit.** They need about $9,285 at 1 per size and color, and $13,034.94 of $50,000 is left (Jan 1, after the two crewnecks), so about $3,749 stays unused. 244 of 250 free listings are left. Order: lab quarter-zip, heron quarter-zip, lab polo, pheasant crewneck, stag crewneck, pheasant quarter-zip, stag quarter-zip, pheasant polo, stag polo. Supplier 217 works (both crewnecks arrived within about a minute). |
| Done Jan 1 | General ads off on Personalized Big Sister 860275978941 and Big Brother sweatshirt 860275861772; both show "Eligible". The older listings keep 5%. Not touched: 860274781859 ($257.99, not a Printify listing of ours in this file) has a 12% ad. |
| Done Jan 1 | Black Lab and heron polo read for Hawk: in `hawk/test-cards.md`. No Dec 18 number per listing was ever saved, so only totals compare. |

**Live since Jan 1, all 4 caps ($44.99, free shipping #101267, 7 business days, no returns, no ad, specifics filled, mockups only):** lab https://www.ebay.com/itm/860284421097 · heron https://www.ebay.com/itm/860284429827 · pheasant https://www.ebay.com/itm/860284433580 · stag https://www.ebay.com/itm/860284437592. No person photos on them: the approved ones are on the Mac (`products/ebay/crest-line/v3/`), not in the cloud. If one is added later, it goes in slots 2+ with the AI line.

**Live since Jan 1, 2 crewnecks ($53.99 to $65.99, 24 sizes and colors at 1 each, free shipping #101267, 7 business days, no returns, no ad, $0 fee, specifics filled, mockups only):** lab https://www.ebay.com/itm/860284476346 · heron https://www.ebay.com/itm/860284478840. Printify had set the paid policy #25458; changed in Revise.

**Quantities before the Jan 1 change (to put back):** every one of the 24 sizes and colors was at 5, none at 0, 120 per listing, on 860226277147, 860234788350, 860234792810, 860234791450, 860234790519, 860234789570, 860226270426 and 860226265579. **Now 3 each, 72 per listing (checked after saving).** Bulk edit showed no warning and dropped nothing. This freed $14,972.

**How it went:** publishing through Printify's API took about 1 minute each, 1 piece per color. Printify sets a paid shipping policy ($4.69); change it to #101267 in Revise. The buyer page can show the old shipping for a minute after saving, so reload before redoing it.

**Checked Jan 1 (Bob, read only): all 15 can publish after one text fix.** In stock except Cool Grey 4XL on the lab and pheasant polos. Prices: crewneck $53.99 to $65.99, quarter-zip $63.99 to $77.99 (stag; the others to $74.99), cap $44.99, polo $47.99 to $59.99, each about 27% margin after cost, Printify shipping ($10.39 crewneck and quarter-zip, $5.09 cap, $4.95 polo) and about 13.6% eBay fee. Suppliers: 217 for crewnecks and quarter-zips, 99 for caps and polos. No stitching cut off on any size. None is on eBay yet, as far as Printify knows; still search Seller Hub first.
- **Done Jan 1:** the Christmas sentence is out of all 15 drafts and the 19 older live products in Printify (text only, not published). All 19 live eBay pages were already clean.
- **Publish order, as far as the limit allows** (in brackets: value at 1 of each size and color; keep $300 unused): 1. lab cap ($134.97) · 2. heron cap ($134.97) · 3. lab crewneck ($1,388.76) · 4. heron crewneck ($1,388.76) · 5. lab quarter-zip ($1,069.84) · 6. heron quarter-zip ($1,069.84) · 7. lab polo ($1,241.76) · 8. pheasant cap ($134.97) · 9. stag cap ($89.98) · 10. pheasant crewneck ($1,388.76) · 11. stag crewneck ($695.88) · 12. pheasant quarter-zip ($1,069.84) · 13. stag quarter-zip ($1,093.84) · 14. pheasant polo ($1,241.76) · 15. stag polo ($413.92). The caps go first because they use little of the limit. If a big one doesn't fit, skip to the next that does.
- **Caps (1, 2, 8, 9) and the lab and heron crewnecks (3, 4) are done.** Next: lab quarter-zip.
- Polo ids: lab 6b25dc13fa5ad2216d009a5d, pheasant 6b25dc28f7b3b16fb60a2b71, stag 6b25dc33e71bcd83f4019074. No 5% ad (owner, Dec 28: no paid ads).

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
