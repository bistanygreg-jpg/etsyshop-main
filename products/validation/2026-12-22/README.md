# Validation batch, Dec 22, 2026 (owner ask: new products, unpublished, to test demand)

**Nothing here is published. Do not publish from this folder without a test slot (max 2 open, `hawk/test-cards.md`).** The daily queue does not change.

- Artwork: `design/apparel-kit/validation1.html`. Drafts: `make_drafts.py` (never calls publish; stops if a price is under the 20% floor). Ids land in `created.json` once it runs.
- Printables: `design/printables/team-kits/` (`python3 build.py <outdir>`). The finished PDFs are in the project's shared files, not in this public repo. They stay unlisted under the Dec 13 rule (no new printables until one sells) unless the owner makes an exception.
- Overview: `contact-sheet.jpg` (flat artwork, not product photos).

| Order | Product | Price | Test window |
|---|---|---|---|
| 1 | Sign-the-jersey coach poster | $34.99 / $44.99 | from Jan 5 |
| 2 | Big Sister toddler sweatshirt, front only | $29.99 | from Jan 5 |
| 3 | Assistant Coach tee | $28.99 | Jan to Mar |
| 4 | Team Manager tee | $28.99 | Jan to Feb |
| 5 | Big Sister crest toddler tee (T39) | $26.99 | after the sweatshirt reads |
| 6 | Folding Chair Society tee | $28.99 | Mar to May |
| 7 | Sign-the-jersey teammate poster | $34.99 / $44.99 | Apr to May |
| 8 | Gimme Committee golf tee (in place of T42) | $28.99 | Apr to Jun |
| 9 | Big Cousin crest toddler tee (T40) | $26.99 | any |
| 10 | Rodeo Day kids tee (small regional test, Houston area, Feb 26) | kids tee price, $20.99 | list by late Jan |
| Hold | Soccer / basketball skill awards, ages 5 to 8; Team Manager Starter Kit | $4.99 each; $6.99 | owner exception needed |

Pass: 1 order, or 15 views and 2 favorites in 14 days. Kill: 15+ views with no favorite and no order. Under 5 views is a traffic problem, not a product answer.

Rubric (self-scored, artwork only; redo the thumbnail line on the real Printify mockups): concept 4-5, hierarchy 4-5, typography 4, craft 4, print-ready 4.

## Printable listing copy
**Soccer Skill Awards**: Soccer Award Certificates for Kids, U6 U8 Soccer Awards, Fillable Team Certificates, End of Season Printable, Coach Awards PDF
**Basketball Skill Awards**: Basketball Award Certificates for Kids, Youth Basketball Awards, Fillable Team Certificates, End of Season Printable, Coach PDF
What's inside (10 pages, Letter + A4): team sheet where each name typed once fills its certificate; 14 half-page awards that each name one thing the player did; 2 write-your-own awards; 8 backpack tags. Fills in free Adobe Acrobat Reader.
**Team Manager Starter Kit**: Team Manager Binder Printable, Team Mom Planner, Soccer Team Manager Kit, Snack Schedule, Roster Template, Fillable Youth Sports PDF
What's inside (8 pages, Letter + A4): first 30 days, who does what, roster (names carry to the snack and gift pages), schedule, snacks and helpers, coach gift fund, 7 ready messages, game and tournament day.
All three end with: "AI design tools were used in creating this design."

The kids' shoebox parade float printable is separate: the owner approved it as a one-off exception on Dec 22 (list by Jan 10), and another project thread is building it.

## To create the Printify drafts
Run in a session on the **etsyshop-main** cloud environment, which holds the Printify key:
1. Render: `node design/apparel-kit/render.js validation1.html <artdir>` then `node products/validation/2026-12-22/render_posters.js <artdir>`
2. `python3 products/validation/2026-12-22/make_drafts.py create <artdir>`
3. Look at every real mockup, front and back, fix placement, and commit `created.json`. Do not publish.
