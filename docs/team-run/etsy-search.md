# Etsy search upkeep (Penny daily, Hawk on Mondays)

Runs in step 11 of Mack's run, in Claude in Chrome. It replaces the Mac's `docs/seo-daily-routine.md`. Rules for every edit: `docs/seo-etsy-search-guide.md`.

**Limits:** at most 10 listing edits a day, counting the shop refresh (step 1c of `docs/shout-chrome-posting.md`). Never touch price, sales, ads, renewals or new listings. Write "n/a" for a number Etsy doesn't show.

**Focus, Dec 29 to Jan 11 (after the owner's SEO question, Dec 28):** use the day's title and tag edits on the big or little sister, brother and cousin listings first. Type the phrase into Etsy search before you use it and pick narrow ones where small shops show on page 1. After 14 days, read that listing's Etsy search visits: if there are none, give it a different main phrase; if there are some, leave the title alone. Don't touch a title again inside its 14 days (the four changed Dec 28 and 4618717339 are next due Jan 11), or we can't tell what worked. Etsy search brought only 3 visits from Nov 29 to Dec 28, so this is the number to move.

## Every day (Penny)

1. **Stats line.** Shop Manager > Stats: visits today, visits and orders for the last 7 days, and visits from Etsy search, social, direct and ads. Add one row to `hawk/seo-log.md`.
2. **HQ Channels tab** (HQ slug and `ifVersion` as in `docs/mack-daily-run.md`). Only real reads; leave out a day that wasn't read.
   - `channels/etsy`: add or update `{date, visits, views}` in `traffic.days` for yesterday and today. Views are the sum of the Views column in the listings table.
   - `channels/ebay`: views today = total views on ebay.com/mys/active minus `traffic.total`, only if `traffic.totalDate` is yesterday. Otherwise save the total and skip the day.
3. **Audit.** Run `tools/seo/etsy_listing_audit.js` (instructions inside; it only reads). Fix hard gaps first: fewer than 13 tags, a seasonal listing with no Holiday, a wrong material, single-word or repeated tags.
4. **Then, inside the 10 edits:** up to 3 keyword-list titles, up to 5 tag swaps, and blank Graphic or Primary color fields.
5. **Phrases.** Type 3 buyer phrases into Etsy search and note the autocomplete suggestions in the log. Use Marketplace Insights (step 3f, about 15 searches a week, so 2 a day) for Reach's pending phrases. Save those to `research/market/insights-YYYY-MM-DD.md`.
6. **New listing gate.** Check Holiday, Graphic and Materials on anything Bob published today.
7. Re-read each listing after saving. Log each change in `hawk/change-tracker.md`; judge a title after 14 days.

Work 6 to 8 weeks ahead: New Year and 100 Days of School now, Valentine's from Jan 1, Easter from Feb 1.

## Every Monday (Hawk, inside step 12; from the browser's reads and the audit)

- First photos: flag collages and photos under 2,000 px on the short side for Bob.
- Shipping: list US listings that charge $6 or more. A price or shipping change is the owner's call.
- Service: first replies within 48 hours, on-time shipping, open cases.
- Views per listing against last week. Five listings with views but no favourites go to Bob or Penny for a photo or title fix. Five with no views go to Penny for tags and title.
- Say whether visits from Etsy search moved.
