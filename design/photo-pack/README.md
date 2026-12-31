# Photo packs: "10+ images and a short video" for every listing (Nov 25, 2026)

Etsy emailed the owner on Nov 25: "Add a short video and 10+ images from different angles or in use to help buyers quickly understand your product". The listings named were the Official Nice List kids tee and the Big Cousin toddler sweatshirt. Printify pushes only 3–4 mockups for most of our shirts (Comfort Colors: 9) and no video.

A photo pack adds 10 square photos (2000x2000) and a 10 s square video to a listing. Everything comes from **real Printify renders of the exact product**: front, back, colours, Printify's on-model cameras and the size chart. These are framed in the design system with honest copy. Never use AI-generated people or invented mockups.

## Run
```
python3 design/photo-pack/build.py <printify_product_id> design/photo-pack/configs/<slug>.json listings/photo-pack/<slug>
```
Then add a row to `listings/etsy-upload-queue.md`. The Mac agent uploads the video first, then the photos, after the existing Printify photos.

## Camera ids by blank (found Nov 25 by comparing renders; most ids return a default image, so check them visually)
| Blank | Front | Back | On-model / in use | Size chart |
|---|---|---|---|---|
| Rabbit Skins toddler sweatshirt (bp 1644) | 110548 | 110549 | 110552 boy front, 110553 boy back, 110554 girl front, 110555 girl back; 110550 folded | 110556 |
| Kids tee (bp 157) | 105377, 109406 | 105378 | 109408 boy front, 108628 boy on a stool, 108626 girl front (her arm hides part of the first letter of wide prints), 108627 / 108629 backs (found Dec 29) | none |
| Comfort Colors 1717 (bp 706) | 98445 | 98446 | 98448 woman front | 110132 |
| Gildan 5000 (bp 6) | 102005 | 102006 | 101994 man front, 101990 man back, 101996 two women (best for women's roles) | 101998 |
| Toddler tee (bp 580 / provider 39) | 99201 | 99202 (plain back) | 99203 is a **boy** model (don't use on Big Sister) | 118963 |
| Youth sweatshirt (bp 1256) | 101396 | 120166? | not found yet (the camera range is wide and renders time out; retry) | – |

## Story photos for reveal listings (`story.py`, Nov 27, owner: "get creative")
The real shirt shown in the reveal moment, with no faked people:
- 11-gift-box: the folded shirt in a gift box with a to/from tag
- 12-group-chat: the news landing in a family chat, with the real shirt photo
- 13-family-set: the matching reveal shirts together

Configs are in `story-configs/`. Build them for every family-reveal listing: Grandma, Grandpa, Aunt, Uncle, and Big Brother/Sister/Cousin.

## Front-only shirts
Set `"front_only": true` and `cams.plain_back` in the config: slide 03 shows a second colour and slide 04 reads "Printed on the front" with the plain back, so the pack never claims a back print the shirt doesn't have (Dec 9).

## Items with a name, and pairs (Dec 31)
- `"name_card"` in the config adds 11-name (the name up close) and 12-how ("How to add her name"). The letter limit on the card must match the field in Printify. Examples: `configs/toddler-sweatshirt-big-sister-name.json`, `configs/toddler-tee-big-brother-name.json`. Build the pack only after the field is on, so the photos show the final name size.
- `"video_order"` picks the video's slides; `"both_square"` and `"first_scale"` suit sweatshirts.
- `pair.py` puts two Printify fronts side by side with "Each shirt sold separately".

## Model-photo mix (owner, Dec 9)
**Model-photo mix (owner decision, Dec 9; recorded by Archie Dec 10 from Mack's HQ line because the Mac's commit couldn't push):** Etsy adult listings lead with **Printify's real on-model shot**, then a chest close-up and the back. Print-checked AI lifestyle scenes (e.g. Grandma, Black Lab Mama) may fill photo slots **2–6, never first**, and the description then carries one line saying some lifestyle photos were made with AI tools. Keep at least 3 real Printify renders. Social: rotate Printify model shots and AI scenes weekly, with 1+ worn pin a week. First listings done Dec 9: Room Parent, Black Lab Mama, Grandma crewneck (republish these with images:false).

## Rules
- **Sibling listings (big or little brother, sister, cousin): no AI scenes at all (owner, Dec 28).** Real Printify photos only, in every slot and in the video. This beats the mix rule below.
- **Mix model photos (owner, Dec 9: "keep things fresh by mixing it up").** Every shirt listing carries a mix of (a) Printify's real on-model shot for the blank (table above) and (b) print-checked AI scenes of the shirt being worn (`social/ai-scenes/`, e.g. Grandma, Black Lab Mama).
  - Photo 1 for adult listings with young-adult buyers: the Printify on-model shot, paired with a zoomed chest-print close-up and the back.
  - AI scenes go in slots 2–6, never first, and only after Archie's print check passes (wording, fonts, hands, every dog a black lab). Add to the description: "Some lifestyle photos were made with AI tools; the printed design is shown exactly as it prints." Keep at least 3 real Printify renders in every listing.
  - Grandma/Grandpa listings: older-looking AI scenes are the model shots (Printify's young models still never go on them).
  - Rotate which model photo leads every couple of weeks so the listing looks fresh; log each swap in `hawk/change-tracker.md`.
- **Models must fit the buyer (owner, Nov 27).** Printify's on-model shots show young adults, so never use them for Grandma or Grandpa listings ("these women are not grandma aged"). Use product-only shots instead: Gildan 102004 chair, 127735 flat lay, 102003 hanger, 102001 folded. Kids' models are fine on kids' sizes.
- Honest dates only ("Order by Dec 8 for Christmas delivery in the US" until Dec 8, then switch `order_line`).
- Rebuild a pack when its art changes. Once a pack is uploaded, Printify republishes use `images: false`.
- Daily (Bob, from Nov 26): build packs for up to 3 live listings, in this order: the listings Etsy flagged, reveal and family shirts, Comfort Colors tees, then the rest.
