# Validation batch, Dec 22, 2026 (owner ask: new products, unpublished, to test demand)

**Nothing here is published. Do not publish from this folder without a test slot (max 2 open, `hawk/test-cards.md`).** The daily queue does not change.

- Artwork: `design/apparel-kit/validation1.html`. Drafts: `make_drafts.py` (never calls publish; stops if a price is under the 20% floor). Ids are in `created.json`.
- Printables: `design/printables/team-kits/` (`python3 build.py <outdir>`). The finished PDFs are in the project's shared files, not in this public repo. They stay unlisted under the Dec 13 rule (no new printables until one sells) unless the owner makes an exception.
- Overview: `contact-sheet.jpg` (flat artwork); `mockups.jpg` (Printify mockups).

**Order updated Dec 23 after Milo's buyer check** (`research/muse/2026-12-23-X-1223.md`). Rule: at least 3 different buyers asking earns a test slot; fewer waits. "Not checked" means the buyer check didn't cover it.

**Slots (max 2 open):** eBay closes Jan 4 and the Shoebox Parade Float Kit takes that slot Jan 5 (until its Feb 10 stop date at the latest). Parent vs teacher closes Jan 6, so the coach poster can start **Thu Jan 7** and would close Jan 21. These are earliest dates, not a publish order: each start still needs a free slot and that day's one-listing place in the queue.

| Order | Product | Price | Buyers asking | Earliest start |
|---|---|---|---|---|
| 1 | Sign-the-jersey coach poster | $34.99 / $44.99 | 3, passes | Jan 7 |
| 2 | Sign-the-jersey teammate poster | $34.99 / $44.99 | 3, passes | slot from Jan 21; season window Apr to May |
| Waits | Big Sister toddler sweatshirt, front only | $29.99 | 0 found (closed groups, not disproven) | was Jan 5; no date until 3 ask |
| Waits | Assistant Coach tee | $28.99 | 0 (1 post on the problem) | no date (season Jan to Mar) |
| Waits | Team Manager tee | $28.99 | 0 (limited coverage) | no date (season Jan to Feb) |
| Waits | Big Sister crest toddler tee (T39) | $26.99 | 0 found | no date |
| Waits | Big Cousin crest toddler tee (T40) | $26.99 | 0 found | no date |
| Waits | Folding Chair Society tee | $28.99 | not checked | no date (season Mar to May) |
| Waits | Gimme Committee golf tee (in place of T42) | $28.99 | not checked | no date (season Apr to Jun) |
| Waits | Rodeo Day kids tee (small regional test, Houston area, Feb 26) | $20.99 | not checked | no date; needs listing by late Jan to be useful |
| Hold | Soccer / basketball skill awards, ages 5 to 8; Team Manager Starter Kit | $4.99 each; $6.99 | awards 0; kit not checked | owner exception needed |

Both passes sit exactly at 3, and what those buyers paid is unverified, so the test is what shows whether it sells.

**Corrected Dec 24 (`research/muse/2026-12-24-R-1224.md`):** the two lists share one person, so they are 5 different people, not 6. The order stays. Coach gifts were asked for in March, May and October; player send-offs in March, April and September. A January coach poster test runs before that season, so weak numbers then are not a final answer.

Pass: 1 order, or 15 views and 2 favorites in 14 days. Kill: 15+ views with no favorite and no order. Under 5 views is a traffic problem, not a product answer.

Rubric (self-scored): concept 4-5, hierarchy 4-5, typography 4, craft 4, print-ready 4.

**Coach poster, market check Dec 24:** none of the first 20 results for "soccer coach gift from team" is a poster; badged items are engraved or named, median $16.24 against our $34.99. Etsy Insights rates the broad phrase "Very low" for conversion. The test stays; title it for the use ("team signed coach gift").

## Printable listing copy
**Soccer Skill Awards**: Soccer Award Certificates for Kids, U6 U8 Soccer Awards, Fillable Team Certificates, End of Season Printable, Coach Awards PDF
**Basketball Skill Awards**: Basketball Award Certificates for Kids, Youth Basketball Awards, Fillable Team Certificates, End of Season Printable, Coach PDF
What's inside (10 pages, Letter + A4): team sheet where each name typed once fills its certificate; 14 half-page awards that each name one thing the player did; 2 write-your-own awards; 8 backpack tags. Fills in free Adobe Acrobat Reader.
**Team Manager Starter Kit**: Team Manager Binder Printable, Team Mom Planner, Soccer Team Manager Kit, Snack Schedule, Roster Template, Fillable Youth Sports PDF
What's inside (8 pages, Letter + A4): first 30 days, who does what, roster (names carry to the snack and gift pages), schedule, snacks and helpers, coach gift fund, 7 ready messages, game and tournament day.
All three end with: "AI design tools were used in creating this design."

The kids' shoebox parade float printable is separate: the owner approved it as a one-off exception on Dec 22 (list by Jan 10), and another project thread is building it.

## Printify drafts (created Dec 22, all unpublished)
Every colour was checked front and back on Printify's real mockups (`mockups.jpg`). Worst margins include Etsy fees.

| Draft | Printify id | Worst margin |
|---|---|---|
| assistant-coach | 6b2b245db2fdf113dc0eedde | 21.3% |
| team-manager | 6b2b24620f0c2ed7140c01a9 | 21.3% |
| folding-chair | 6b2b24674393902cfc00a495 | 21.3% |
| gimme | 6b2b246d74b6fa6214001bc3 | 21.3% |
| rodeo-day | 6b2b247291eefeb935016b47 | 22.7% |
| sister-tee | 6b2b248191eefeb935016b54 | 22.0% |
| cousin-tee | 6b2b2486f9de63237b0db7df | 22.0% |
| sister-sweatshirt | 6b2b248af9de63237b0db7e0 | 23.0% |
| coach-poster | 6b2b248e864e3d8c7b067925 | 54.5% |
| teammate-poster | 6b2b249374b6fa6214001bf5 | 54.5% |

Fixed after the first mockups: chest prints enlarged, back prints enlarged and raised, a darker gold on the Bay and Sport Grey shirts, and more room under the golf flag.

**Before publishing a poster:** turn off Printify's `context-1`, `context-2` and `context-4` photos, which show Christmas decorations. `context-3` and `context-5` are season-free.

To change the art or placement: `node design/apparel-kit/render.js validation1.html <artdir>`, then `node products/validation/2026-12-22/render_posters.js <artdir>`, then `python3 products/validation/2026-12-22/make_drafts.py update <artdir>`. It skips anything already on a sales channel and never publishes.

## Lifestyle photos (Dec 22)
In the project's shared files, `product-validation-2026-12-22/lifestyle/`:
- **`warm/`: 10 AI scenes, one per draft (the owner asked for warm and inviting, not stock).** Leonardo made the people in blank shirts and the empty frames (free credits). Our real print file was then placed on top and every print was checked. Blank scenes and scripts are in `warm/source/`.
- The parent folder has 23 Printify model and room photos. The owner finds these canned, so use them only as extras.

House rules still apply: on Etsy, AI scenes go in slots 2 to 6, never photo 1, and the description says some lifestyle photos were made with AI tools. Posters are sold unframed; say so beside the framed scenes.
