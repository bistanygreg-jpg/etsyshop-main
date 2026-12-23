# Etsy's own search rules, and what we do about them

Source: Etsy Seller Handbook, "The Ultimate Guide to Etsy Search" and 5 of its linked articles (dated "as of August 2025"). Read in the owner's Chrome on 2026-12-11. The owner added it to the SEO strategy on 2026-12-11. This is our paraphrase, not Etsy's text.

Penny follows it in the daily routine (`docs/team-run/etsy-search.md`). Hawk checks it on Mondays.

## How Etsy search works (two steps)
1. **Matching.** Etsy compares the shopper's search with a listing's title, tags, category, attributes, description, first photo and reviews. A listing that doesn't match never shows up, however good it is.
2. **Ranking.** Etsy then orders the matches by:
   - **Relevance.** Exact matches to the search phrase can rank higher.
   - **Listing quality.** Several good photos, a return policy, and the shipping price. From Oct 1, US listings with shipping under $6 are prioritized, with some exceptions.
   - **Engagement.** Clicks, favorites and purchases from search raise a listing's rank for that search.
   - **Customer service** over the last 3 months: review average, first replies within 48 h, on-time shipping with tracking, and cases.
   - **Shop quality.** Shop icon, policies, About section.
   - **Recency.** New listings get a short boost; renewed listings get a smaller one. Etsy says renewing just for the boost doesn't work.
   - **The shopper's own habits.** Etsy personalizes results.
3. **What has no effect.** Etsy Plus, Star Seller and Etsy Ads don't change organic rank. (Star Seller still builds trust with buyers.)
4. **Don't search for our own listings to check rank.** Results differ per shopper, so the check is meaningless. Use Stats instead.

## Rules for every listing

### Tags
- Use all 13 tags.
- Each tag is a **multi-word phrase**, 20 characters or fewer. No single words.
- No two tags may repeat each other. "Big sister shirt" and "big sister tee" waste a slot.
- Don't make a tag that only repeats the **category or an attribute value**. Those already work as tags. Put the word inside a longer phrase instead.
- Prefer **long-tail** phrases, which have fewer searches but convert better. Example: "santa letter kit kids" over "santa letter".
- Mix four kinds of tag: what it is, how it's made or personalized, who it's for ("gift for new grandma"), and the occasion.
- No deliberate misspellings, no plurals-only variants (Etsy matches root words), and no other languages.
- Etsy's test: if nobody would type the phrase into Google, it isn't a tag.

### Category and attributes
- Choose the **most specific subcategory**. The listing also shows in every category above it.
- Fill **every attribute that applies**, even a broad one: Primary and Secondary color, Holiday, Occasion, Graphic, Materials and so on. Each attribute works like a tag. Choose the closest option even if it isn't our own word for it.

### Title
- Keep it **short, clear and readable**: what the item is comes first, plus what makes it special. Shoppers on mobile see only the first few words.
- **Don't write keyword lists** separated by commas or pipes. Etsy's guide uses exactly that as its "before" (bad) example, and many of our titles look like it. Word order doesn't change rank, but a clear title gets more clicks, and clicks do.
- Etsy's style example: "Personalized 100% Cotton Dad T-Shirt: Custom Kids' Names S-XL".

### Description
- Put the key phrases in the **first 1–2 sentences**, written as natural sentences in our brand voice.
- Don't copy the title or list keywords.
- Then the facts: sizes, what's included, how to order. End with the story.

### Photos
- **First photo:** one clear item, sharp and well lit. **No collage, no "your text here" placeholder.** It is the search thumbnail.
- Recommended size: **2,000 px on the shortest side**. Note: Printify's camera renders come at 1,200 px. Prefer larger renders or Bob's 2,000 px pack images for the first photo.
- Use **all photo slots** (10 or more): in use, on a model, details, scale, size chart.

### Price, shipping and offers
- Shoppers compare prices in the results, so keep a spread of price points.
- **Shipping under $6 (US) is prioritized in search.** Etsy suggests moving part of the shipping cost into the item price and keeping the total the same.
- A sale or free shipping shows on the search card and puts the listing in the "On sale" and free-shipping filters.

### Shop and service (Cora and Tally help here)
- Answer the first message in every thread within **48 h**.
- Ship on time with tracking.
- Avoid cases.
- Ask for nothing that breaks Etsy's review rules.
- Keep the shop icon, About section and Etsy's **shop policies template** filled in. Etsy says policies help search placement.

### Keep adjusting
- SEO isn't set-and-forget. Check Stats regularly. Refresh tags and titles on low-traffic listings, using phrases from the best performers, and refresh before each season or major holiday.
- The Stats traffic page can show the search terms that brought visitors. Read them when Etsy shows them.

## What changes for us
1. **The audit script checks 4 more things** (`tools/seo/etsy_listing_audit.js`): single-word tags, repeated tags, tags that only repeat an attribute, and keyword-list titles (over 90 characters or 4+ comma or pipe sections).
2. **Title rewrite, slowly.** Rewrite at most 3 keyword-list titles a day into a short, readable title in Etsy's style. Keep the strongest phrases, and move the dropped phrases into tags or the first description sentence. Log each rewrite in `logs/seo-log.md` and track views for 14 days before rewriting more of the same type.
3. **Description first lines.** When editing a listing, make the first 1–2 sentences a natural sentence that uses its top phrases.
4. **First-photo check.** No collage first, and the first photo is at least 2,000 px where a larger render exists. On the shirts edited Dec 9, the Printify model shot used as photo 1 is 1,200 px: Bob replaces it with a 2,000 px version when one is available.
5. **Shipping under $6.** Penny checks which US shirt and poster listings show $6 or more for shipping. The routine may not change prices, so this goes to the owner as a decision card (shipping into price, same total).
6. **Shop basics.** Once a check: shop icon, About and the policies template. Cora keeps first replies under 48 h.
7. **Don't renew listings to get the recency boost.** This matches our existing rule.
