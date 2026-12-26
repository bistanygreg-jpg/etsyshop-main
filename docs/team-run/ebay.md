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

**Text change on many listings:** Seller Hub > Active > Bulk edit > Item description > "Find text and replace it" (free; used on 18 listings Dec 26). **Watch for the warning icon: bulk edit drops any size with quantity 0.** Take that listing out of the bulk edit and revise it on its own. Public descriptions can show the old text for hours after a save; check the saved text in Revise.

## Every Monday

Read Seller Hub > Performance > Traffic for the last 7 days (impressions, click rate, views, sales) and add it to the HQ "Etsy stats" line for Hawk.

## Due next

| When | What |
|---|---|
| Blocked: Printify support | Front-only Big Brother toddler sweatshirt, $37.99, owner approved Dec 22. Printify product `6b2a727c4ba992c3f6088a1a`. **Not on eBay. Don't press Publish or use the API again until Printify support answers.** Published once from Printify's website on Dec 23, 8:53 AM ET (signed in, eBay store, 15 variants, quantity 1). Still not live 5 minutes later: `external` id empty, no copy in Seller Hub. Exact error, shown before and after the try: "Unexpected error occurred. Please contact support for help." Not the selling limit ($2,397.89 left; Printify said $1,828.04 would remain). **Pattern:** the Personalized Big Sister sweatshirt (`6b1fde13890bdef06d0720bb`) also has an empty eBay id, and both use blueprint 1644 with provider 217 (Fulfill Engine). None of our live eBay listings comes from provider 217. If it goes live later, do steps 1 to 5 above. |
| Next run | Photo 1 on Black Lab Mama only, with the person photo hosted outside eBay (steps at the end of this file). |
| Next run, read only | Ad rate: 860226277147 shows 6.5% and 860226287196 shows 7%, not 5% (seen Dec 26; the last few listings were not read). Find out why, then set both back to 5%. |
| When next signed out | Black Lab Mama still says "Last one" signed in (Dec 26). The saved quantities are right: Ivory 3 in every size; Bay S, M, XL, 2XL, 3XL 1 each, L 0; 23 in all. So it is eBay's display. Don't change the quantities. |
| From Jan 1 | The monthly limit resets. Publish the stitched drafts below as far as the limit allows, at the prices in `CLAUDE.md`, best fits first (black lab and heron). Then raise quantities on the listings still at 1. **The crewneck and quarter-zip drafts use provider 217, which has not published to eBay yet (see the blocked row). Try one of them first, once; the caps and polos use provider 99, which works.** |
| Jan 1 | Compare views and sales with Dec 18 for the Black Lab titles and the heron polo. Give Hawk the result for the eBay test card (closes Jan 4). |

**Stitched drafts (Printify ids).** Crewneck: heron 6b25885f2d1e54fca70f9940, lab 6b25dccadbb74eee3b0bb7b6, pheasant 6b25dcd7dbb74eee3b0bb7be, stag 6b25dce366fc15d0e001e125. Quarter-zip: heron 6b25dcf0f7b3b16fb60a2c49, lab 6b25dcfce5250db0bb07d376, pheasant 6b25dd079ea5887ba20335f4, stag 6b258867b0cb4b41a206971d. Cap: heron 6b220e324af1ac89d60d439e, lab 6b25dd29e5250db0bb07d3a0, pheasant 6b25dd34e3f855b9c100532f, stag 6b25dd3fab6cd885ea0ea20f. The other three polos (lab, pheasant, stag) are unpublished in the same Printify store; find them there.

Remove a row when it's done and log it in `hawk/change-tracker.md`.

## eBay: put the mockup back as photo 1 (13 listings, open since Dec 25)

Penny looked at all 15 wearable listings on Dec 25. 13 lead with a person-wearing-it photo; Classroom Card 860234793989 and 100 Days 860226287196 already lead with the mockup. In eBay's Revise screen the person photo sits alone in "Default photos" and the mockups sit under the colour photos, so there is nothing to reorder until the mockup is also added to "Default photos".

**Tried Dec 26 (Penny, Black Lab Mama only): not done, nothing saved.** With the person photo taken out, the mockup imports as first photo without dragging. Adding the person photo back failed twice ("Upload failed. Try again."), because its link is on eBay's own server (i.ebayimg.com). The person photo is still photo 1. The other 12 were not tried.

**Next try, Black Lab Mama only:** the same steps with this copy of the person photo, which is not on eBay:
`https://raw.githubusercontent.com/bistanygreg-jpg/etsyshop-main/claude/focused-dirac-hd5erf/listings/images/ebay-black-lab-mama-worn.jpg`
(checked against eBay's photo Dec 26: same picture.) If it works, put the other 12 person photos in `listings/images/` the same way (files: `/mnt/project-files/ebay-main-photos/`, compare each with the live photo first) and do them. If it fails, report once and stop.

**Steps:** Revise > Variations > Edit > Default photos. Take the person photo out, then Add > Upload from web: the mockup link first, the person photo second. Save only if both are there in that order; otherwise leave without saving. Then check the public page: mockup first, price, free shipping and the ad rate unchanged. Don't drag: it doesn't work with the run's Chrome tools.

The mockup named is the one now in the first slot after the person photos.

| eBay item | View | Mockup link |
|---|---|---|
| 860226208915 | front | https://images.printify.com/mockup/6b1cb95d32f8c4fad20216f7/78993/98445/black-lab-mama-shirt-labrador-dog-mom-gift-garment-dyed-tee-front-and-back.jpg?camera_label=front |
| 860226277147 | back | https://images.printify.com/mockup/6b1cc430b0f79b8c1a0a3140/78993/98446/valentines-day-shirt-love-letter-society-tee-envelope-heart-valentine-gift-women.jpg?camera_label=back |
| 860245303057 | front | https://images.printify.com/mockup/6b220e2e4af1ac89d60d4390/118288/109526/embroidered-golf-polo-shirt-men-heron-crest-classic-pique-polo-golfer-gift.jpg?camera_label=front |
| 860226291348 | front | https://images.printify.com/mockup/6b1cc42f2f6c15917a061f51/25458/98502/funny-mom-sweatshirt-running-on-coffee-and-snack-requests-crewneck-parent-gift.jpg?camera_label=front |
| 860234788350 | front | https://images.printify.com/mockup/6b1f4d46df3b11e1e90ae6b3/78993/98445/black-lab-shirt-muddy-paws-society-tee-labrador-mom-dad-dog-lover-gift.jpg?camera_label=front |
| 860234792810 | front | https://images.printify.com/mockup/6b1f4d4cf7b29f54680f5318/78993/98445/hundred-day-club-teacher-shirt-100th-day-of-school-tally-marks-team-gift-tee.jpg?camera_label=front |
| 860234791450 | front | https://images.printify.com/mockup/6b1f4d4b6db1e425240b4226/78993/98445/best-friend-shirt-group-chat-society-tee-galentines-day-bestie-gift-girls-trip.jpg?camera_label=front |
| 860234790519 | front | https://images.printify.com/mockup/6b1f4d496006e6251c0dd59b/78993/98445/date-night-committee-shirt-funny-couples-valentines-gift-husband-wife-tee.jpg?camera_label=front |
| 860234789570 | front | https://images.printify.com/mockup/6b1f4d486006e6251c0dd594/78993/98445/valentines-day-shirt-love-letter-keeper-tee-couples-anniversary-gift-him-her.jpg?camera_label=front |
| 860226270426 | back | https://images.printify.com/mockup/6b1cc42c2f6c15917a061f4b/78993/98446/snow-day-committee-shirt-teacher-winter-tee-funny-school-closed-gift-back-print.jpg?camera_label=back |
| 860226265579 | back | https://images.printify.com/mockup/6b1cc4297af0efc5df0210f1/78993/98446/field-trip-teacher-shirt-survivors-club-school-bus-funny-teacher-gift-back-print.jpg?camera_label=back |
| 860226259943 | back | https://images.printify.com/mockup/6b1cc42a7af0efc5df0210f2/78993/98446/room-mom-shirt-room-parent-committee-class-party-school-volunteer-gift-tee.jpg?camera_label=back |
| 860226290282 | front | https://images.printify.com/mockup/6b1cc42d8827d9c11300a0b3/25458/98502/soccer-mom-sweatshirt-official-sideline-parent-crewneck-soccer-dad-game-day-gift.jpg?camera_label=front |
