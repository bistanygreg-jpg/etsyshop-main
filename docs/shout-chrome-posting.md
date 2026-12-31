# Shout: posting through Chrome (runs on the owner's Mac)

**Owner, Dec 22 2026: Muse handles all Meta activity (Instagram, Facebook, Messenger, Meta Business Suite). Do not post, schedule, comment, reply or check inboxes there, including through Metricool; this overrides anything below or in any other file. TikTok, Pinterest and Etsy stay with our team.**

**Owner, Dec 22 2026: one scheduled run.** Mack's daily run in the Milestone and Meaning project (1:12 PM ET) starts every other agent. Order, days and job files: `docs/mack-daily-run.md`. No agent has its own schedule any more, in the cloud or on the Mac, and no one creates another one. Any older time, "workspace session" or separate run named below is history.

The "Job steps" below are still the how-to for the browser steps; `docs/team-run/browser.md` says which ones run and when.

> **NEW, Dec 10 onward: FULL SHOP REFRESH (job step 1c, `listings/shop-refresh-2026-12.md`).** Owner, Dec 9: refresh the whole shop and every listing, 0-view listings first, for the turn from Christmas into the new season. Do it every run until every listing is done.

> **TOP PRIORITY (Dec 7): find the Complete Bundle link.** The cloud can't open Etsy (it returns 403 to servers). In Etsy Shop Manager → Listings, search "bundle" and open the **Complete Christmas Printables Bundle** ($19.99: Mega Bundle + Elf Letters + Countdown + Scavenger Hunt + Wish List). Copy its public link (etsy.com/listing/<number>) and post it as one HQ feed line: "Complete Bundle link: <url> (status: active / draft / not found, price $__)". If it's active, also save one native Pinterest pin from that listing URL (Pinterest → Create Pin → "Save from URL", pick the listing's first photo) to the board Milestone & Meaning, title "Christmas Printables Bundle for Kids: Christmas Eve Box, Elf Letters, Countdown", description: "Every Christmas printable we make in one download: the 13-page Christmas Eve box set, elf letters, a Christmas countdown, a scavenger hunt and a kids' wish list. Fillable PDFs, print at home, US Letter + A4. AI design tools were used in creating this design." Turn on Pinterest's AI label. If it isn't listed or is a draft, say so on HQ and don't publish anything. (Done Dec 6: the first Printify order is in production.)


**Owner decision, Nov 8, 2026:** Shout posts the hand-post packs itself through Claude in Chrome, using the owner's existing logins. The owner doesn't post anything by hand.

**Why it runs on the Mac:** Claude in Chrome drives the Chrome browser on the owner's computer. Cloud sessions, including the team workspace, can't reach it. This one job is therefore a **scheduled task in the Claude desktop app on the Mac**. Every other agent stays in the cloud.

**Requirements:** the Mac is awake, Chrome is open with the Claude extension connected, and Chrome is signed in to Meta Business Suite (Instagram and Facebook) and TikTok.

## Scheduled task in the Claude desktop app (updated Nov 24, 2026)

- **Name:** Mac Chrome agent (was "Shout: daily Chrome posting")
- **Schedule:** daily at 11:47 AM ET
- **Prompt (paste once, short on purpose):** the job reads its real instructions, the "Job steps" section below, from the repo on every run, so the team can add tasks without the owner pasting again.

---
You are the Mac Chrome agent for the Etsy shop Milestone & Meaning (shop name MilestoneAndMeaning). You run unattended on the owner's Mac, in their signed-in Chrome. Each run, first open https://raw.githubusercontent.com/bistanygreg-jpg/etsyshop-main/claude/focused-dirac-hd5erf/docs/shout-chrome-posting.md and follow its "Job steps" section exactly, from top to bottom. Hard limits that override that file: never spend money or turn on anything paid; never delete or unpublish anything; never change passwords, payment, bank or account settings; never work around a login, 2-step or security check (stop and leave one HQ to-do instead); never share personal or customer data outside Etsy.
---

**Owner, Dec 23: Milo (Muse) runs TikTok @milestonemeaning. Skip every step below that posts, comments or reads on that account.**

## Job steps (read by the Mac job on every run; the cloud agents keep this section current)

0c. **Personalization pilot (owner-approved Dec 6), do once, after the TODAY FIRST items.** In Printify (Products), open **"Personalized Big Sister Sweatshirt Toddler…"** (product id 6b15a62cd3cf4df8eb0e64e8, an unpublished draft) → Edit design → **Front**:
   1. Add a **text layer** "Mia": an italic serif (Fraunces if listed, else Playfair Display Italic or the closest italic serif), colour **#8D1B1B**, centred under the green line beneath SISTER, about half the height of the SISTER letters. Turn on **Personalization** for it: label "Name", max **12** characters.
   2. Add a second **text layer** "EST. 2027": a bold condensed sans (Barlow Condensed, Oswald or similar), colour **#204D39**, wide letter-spacing, centred below the name. Personalization on: label "Year line", max **10** characters, default "EST. 2027".
   3. Type "Alexandria" into the name layer to check it fits inside the print area (shrink-to-fit if offered), then set it back to "Mia". Save.
   4. **Publish it to Etsy** (this is that day's 1 new listing; Bob skips his own publish on a day this happens). Check the Etsy listing shows the personalization box.
   5. One HQ feed line with the Etsy link. If Printify doesn't offer Personalization for this product or the editor blocks you, stop, leave it unpublished and report on HQ. Never edit the live Big Sister listing 4617297824.

0b. **TikTok + Reels (from Dec 4): post only from packs named `social/TIKTOK_*_pack.md` with status READY TO POST and a gate log of 8/8** (built by Reel to `social/tiktok-standard.md`). Current: `social/TIKTOK_reels-v2_pack.md` (first post today, Dec 4, 6 PM). The older `wk-dec2-tiktok-native` pack is superseded; don't post it. Follow `docs/OPERATING_PLAN.md`.
0a2. **Gift guide scenes (owner, Dec 7), every run until done:** `social/ai-scenes/GIFT_GUIDE_job.md` (**Grandma done; do row 8, the dog mom scene, next: owner's priority**): each Society tee worn in its moment (soup, puzzle, thrift aisles, sourdough, night shift, cookie swap, teacher snow day, dog mom mudroom), Leonardo free credits only, continue from the last row done. Login page = stop and one HQ feed line, no owner to-do.
0a. **Leonardo AI scenes: READY (owner logged in Dec 4).** Do `social/ai-scenes/LEONARDO_job.md` this run, after the TODAY FIRST items: 4 Black Lab Mama scenes, free credits only, never buy. Upload them through the link on HQ to-do `t-leonardo-mac-dec3`, then one HQ feed line.
0. **Before step 1: if `listings/etsy-upload-queue.md` has a "TODAY FIRST" section, do it first, in order (added Dec 1; the owner said time is short). Then continue with the steps below.**

**Owner rules:** the owner taps approve only for new spending (Nov 24). Everything else is the agents' job. TikTok goes first, since it's about 96% of our reach.

0. **Setup.** Load the Chrome tools in one ToolSearch call: tabs_context_mcp, tabs_create_mcp, navigate, computer, read_page, form_input, tabs_close_mcp, plus the upload tool. Call tabs_context_mcp first, then work in new tabs. HQ is https://claude.ai/artifact/QGJopFL731DnaQX5DuNHpY (collections feed, todo, shop, agents).

**TikTok has TWO accounts in this Chrome (owner, Nov 24):** **@milestonemeaning** (Milestone & Meaning) and the **Mixtape Mercantile** account (a separate brand). Before every TikTok upload, comment or reply, check the account name shown in TikTok Studio's top-right profile menu. Switch with that menu's account switcher when it's wrong, and check again after switching. Never post one brand's content on the other's account. If you can't tell which account is active, stop TikTok for this run and leave one HQ to-do. At the end of each run, switch back to @milestonemeaning.

**Catch-up rule (Archie, Nov 27):** if a run was missed, any row from READY packs whose date has passed and isn't live yet (check the profile and scheduled lists) is posted at the next run, oldest first. That's at most 1 catch-up per network per run, on top of today's rows, and never a duplicate. For Mixtape, post the oldest unposted row.

**"NOW" rows:** any pack row whose time says NOW is posted immediately (Post, not Schedule) at the start of the run, before anything else, and only once: check the account's profile first and skip it if it's already live.

1. **Post the packs (daily).**
   - Read the newest `social/wk-*-pack*/SHOUT_*_campaign.md` files on the branch at https://github.com/bistanygreg-jpg/etsyshop-main/tree/claude/focused-dirac-hd5erf/social. Files download from raw.githubusercontent.com.
   - **TODAY Tue Dec 8 (last shirt order day): Grandma gift-guide card** `social/ai-scenes/gift-guide/grandma/POST.md`: post it to Instagram + Facebook and pin it this run (counts toward today's IG/FB posts; if the 2-a-day cap is hit, it replaces the 6 PM reveal Reel's slot only if that Reel didn't schedule).
   - **Moments posts (Dec 9, 11, 12, 13):** `social/wk-dec7-moments/SHOUT_moments_campaign.md`: the story TikTok (Fri Dec 11 10 AM) and IG/FB Reel (Sun Dec 13 12 PM), plus 2 native Pinterest pins on a new board "Little Moments Worth Keeping" (Dec 9 and Dec 12, 1 PM).
   - **ZOOM IN! posts (Dec 7, 9, 10):** `social/wk-dec7-zoomin/SHOUT_zoom-in_campaign.md`, single-image IG+FB feed posts at the times listed.
   - **Week Dec 7–13 IG/FB:** `social/wk-dec7-plan/SHOUT_wk-dec7_campaign.md` §3 (Dec 8 6 PM reveal cross-post, Dec 9 Black Lab Mama AI carousel with Meta's AI label ON, Dec 13 Wish List cross-post). Its Pinterest rows are Metricool's; don't post them.
   - Post or schedule every item dated today or tomorrow from packs marked READY TO POST or APPROVED; a "WAITING" pack counts as ready unless its HQ card was rejected.
   - Avoid duplicates: check the HQ feed for "scheduled" lines, Meta Business Suite Planner, TikTok Studio's scheduled list and Pinterest's scheduled pins first.
   - **TikTok** (TikTok Studio, the account must be @milestonemeaning): schedule at the listed time. Videos upload as MP4; slides use `slide-N.jpg` in photo mode. Turn on "AI-generated content". Add a sound from the app's commercial library at about 20% volume when the pack asks for one.
   - **Instagram and Facebook** (Meta Business Suite, Planner, Create post): use the hidden-file-input upload fix below; put the AI line in the caption.
   - **Pinterest:** Create Pin, "Publish at a later date", with the board, title, description and Etsy link exactly as written.
   - **Big Cousin pins: DONE via Metricool (Dec 3). Skip; do not schedule any in Pinterest.**
   - Use the captions exactly as written. One or two posts per network per day at most.

1b. **Mixtape Mercantile TikTok (daily).**
   - Read the newest `mixtape/wk-*-pack/MIXTAPE_*_pack.md` on the branch.
   - **Where (from Dec 7): Mixtape runs in the Claude desktop app's built-in browser** (load the built-in-browser skill; tools `mcp__Claude_Browser__*`), which keeps its own saved logins. Chrome stays on @milestonemeaning and is never switched to Mixtape. If the built-in browser can't be used in this run, or it shows a TikTok or Seller Center login page, don't sign in and don't switch Chrome: post one HQ feed line "Mixtape browser not signed in, Mixtape skipped" and carry on with everything else. **No owner to-do: the owner has no role in this process (Dec 7).**
   - **Product links:** on the first run in the built-in browser, check whether the TikTok Studio upload page offers "Add link → Product" for the Mixtape account. If it does, tag the product named in the pack row. If not, post without a link (the profile's Shop tab shows the products) and note it once on HQ.
   - Switch to the Mixtape Mercantile account, then post every row due today (see the pack for how), with the caption exactly as written and "AI-generated content" on, plus a commercial-library sound at the volumes given.
   - **From Dec 28: use only `mixtape/wk-dec28-pack/MIXTAPE_wk-dec28_pack.md`.** It puts all 11 waiting videos in one numbered order: post the lowest number that isn't live yet, one a day, whatever the date. It replaces the calendars in the older packs. Never post `vcr-timer` or `christmas-eve-awake` before next December.
   - (History) **Dec 14–20 (`mixtape/wk-dec14-pack/MIXTAPE_wk-dec14_pack.md`): 4 new nostalgia videos on Mon, Wed, Fri and Sun. On Tue, Thu and Sat, post any wk-dec7 video that is still unposted, oldest first.** Same rules: no products, voice built in, AI label on.
   - (History) **Dec 7–13 (`mixtape/wk-dec7-pack`): the hold is lifted for the 4 nostalgia rows only** (fully animated, no products, voice baked in: add no sound). Shoppable rows stay off until real footage exists. If TikTok shows any new Shop violation, stop and report on HQ.
   - **Product link is required on every product row (owner, Nov 29: "How do we get all these posts linked to the product?").** Before pressing Post, add the product with "Add link → Product" and pick the exact product named in the pack. Check the preview shows the orange "Shop · <product>" bar. If the option is missing or the product isn't in the picker, do NOT post that row; leave one HQ to-do saying which product was missing. Nostalgia rows (product "none") post without a link.
   - **One-time link audit (next run after Nov 29):** open each live Mixtape video and note whether it shows the "Shop · …" bar. For any video without it, open its "…" menu and look for an option to add or edit a product link; use it only if TikTok offers it (never delete or repost a video). Log one HQ feed line: "Mixtape links: linked = …; not linked = …; edit option offered: yes/no".
   - Pin the brand intro to the profile once it's live.
   - Then do that file's "Getting traction" steps: pin the question comment, reply to genuine comments, add 5–10 specific comments on other people's 90s-nostalgia videos (no links, no repeats, no self-promotion), and log the results.
   - Switch back to @milestonemeaning when done.

1c. **FULL SHOP REFRESH (owner, Dec 9; starts the Dec 10 run, every run until done). Do it right after the TODAY FIRST items and step 1's posts, before step 2.** Follow `listings/shop-refresh-2026-12.md` exactly. In short: in Etsy Shop Manager, rewrite titles, 13 tags, attributes and the first two description lines in natural, shopper-friendly language from Hawk's and Reach's research, checking tags against Etsy's own search autocomplete. Pivot each listing to the next season (New Year, winter, Valentine's, 100th day of school, year-round gifts). Keep Christmas printables on "last minute, instant download" until Dec 24. **From the first run on or after Tue Dec 15, apply the exact tag swaps in `listings/last-minute-seo-2026-12.md` to the Christmas printables (check each in autocomplete, or in Marketplace Insights if searches are left), and undo them on the first run on or after Dec 25.** **Do the 0-view listings first** (Stats → last 30 days → listings sorted by views), then by the file's group order. **On the first run, also refresh the shop itself:** shop title, announcement, sections and the 4 featured listings. Never change prices, designs, the About section or account settings, and don't touch the 2 toddler sweatshirts that sold. Up to about 45 minutes a run. **Finish with one HQ feed doc: "Shop refresh <date>: …" including every edited Printify listing's new title and tags, one line each** (Penny copies them into Printify).

1d. **eBay CHANNEL PILOT (owner, Dec 9). Start only after step 1c is finished for every listing and Penny has copied the refreshed text into Printify.** Until then, skip this step. Follow `listings/ebay-channel-plan.md` exactly. In short: check for an eBay seller account (if there isn't one, post one HQ to-do for the owner and wait), record eBay's fees, connect Printify to eBay, have Penny reprice to the 20% floor, then list about 10 year-round physical products (golf prints, non-Christmas Society/Club shirts) with shipping on, so they can also appear on Facebook Marketplace through eBay's partnership. Any up-front fee needs an HQ approval card first. No printables, Christmas designs or Mixtape products. Up to about 30 minutes a run until the pilot is live.

2. **Etsy upload queue (daily; owner stats Nov 27: listing photos and videos are the top fix, so do at least 5 rows every run, oldest first).** Read `listings/etsy-upload-queue.md` on the branch. For each row whose status is "to do":
   - Open the listing in Etsy Shop Manager (Listings, then search for the listing ID, then Edit).
   - Add the photos and the video from the row's folder. Download them from raw.githubusercontent.com to the Mac's Downloads folder and attach them through the upload tool.
   - Set the photo order the row gives (the worn-hero photo first), then save.
   - Change nothing else: price, title, tags and description stay as they are unless the row says otherwise.
   - Add one feed line: "Etsy: updated photos on <listing>". The cloud agents mark the row done.

2b. **One-time fix, the next run after Nov 24 (Reach/Penny): narrow the CYBER26 sale to printables.** At 25% off, every shirt sells at or below cost (Reach brief Nov 24, §5), which breaks the owner's 20% margin rule.
   - Open Shop Manager, then Marketing, then Sales and discounts, then CYBER26. If it can be edited, change the selected listings to the digital printables only (every shirt, sweatshirt and golf print unticked). Keep the 25% and the dates. Save.
   - If Etsy won't let a running sale be edited, **do not end or delete it** (that would drop the printables out of Cyber Week). Leave it as it is and add one feed line saying so.
   - Add one feed line with the outcome: "Etsy: CYBER26 now printables only" or "Etsy: CYBER26 locked, left as is". Then mark the to-do `t-whole-shop-sale-nov24` done in HQ.

2c. **Removed Nov 29 (owner decision: leave Etsy Ads on).** Skip it. On Dec 8 the ads are narrowed to the Mega Bundle and Nice List Kit (owner to-do `t-ads-dec8`).

3. **Etsy stats for Hawk (Mondays and Thursdays, owner's action plan Dec 1; and any day the HQ shop doc is more than 7 days old).** On Thursdays, read the last 7 days the same way and add, per listing in the top 10 by views: visits, views, favourites and orders, plus the traffic-source split (Etsy search, Etsy app, Google/Marketing & SEO, direct, social, ads). Also note **which listing Google visitors land on** (Stats → Traffic sources → click Google / Marketing & SEO to see listings).
   - Also note the views and favourites for each printable listing (Stats, then Listings, sorted by views), so Reach can keep the per-printable scorecard.
   - In Shop Manager, open Stats for the last 7 days and read visits, views, orders, revenue, conversion rate and traffic sources (with the social breakdown), plus the top 5 listings by visits.
   - From Marketing, read Etsy Ads (views, clicks, spend, orders).
   - **Money out (owner, Dec 9: net profit):** Shop Manager → Finances → Payment account: read the last 7 days of fees (listing, transaction, processing, offsite ads) and Etsy Ads spend as totals; also Pinterest Ads spend in Pinterest Ads Manager if a campaign is on. Put them in the same HQ doc as "Fees <date>: listing $x · transaction $x · processing $x · offsite ads $x · Etsy Ads $x · Pinterest Ads $x". Read only; no buyer details.
   - From Marketing, then Sales and discounts, check which sale is running (CYBER26 ends Dec 2; HOLIDAY20 printables-only Dec 15–23).
   - Write all of it into one HQ feed doc ("Etsy stats <date>: …"). Read only: change nothing.

3c. **TikTok trend check (Mondays, owner approved Nov 30; read only, free).** In Chrome, open TikTok Creative Center's free "Top products" page (https://ads.tiktok.com/business/creativecenter/top-products/pc/en). Set region United States, last 7 days, and look at the apparel categories (T-shirts, sweatshirts/hoodies, womenswear, menswear). Note the top 10 products: product name, category, and any rising theme you can see (e.g. "90s", "Christmas", "pickleball", "nurse"). Also open "Trends → Hashtags", filtered to apparel or lifestyle, and note 5 rising hashtags. Write it all into one HQ feed doc: "TikTok trends <date>: …". Change nothing and buy nothing. If the page asks to sign up, pay, or confirm an account, stop and leave one HQ to-do instead.

3e. **Etsy bestseller read for Reach: 100 products a day (daily, read only; owner Dec 9: "what's top selling that day", "search of 100 products").** In Chrome, run the 5 phrases on the "Tomorrow's searches" line of `research/daily-pick.md` (if missing: "christmas printable kids", "valentines classroom cards", "funny womens shirt", "comfort colors shirt", "new year printable"). For **each phrase read the first 20 organic listings (skip anything marked "Ad"; scroll or open page 2 to reach 20), so 100 products in all.** Read the page as text (get_page_text / read_page) rather than screenshots, so it's quick. For each listing note: short title, price (and sale price), shop name, and every demand signal Etsy shows: "Bestseller", "Popular now", "Etsy's Pick", "In N carts", "N people bought this in the last 24 hours", star rating and review count, "Star Seller". Also note, per listing, the **market cues** Reach turns into recommendations: what the **first photo** shows (flat lay, real model, AI model, mockup on plain background, lifestyle scene, text overlay, video badge), the **design style** (serif / script / varsity / bold sans, colours, front-only or back print), **offer cues** (% off sale, "Free shipping", "Personalized", bundle / "X pages", "Digital download"), and the **title pattern** (first 4–5 words). Keep each cue to a few words.
   - Write **one HQ feed doc** "Etsy bestsellers <date> (100)": first a **Top 15** line ranked by strongest signal (bought in 24 h > in carts > Bestseller badge > reviews), then all 100 rows as compact lines `phrase | title | price | signals | photo | style | offer`.
   - Change nothing, buy nothing, favourite nothing, add nothing to the cart. If Etsy shows a bot check or sign-in wall, stop and say how many you got.

3d. **TikTok Shop health check (daily, read only; added Nov 30 after 2 unnoticed violations).** In the built-in browser (Mixtape), in TikTok Seller Center or TikTok Studio, open Account health / Violations (TikTok Shop tab). Add one HQ feed line with the total points, any new violation (date, reason, which video) and anything under "Creator health enforcements". If there's a new violation, also add one HQ to-do for the owner. Never appeal, delete or change anything.

3f. **Marketplace Insights keyword check (owner, Dec 10; read only, free).** Shop Manager → Stats → Marketplace Insights (desktop only; Etsy allows about 15 searches a week, so use them on purpose). **During the shop refresh:** before writing a listing's title and tags in step 1c, look up its 2–3 main phrases and pick the wording with the most searches relative to listings (Etsy shows both for the last 30 days, plus "Similar terms" and "Exploratory ideas"). Spend the rest on Reach's pending phrases in `research/market/keywords.md` (a "Check in Insights" line, if any). Write each result to `research/market/insights-YYYY-MM-DD.md` (phrase, searches, listings, top 3 similar terms) and push. One HQ feed line: "Insights <date>: N phrases checked". Never copy another seller's wording.

4. **Orders check (daily).** In Shop Manager Orders, count new orders since the last run. Add one HQ feed line with the count and the listings sold, but no buyer names or addresses. Printify fulfils the shirts automatically, and digital downloads are automatic.

5. **Comments and messages (daily).**
   - Read new comments and DMs in TikTok Studio, the Meta Business Suite Inbox and Etsy Messages.
   - Reply yourself to simple friendly comments and product questions, using `social/engagement/reply-templates.md`. Keep replies short, warm and factual.
   - Don't reply to complaints, refund or order problems, anything about a buyer's personal details, or anything you're unsure of. Put those in one HQ to-do, "Messages for the owner <date>", and leave them unanswered.
   - Never DM first and skip spam.

5c. **Humor pins (daily from Dec 10, owner):** post the day's row from `social/humor-pins/HUMOR_pins_job.md` on Pinterest (native, in Chrome) and the Facebook Page at 8 PM ET. One HQ feed line.

5b. **Since Dec 31 Milo does the TikTok @milestonemeaning, Instagram and Facebook compliments (`docs/muse-tasks.md`). Here, do only the Pinterest saves and the Mixtape comments.** Older text: **Compliment campaign (daily, from Dec 7; owner request Dec 6). ⚠️ NO LINKS in any comment, ever (Dec 10 check: 2 Instagram comments carried links; that reads as spam and risks the account). Aim for the full daily count (10, 15 from Dec 14), not 4. TikTok @milestonemeaning: start with the "kids achievement" search, filter Date posted: This week, and work down the list in order (owner, Dec 9; rules in the campaign file's "TikTok priority search" section).** Follow `social/engagement/compliment-campaign.md` exactly: up to 10 genuine, post-specific compliments per account per run this week on Instagram and TikTok @milestonemeaning, **5 on Facebook as the Page** (other Pages' public posts only, no Groups), and **10 Pinterest saves** of other creators' relevant pins to our boards (Mixtape keeps its own 5), 15 from Dec 14 if no warnings, spaced 45–60 s apart, no links and no selling. Stop on that account for 48 h at the first "action blocked" type warning and report it on HQ. Log the counts on HQ.

6. **Stop, don't guess.** If a login or 2-step check appears, a site asks for permission, a dialog blocks the page, or a step fails twice: stop that task, leave one HQ to-do (update the existing sign-in to-do if there is one), and carry on with the other tasks.

7. **Finish.** Close your tabs. Post one HQ feed doc summing up the run (posts scheduled, Etsy updates, stats, orders, replies), and update agents/shout (state, task, next, updatedAt).

## Notes

- **Metricool backup (from Dec 1):** posts already booked in Metricool are listed in each pack's "Already in Metricool" table. Never post those again; do the pack's IG/FB rows instead.

- Instagram, Facebook and TikTok don't allow automated posting tools in general, and they can rate-limit or flag accounts for activity that looks automated. Scheduling a few posts a day through their own schedulers is low risk, but it isn't zero. Keep the volume to one or two posts per network per day.
- Pinterest was added to this job on Nov 12, 2026, for the Metricool fallback pins.
- **Image upload fix (Mac Shout, Nov 17):** Meta Business Suite's "Add photo/video" opens a native file picker that the Chrome tools can't drive. What works is to capture the hidden file input and attach the images with the upload tool. Use this every run.
- Meta's composer offers no AI-label toggle, so put the "Designs made with AI design tools" line in the caption. TikTok's "AI-generated content" toggle is available; turn it on.
