# Content inventory (kept by Archie)

Last checked: 2027-01-01 (newest entries at the bottom).

## By product

| Product | Assets we have | Where | Missing |
|---|---|---|---|
| Nice List Kit ($6.99) | Pins (5), IG carousel (7), IG story, vertical reel, TikTok photos (7) and mp4s (3), contact sheet | Dropbox `nice-list-kit/`; copies of the Metricool versions in `social/assets/metricool/` | none |
| Christmas Eve Mega Bundle ($12.99) | Pins (8), IG carousel (10), IG story, vertical reel, TikTok photos (8) and mp4s (3), contact sheet; mockup crops | Dropbox `christmas-eve-mega-bundle/`; `social/assets/crops/`; `social/carousel-trends/src/img/` | none |
| Kids' Christmas Wish List ($3.99) | IG post, FB image, TikTok mp4 | Dropbox `2026-Christmas/social-batch-01/` | a pin set and a carousel |
| Big Brother / Big Sister shirts | 1 text graphic (star badge); 3 TikTok slideshows | `social/assets/metricool/5990074724123993563.jpeg`; `social/tiktok/bigbro-*` | **real product photos** (waiting on Dropbox `shirts-and-posters/`); Etsy listing link |
| Golf course posters | 2 text graphics (flag, golf ball); 3 TikTok slideshows | `social/assets/metricool/17844548497389654577.jpeg`, `9666596862434131454.jpeg`; `social/tiktok/golf-*` | **real product photos**; Etsy listing link |
| Brand / profile | Profile pictures (3), FB covers (2), IG highlight covers (5), Pinterest board covers (3) | Dropbox `profile-assets/` | none |

## Campaign assets (generated, public in this repo)

| Campaign | Folder | Slides | Scheduled |
|---|---|---|---|
| Viral carousel trends | `social/carousel-trends/<name>/` | 7 carousels, 30 slides | Nov 9–21, 12pm ET |
| Shirts and golf TikTok series | `social/tiktok/<name>/` | 6 slideshows, 30 slides | Nov 10–22, 6pm ET |
| Hand-post pack Nov 9–15 | `social/wk-nov9-pack/<post>/` | 6 posts, 23 slides | By hand (Meta Business Suite, TikTok app) |
| Hand-post pack Nov 16–22 | `social/wk-nov16-pack/<post>/` | 7 posts + 2 optional Big Cousin slides, 30 slides | By hand |

Shared pack sources: `social/packs-src/` (`build.py`, `render.js`, `img/` with resized Printify mockups and crops of the shop's listing graphics).

## Calendar hygiene findings (2026-11-08)

- **Fixed:** missing alt text on 5 posts. New ids: 420963492 (Nov 8 golf humor), 420963563 (Nov 9 toddler), 420963639 (Nov 10 elf), 420963683 (Nov 11 big brother), 420964092 (Nov 12 golf posters).
- **Stale drafts (past dates, will not publish):** 416965572 (IG Nov 6), 416965583 (FB Nov 7), 416965641 (TikTok Nov 6). 416965600 is an IG Story draft for Nov 8 at 7pm; as a draft it won't post. They're harmless, but the owner can delete them in Metricool to tidy up. Archie never deletes posts.
- **Passed to Shout:** the 6 humor and product posts (Nov 7–12) carry 6 hashtags across IG, FB and TikTok. That's fine for TikTok but under Shout's 8–12 for Instagram. Future posts should split captions by network.
- **Load check:** no network has more than 3 posts on any day through Nov 22.

## Calendar check (2026-11-09, Archie daily run)

- **Dropbox:** `shirts-and-posters/` is still empty, and nothing else is new in `/Milestone & Meaning – Social`. Shirt and golf content keeps using the Printify mockups in `social/packs-src/img/`.
- **Nothing failed.** Every Metricool post dated before now went out, including last night's Nov 8, 8 PM golf humor post on Facebook, Instagram and TikTok (420963492).
- **Free-plan cap forecast.** November has 14 published posts and 24 more queued for Nov 9–22, 38 in total.
  - If the cap really is about 20 posts a month, posts after roughly the Nov 11, 12 PM carousel could start failing.
  - Ranked fallback if they fail, most valuable first:
    1. Product posts and the sale-ending posts: the trend carousels with prices (Nov 15 Hold the Dots, $6.99), the Nov 11 and 13 bundle carousels, and the shirt and golf TikToks.
    2. Pinterest pins.
    3. Humor posts last (Nov 9 toddler, Nov 10 elf).
  - Free fix: Shout's daily Chrome job (`docs/shout-chrome-posting.md`) re-posts any failed post through Meta Business Suite or TikTok Studio. The images are in `social/carousel-trends/`, `social/tiktok/` and `social/assets/metricool/`.
- **Stale drafts dated in the past (6, won't publish):** 416965563, 416965624, 416965641, 416965572, 416965583, 416965600. They're harmless; the owner can delete them in Metricool. Archie never deletes.
- **Load:**
  - Instagram has 3 posts on Nov 9 (12 PM carousel, 7 PM pack post, 8 PM humor) and 3 on Nov 11. That's at the limit, not over.
  - TikTok has 2 posts on Nov 12, 30 minutes apart (8 PM golf, 8:30 PM pack Wish List).
- **Hashtags (known, passed to Shout):** these posts share one caption across networks.
  - The 4 humor and product posts carry 6 tags, under Instagram's 8.
  - The 6 trend carousels carry 8–9 tags, over TikTok's 6.
  - Splitting them would mean separate posts, which costs more cap slots, so they stay as they are.
- Alt text, AI flags and pin links are all present and correct on every upcoming post.

## Calendar check (2026-11-10, Archie daily run)

- **Dropbox:** no new uploads. `shirts-and-posters/` is still empty.
- **Problem found: TikTok rejects PNG photo posts.** The Nov 9, 12 PM Follow the Line carousel (419947529) went out on Instagram and Facebook, but **failed on TikTok**: "image/png not allowed, use jpeg". A second copy, 422518687, was posted by hand at 6:12 PM and also failed on TikTok. It **published again on Instagram and Facebook**, so those two networks now have the carousel twice.
- **Fixed (free):**
  - Converted the media of all 12 upcoming PNG posts to JPEG (`social/assets/metricool-jpg/`, commit 7cd2d1f) and updated them in Metricool.
  - Only the media changed: text, times, alt text and flags are the same.
  - New ids:
    - Nov 10, 6 PM golf: 423083359
    - Nov 11 Swipe to Reveal: 423084370
    - Nov 13 Santa Didn't Pay: 423084511
    - Nov 14 shirts: 423083644
    - Nov 15 Hold the Dots: 423084793
    - Nov 16 golf: 423083797
    - Nov 17 Swipe to Zoom: 423084908
    - Nov 18 shirts: 423083933
    - Nov 19 Traveling Icon: 423085023
    - Nov 20 golf: 423084154
    - Nov 21 Walking Through: 423085189
    - Nov 22 shirts: 423084261
- **Rule:** TikTok images must be JPEG or WebP. The pack TikTok folders and Follow the Line now have `slide-N.jpg` copies.
- **Other:**
  - The Nov 9 toddler humor post was moved to 6:20 PM (now 422524730) and published on all 3 networks.
  - 1 stale past-dated Story draft is left (416965600).

## Calendar check (2026-11-11, Archie daily run)

- **Dropbox:** no new uploads. `shirts-and-posters/` is still empty.
- **JPEG fix works:** the Nov 10, 6 PM TikTok golf slideshow (423083359) published with JPEG media. The Nov 10, 8 PM elf humor post (420963639) published on all 3 networks.
- **No failures** since the Nov 9 PNG error.
- **Cap watch:** about 19 posts published in November so far. Today's 12 PM carousel, the 8 PM pin and the 8 PM big brother post would take it to about 22. If the free plan really stops at about 20, today or tomorrow is when failures would start. Tomorrow's run checks every status, and Shout's Chrome job is the fallback.
- **Upcoming queue:** alt text, AI flags and pin links are all fine on Nov 11–22.

## Calendar check (2026-11-12, Archie daily run)

- **Dropbox:** no new uploads. `shirts-and-posters/` is still empty.
- **Free-plan limit hit on Nov 11.**
  - The 12 PM Swipe to Reveal carousel (423084370) published on all 3 networks.
  - The 8 PM pin (415968495) and the 8 PM Big Brother humor post (420963683, FB, IG and TikTok) failed: "You have reached your Metricool account limit."
  - Every post still queued in November will fail the same way: 7 pins, the Nov 12 golf humor post, 5 trend carousels and 5 TikTok slideshows.
- **Free fix:** `social/wk-nov12-fallback-pack/SHOUT_metricool-fallback_campaign.md`, with captions copied word for word and the posts ranked by value. Shout's Chrome job posts it through Meta Business Suite, TikTok Studio and Pinterest once the owner approves HQ card `ap-archie-metricool-fallback`.
  - The Chrome prompt now covers Pinterest and checks that card before posting.
  - Added `slide-N.jpg` copies to 5 carousel and 5 TikTok folders (48 files).
- **The failed Metricool posts stay in place** (never deleted). Metricool should be usable again from Dec 1, within about 20 posts.

## Calendar check (2026-11-13, Archie daily run)

- **Dropbox:** no new uploads. `shirts-and-posters/` is still empty.
- **New in the repo (Bob, Nov 12):**
  - First-photo images for Etsy: `listings/images/nice-list-kit_first-photo.jpg` and `listings/images/christmas-eve-mega-bundle_first-photo.jpg` (2000x1600)
  - Mockups: `listings/printify/2026-11-12_*` (Grandpa tee, Cookie Taster kids tee, Big Brother toddler sweatshirt)
  - Shout can use the 3 newly live shirts (Nice List adult and toddler, Big Sister sweatshirt) once their Etsy listings are confirmed.
- **Metricool:**
  - The Nov 12, 8 PM pin (415968525) and the golf humor post (420964092) failed with the account limit, as expected.
  - Today's 12 PM Santa Didn't Pay carousel (423084511) and the 8 PM pin (415968548) will fail too.
- **Fallback card `ap-archie-metricool-fallback`** is still pending, so the Chrome job posts nothing from the fallback pack yet. I adjusted the pack: P1 pin moved to Nov 19, golf humor (K) dropped because its date passed.
- **No "Shout scheduled" line on HQ for Nov 12.** That suggests the Chrome job didn't run, or ran without logging. Nov 12's pack posts may not have gone out:
  - FB Wish List, 1 PM
  - TikTok Wish List, 8:30 PM
  - TikTok Follow the Line re-post, 10 AM

  I can't check Meta or TikTok from the cloud, so this goes to the owner as a to-do.

## Calendar check (2026-11-14, Archie daily run)

- **Dropbox:** no new uploads.
- **Metricool:** the Nov 13, 12 PM Santa Didn't Pay carousel (423084511) and the 8 PM pin (415968548) failed with the account limit. Today's 6 PM TikTok (423083644) and 8 PM pin (415968567) will fail too.
- **HQ:** no owner activity since Nov 12. The fallback card, both shirt batch cards and the Chrome-check to-do are all still open, and there's still no "Shout scheduled" feed line.
- **Fallback pack adjusted:** carousel A moved to Sun Nov 22, 12 PM, and pin P2 moved to Nov 20. Load stays at 2 or fewer per network per day.

## Calendar check (2026-11-15, Archie daily run)

- **Dropbox:** no new uploads.
- **Metricool:** the Nov 14, 6 PM TikTok (423083644) and 8 PM pin (415968567) failed with the account limit. Today's 12 PM Hold the Dots carousel (423084793) and 8 PM pin (415968590) will fail too. Both are in the fallback pack for today.
- **The fallback card was approved Nov 14 (9:06 AM ET), but there is still no "Shout scheduled" line on HQ.**
  - The Mac Chrome job has never logged a run since it was set up on Nov 8. Even the old prompt posts that line, so the job is most likely not running.
  - Possible causes: the Mac is asleep at 11:47 AM, Chrome isn't open, or the extension isn't connected.
  - Until it runs, none of the hand-post packs or the fallback pack go out.
- **Fallback pack:** moved TikTok E to Tue Nov 17, 6 PM and pin P3 to Nov 21.

## Calendar check (2026-11-16, Archie daily run)

- **Dropbox:** no new uploads.
- **Metricool:** the Nov 15 Hold the Dots carousel (423084793) and pin (415968590) failed with the account limit. Today's 6 PM golf TikTok (423083797) and 8 PM pin (415968616) will fail too.
- **Chrome job:** still no run logged. The owner was active this morning (sent Etsy stats) but hasn't run it.
- **Fallback pack:** moved carousel B to Wed Nov 18, 12 PM, and pin P4 to Nov 22.
- **New owner data:** Social media is the biggest Etsy traffic source (11 of about 29 visits in 30 days). Getting the Chrome job running matters more than any calendar fix.

## Calendar check (2026-11-17, Archie daily run)

- **Dropbox:** no new uploads.
- **Metricool:** the Nov 16 golf TikTok (423083797) and the cocoa-night pin (415968616) failed on the account limit. The remaining November Metricool posts will fail the same way. I'm leaving them in place, since Archie never deletes.
- **Posting backlog:** the owner said "Done" on Nov 16 for the Mac run of `docs/posting-backlog.md` (28 posts, Nov 16–22). There's still no "Shout scheduled" feed line or results table, so I can't confirm what's queued in Meta, TikTok or Pinterest.
  - A Mac-side Shout session did post an outreach comment on Nov 16, so Claude in Chrome does work on the owner's Mac.
  - No more re-slotting: `docs/posting-backlog.md` is the single plan through Nov 22.
- **Dec 1:** Metricool's free slots should reset. Use them for the Cyber Specials week and pins first.

## Calendar check (2026-11-18, Archie daily run)

- **Dropbox:** no new uploads.
- **Posting is working again.** The Mac Chrome job ran on Nov 17 and scheduled 5 posts for Nov 18 after finding the upload fix: Hold the Dots on IG, FB and TikTok at 12 PM; the TikTok "Now Hiring" post at 6 PM; the IG last-day post at 7 PM.
  - The Nov 16 "Done" run scheduled nothing, so the Nov 16–17 backlog rows were lost.
  - The Nov 18 pin and everything from Nov 19 onward wait for the next Chrome run.
- **Metricool:** the Nov 17 posts failed on the limit, as expected.
  - Metricool post 423083933 (TikTok "Now Hiring", Nov 18 6 PM) duplicates the TikTok Studio post. It will fail on the limit, so nothing goes out twice. Left in place (never delete).

## Calendar check (2026-11-19, Archie daily run)

- **Dropbox:** no new uploads (`shirts-and-posters/` is still empty).
- **The Mac job ran on Nov 18** and scheduled 4 posts for Nov 19: Traveling Icon on IG, FB and TikTok at 12 PM, and TikTok shirts at 8:30 PM.
- **Fixed: "New this week" was skipped.** The Mac job thought its card wasn't on HQ, but `ap-shout-new-nov19` was approved on Nov 16. It probably looked only at open to-dos, and approved cards are marked done. The pack file now says APPROVED, so today's 11:47 AM run should schedule IG tonight and FB Fri 1 PM.
- **Metricool:** Nov 17–18 posts failed on the limit, as expected. Pending Metricool posts 423085023 (Nov 19), 423084154 (Nov 20), 423085189 (Nov 21) and 423084261 (Nov 22) will fail the same way. 423085023 duplicates today's Mac-scheduled Traveling Icon, so the failure means nothing goes out twice. Left in place (never delete). No new owner card: the Mac job covers the backlog for free.
- **Not covered yet:** Pinterest pins from the backlog (Nov 19, 20, 21 and 22 at 8 PM). Pinterest is in the Chrome prompt (step 3), but the last run said it wasn't part of the job, so the Mac task is probably still on the old prompt. HQ to-do `t-chrome-prompt-engagement` (paste the new prompt) is still open.

## Calendar check (2026-11-20, Archie daily run)

- **Dropbox:** no new uploads (full scan: 98 files, all dated Nov 3–5; `shirts-and-posters/` is empty).
- **The Mac job ran on Nov 19** and scheduled 4 posts: "New this week" on IG (Nov 19, 9 PM; moved from 7 PM) and FB (Nov 20, 1 PM), big-sibling shirts on IG (Nov 20, 7 PM), and TikTok golf "dad translated" (Nov 20, 6 PM). Yesterday's fix worked.
- **Still unscheduled:** the Nov 21–22 backlog rows (today's 11:47 AM run should pick them up) and every Pinterest pin. The Mac task still runs the old prompt.
- **Metricool:** 423085023 (Nov 19) failed on the limit, as expected; the Mac job had already posted it. Pending 423084154 (Nov 20 TikTok golf) duplicates the Mac-scheduled TikTok, but it will fail on the limit, so nothing posts twice. 423085189 (Nov 21) and 423084261 (Nov 22) will fail the same way. Left in place (never delete). No new owner card.
- **CLAUDE.md:** recorded that the owner rejected pausing shirts on Nov 20 (Bob keeps 3 drafts a day) and that batch 9 was "not now".

## Calendar check (2026-11-21, Archie daily run)

- **Dropbox:** no new uploads (`shirts-and-posters/` is still empty).
- **The Mac job ran on Nov 20** and scheduled 2 posts for Nov 21: Facebook big-sibling shirts (1 PM) and TikTok golf "Rate these views" (8 PM). The Nov 19–20 rows went out as planned.
- **Gap:** the Walking Through intro carousel (backlog #20, Sat Nov 21 12 PM, IG, FB and TikTok) wasn't scheduled. The Mac job skipped it because nothing was queued for it yet. Today's 11:47 AM run leaves too little time for a 12 PM slot, so Shout should post it at the next open slot today (around 3 PM).
- **Still to do on today's run:** the Nov 22 rows (Santa Didn't Pay carousel at 12 PM, FB golf at 2 PM, TikTok film-the-reveal at 6 PM, IG golf at 7 PM). Pinterest is still not posting.
- **Metricool:** 423084154 (Nov 20 TikTok golf) failed on the limit, as expected; the Mac job had already scheduled the same post. 423085189 (Nov 21) and 423084261 (Nov 22) will fail the same way. No duplicates, nothing deleted, no new card.
- **CLAUDE.md:** recorded that the owner approved Penny's pre-Cyber Specials checklist on Nov 20. It reads as done; Hawk confirms on Nov 23.

## Calendar check (2026-11-22, Archie daily run)

- **Dropbox:** no new uploads (`shirts-and-posters/` is still empty).
- **Blocker: Meta Business Suite is signed out on the Mac.** The Mac job's Nov 21 run (12 PM) stopped at a Meta login page and scheduled 0 posts. Never posted: the Walking Through carousel (Nov 21) and every Nov 22 row (Santa Didn't Pay 12 PM, FB golf 2 PM, TikTok film-the-reveal 6 PM, IG golf 7 PM). Unless the owner signs back in before today's 11:47 AM run, **tomorrow's approved Cyber Specials reel (Nov 23, 12 PM) won't be scheduled** either. One HQ to-do for the owner.
- **Metricool:** 423085189 (Nov 21) failed on the limit, as expected. 423084261 (Nov 22, 6 PM TikTok) will fail too. Left in place. Metricool should reset around Dec 1.
- New approved pack: `social/wk-nov23-motion-pack/` (two animated reels, Nov 23 and 24).


## 2026-11-23 (Archie)

- **Dropbox:** no new uploads (`shirts-and-posters/` is still empty).
- **New in the repo since Nov 22:**
  - `social/wk-nov25-motion-pack/` (approved Nov 22): 3 reels (Nice List Kit, Hot Cocoa, Black Friday) plus 2 Pinterest pins (2:3), Nov 25–29.
  - `social/tiktok-shop/black-lab-mama/`: listing sheet, 7 Printify photos plus 4 on-model photos, and two videos (the flat reel and the on-model ad). This was prepared for TikTok, but the owner's TikTok Shop is the Mixtape brand, so use it as an Etsy and Instagram asset.
  - `design/apparel-kit/retail-preview/model/`: on-model mockups of Black Lab Mama in 4 colours (Printify camera 98448, Comfort Colors 1717).
  - `design/apparel-kit/retail-preview/batch-2026-11-22.jpg`: batch 12 mockups.
- **Printify on-model camera ids**, which Shout and Bob can use for any product:
  - Comfort Colors 1717: 98448 (woman, front).
  - Gildan 5000: 101994 (man, front), 101995 and 101990 (back), 101996 (two women), 101997 (two men), 102001 (folded), 102003 (hanger), 102004 (chair), 127735 (lifestyle flat-lay).
  - URL: `images.printify.com/mockup/<product>/<variant>/<camera>/x.jpg`.
- **Metricool:** the only posts are 423084154 (Nov 20), 423085189 (Nov 21) and 423084261 (Nov 22), all failed on the free-plan limit. They are left in place. Nothing is queued through Dec 7, so no further cap failures are coming. The reels go out through the Mac job.
- **Blocker still open:** HQ to-do `t-meta-signin-nov22` is not done. If Meta Business Suite is still signed out, today's 12 PM Cyber Specials reel won't go out.

## 2026-11-24 (Archie)
- Dropbox: no uploads. Metricool: only the 3 known cap failures (Nov 20–22); nothing queued.
- **Missed:** nothing posted on any network on Nov 23 (the Mac job was stuck at the sign-in pages), so the Cyber Specials reel didn't go out. Re-dated it to **Tue Nov 24, 6 PM TikTok / 7 PM IG+FB** and moved the Black Lab Mama reel to **Sat Nov 28**. Both packs are now marked READY TO POST.
- Owner sign-in to-do refreshed on HQ (`t-meta-signin-nov22`), now with the Chrome setup steps.

## 2026-11-25 (Archie)
- **Dropbox:** no uploads (`shirts-and-posters/` is still empty; the other folders are unchanged since Nov 8).
- **Metricool:** nothing scheduled through Dec 9 (capped until Dec 1). No hygiene issues.
- **Did Nov 24 post?** Metricool shows no TikTok or Instagram posts after Nov 22 yet. Its TikTok and Instagram analytics usually lag 1–2 days, so this isn't proof of a miss. The Mac agent reported scheduling the Cyber Specials reel (TikTok 6 PM; IG and FB 7 PM) and the Nice List reel (IG and FB today 12 PM; TikTok today 7 PM). Nothing re-posted, to avoid duplicates. Hawk confirms on Monday.
- **Mixtape:** the Nov 25 schedule stopped at TikTok's "allow saving for scheduled posting" prompt. All Mixtape rows now post directly at the daily Mac run (about 12 PM), with a duplicate check on the profile and the scheduled list.
- **New assets filed:**
  - **Field Trip Survivors Club worn kit** (`listings/worn-kit/field-trip-survivors/`): 5 photos at 2000x2000, plus an 11 s 9:16 video. The listing goes live Nov 27; Shout uses the video for a teacher post after that.
  - **Kids reveal-tee redesign before/after** (`listings/printify/redesign/`): Big Brother, Big Sister and Big Cousin. Shout's old reveal slides show the old fronts, so use the new Printify mockups from now on.
  - **Lights Tour Committee** (live Nov 24, https://www.etsy.com/listing/4624782705): Printify mockups only, so far.

## 2026-11-26 (Archie)
- **Dropbox:** no uploads. Metricool: nothing scheduled through Dec 10 (capped until Dec 1).
- **What posted (Metricool analytics):**
  - Cyber Specials reel: TikTok Nov 24, 6 PM (47 views) and Instagram Nov 24, 7 PM.
  - Nice List reel: Instagram Nov 25, 12 PM.
  - The Nice List TikTok (Nov 25, 7 PM) isn't in analytics yet (lag).
  - Today's Hot Cocoa reel is scheduled by the Mac agent: IG and FB 6 PM, TikTok 8 PM.
- **Mixtape:** 00–02 posted Nov 23–24 (intro 124 views, Totally Analog 11, Burning a CD 261). Rows 03–07 moved up a day, so Dial-Up posts today. Engagement steps (question comments, outreach) not done yet.
- **New assets filed:** `listings/photo-pack/` with 6 packs (10 photos + a 10 s video each): the Big Brother, Big Sister and Big Cousin toddler sweatshirts and kids tees. Builder in `design/photo-pack/`. Queued for upload.
- **HQ to-dos:** closed 8 stale owner to-dos (old story reminders, sign-ins already done, an obsolete prompt-paste step, the first-photo upload now in the Mac agent's queue). Open for the owner: the bundle/NYE PDF location and Etsy 7-day stats.

## 2026-11-27 (Archie, Black Friday)
- **Dropbox:** no uploads. **Metricool:** nothing scheduled (capped until Dec 1).
- **Posted (analytics):**
  - TikTok Cyber Specials reel (Nov 24): 75 views.
  - TikTok Nice List reel (Nov 25, 7 PM): 62 views.
  - Instagram Nice List and Cyber reels: 0–1 views (Instagram reach is near zero).
- **Missed:** no Mac agent feed line since Nov 25, 5:40 PM, so the Mac job likely didn't run on Thanksgiving (Nov 26).
  - The Hot Cocoa reel was pre-scheduled on Nov 25, so it should have gone out. Confirm in analytics tomorrow.
  - Mixtape 03 Dial-Up is unconfirmed.
  - The Black Friday reel's 10 AM IG/FB slot was never scheduled. It's now a NOW row for today's run; TikTok stays at 7 PM.
- **Fix:** added a catch-up rule to the Mac job steps. Missed rows post at the next run, oldest first, at most 1 extra per network, with no duplicates. Rows no longer need re-dating by hand.

## 2026-11-28 (Archie)
- **Dropbox:** no uploads. **Metricool:** empty (capped until Dec 1).
- **Posted:** Hot Cocoa reel on Instagram, Nov 26, 6 PM (pre-scheduled; 0 views). TikTok Nice List reel at 62 views.
- **Missed:** no Mac agent run since Wed Nov 25, 5:40 PM. The Black Friday reel never posted, and the upload queue, Ads pause and Mixtape posts are waiting.
- **Fix:** the Black Friday reel is a NOW row for today on TikTok and IG/FB. The video says "Black Friday weekend", so it fits through Sunday. The TikTok caption now opens "Black Friday weekend". Owner to-do updated: check the desktop task is on and press Run now.

## 2026-11-29 (Archie)
- **Dropbox:** no uploads. **Metricool:** empty (resets Dec 1).
- **Posted:** TikTok Hot Cocoa reel (Nov 26, 8 PM): 79 views. Nice List TikTok: 84.
- **Missed:** the Mac agent has been silent since Nov 25 (3 runs). The Black Friday reel and the Sat pin never posted.
- **Fix:** the Black Friday reel is now Nov 29 only, then retired. Added a Cyber Monday (Nov 30) re-post of `social/wk-nov23-motion-pack/01-cyber-specials-reel.mp4` with new TikTok, IG and FB captions. The Pinterest pins post through the catch-up rule. Owner to-do updated: press Run now. Plan: from Dec 1 (Metricool cap reset), schedule key posts in Metricool as a backup that doesn't need the Mac.


## 2026-11-30 (Archie)
- **Dropbox:** `shirts-and-posters/` is still empty. No new uploads.
- **New assets since Nov 29:**
  - `social/wk-nov30-motion-pack/01-promoted-by-santa-reel.mp4`, plus its cover (source `social/motion/promoted-by-santa-reel.html`).
  - Worn kit `listings/worn-kit/mile-club-2027/`.
  - Nice List redesign before/after mockups in `listings/printify/redesign/`.
  - Mixtape pack `mixtape/wk-nov30-pack/`: 3 crewneck POV videos and 3 "take me back" voiceover videos.
- **Metricool calendar (Nov 30 – Dec 14):** 9 posts, all PENDING, December quota. All 9 are clean:
  - captions carry the AI line;
  - IG and TikTok AI flags are on;
  - pins go to board …613 with the right Etsy links;
  - shirt posts carry the true Dec 8 cutoff;
  - the only sale wording is on the Dec 1 "last day" post, which is correct.
  - Nothing is scheduled after Dec 6. Shout's next run (Sun Dec 6) fills Dec 7+.
- **Went out:** TikTok Black Friday reel, Nov 29 (15 views). TikTok Hot Cocoa reel now 84 views.
- **Not yet confirmed:** the Black Lab Mama TikTok (Nov 29, 6 PM) isn't in Metricool analytics yet; it may just be lag, so recheck Dec 1. The Cyber Monday TikTok is due at today's 11:50 AM Mac run.
- **Watch Dec 1:** the TikTok handle is now @milestonemeaning. Metricool's TikTok connection still shows the old handle, so check that the 10 AM Dec 1 TikTok post publishes. If it fails, the owner reconnects TikTok in Metricool (free).

## 2026-12-01 (Archie)
- **Dropbox:** `shirts-and-posters/` is still empty.
- **New assets:**
  - couples pair art `design/apparel-kit/couples1.html`;
  - AI couples party video `social/wk-dec1-couples/` (labeled AI, Metricool 448731562, Dec 2 6 PM);
  - Mixtape AI test videos `mixtape/wk-dec1-ai-test/` (owner posts the CD-player version from the phone);
  - Seed Starting worn kit;
  - Cookie Taster before/after mockups.
- **Metricool Dec 1–14:** 10 posts, all PENDING and clean (AI flags on, true prices, Dec 8 cutoff). The Dec 1 10 AM "last day" post is accurate: CYBER26 ends at midnight tonight. December count: 10 posts (16 network posts). The Canva AI allowance is used up until Dec 31, so new videos come from our own pipeline.
- **Went out (TikTok):** Black Lab Mama catch-up (Nov 29, 48 views), Cyber Monday (Nov 30, 5 views so far). Nothing missing.
- **Watch today:** at 10 AM, the first Metricool TikTok under @milestonemeaning.

## Dec 6 (Archie): AI scenes, Black Lab Mama
- `social/ai-scenes/black-lab-mama/`: 3 approved Leonardo scenes (01-walk-back, 02-rug-front, 04-hand-front), print-checked against Printify 6b0247b031af62c93600c220. 03-garden-back rejected (lettering cut), kept only in Dropbox `ai-scenes/`. Social use only, AI label + caption line. Shout can now make an IG/FB carousel or Reel for Black Lab Mama (Etsy 4622869328).

## Dec 9 (Archie)
- Dropbox `shirts-and-posters/`: still empty; nothing new to file.
- New since Dec 8: `social/wk-dec14-plan/` (ZOOM IN printer image, 2 Moments pins, 2 HOLIDAY20 sale pins, pin template, week plan), `research/market/` library (7 files + README).
- Gift-guide cards ready but not yet posted: `design/gift-guide/card-soup.jpg`, `card-thrift.jpg` (scheduled in wk-dec14 plan Dec 16 and Dec 20).

## Dec 10 (Archie)
- Dropbox `shirts-and-posters/`: still empty.
- New: `social/humor-pins/` (8 humor pins + 8 humor TikToks, gate 8/8), `listings/photo-pack/` cc-tee-rest-day, adult-tee-100-days, toddler-tee-big-sister (held), `social/celebrations/first-sale/` gong video (internal).
- Live last night (Dec 9): cookie humor post on TikTok, IG Reel, FB and Pinterest (links on HQ).

## Dec 11 (Archie)
- Dropbox `shirts-and-posters/`: still empty.
- Metricool Dec 11–25: 2 pending pins (Wish List Dec 11 8:30 PM, reindeer food tags Dec 12 8:30 PM), clean.
- Went out: TikTok Dec 9 (1, cookie humor, 100 views) and Dec 10 (2, 76 views); IG Dec 10: 2. FB Dec 10: 1 of 2 planned (Mac to check the elf humor FB post).
- New since Dec 10 (backlog sprint): 9 Printify drafts (`retail19.html`, `retail20.html`) with worn kits (`listings/worn-kit/` book-swap-society, kitchen-rules-committee, snack-distribution, muddy-paws-society, group-chat-society, date-night-committee, hundred-day-club) and photo packs (`listings/photo-pack/kids-tee-egg-hunt`, `kids-tee-classroom-card`); 2027 printables sources `design/printables/{egg-hunt,tooth-addon,first-communion}/` + first photos in `listings/images/` (PDFs not committed); `social/humor-pins/` 09–16 + `tiktok/10–16` (Dec 17–28); `social/backlog-2027/` 6 launch pins; `social/reels-v2/nts-*` 4 "Nothing to ship" TikToks (Dec 21–24); `listings/last-minute-seo-2026-12.md`.

## Dec 12 (Archie)
- Dropbox `shirts-and-posters/`: still empty.
- Metricool Dec 12–26: 1 pending pin (reindeer food tags, tonight 8:30 PM), clean. The Wish List pin (Dec 11) published.
- Went out: IG Dec 11: 3, FB Dec 10: 3 / Dec 11: 2 (the Dec 10 FB gap was reporting lag). TikTok Dec 11 not yet in Metricool: the Mac scheduled the Moments story (2 PM catch-up) and golf joke (7 PM) late on Dec 11; recheck Dec 13 before reposting anything.
- Fixed: `social/reels-v2/cookienote/` re-rendered for EARLY20 ($11.99), caption updated.

## Dec 13 (Archie)
- Dropbox `shirts-and-posters/`: still empty.
- Metricool Dec 13–27: nothing scheduled (Pinterest runs through Pinterest's own scheduler: 12 Santa/NYE pins Dec 12–23).
- Went out: TikTok Dec 11 = 2 (Moments + golf joke; yesterday's gap was lag), Dec 12 = 1 of 2 so far (reindeer; box joke 7 PM not in Metricool yet); IG Dec 12 = 1 of 2, FB Dec 12 = 1 of 2 (evening posts usually show up a day late). Recheck Dec 14.
- New since Dec 12: `listings/images/love-letter-pair.jpg` (+ `src/pair.html`, back renders), `design/printables/game-night/` (score book source; PDFs not committed), `listings/game-night-score-book.md`, first photo, `social/reels-v2/ninepm/` (Mon Dec 14 TikTok).

## Dec 19 (Archie)
- Dropbox `shirts-and-posters/`: still empty. `ai-scenes/` holds the 4 Black Lab Mama scenes from Dec 5 (already filed). Nothing new.
- Metricool Dec 19–Jan 2: nothing scheduled (Mac posts natively in Meta Business Suite / TikTok Studio; Pinterest uses its own scheduler).
- Went out Dec 17–19 per Metricool analytics: TikTok 3, Facebook 3, Instagram 3 posts. No gaps found.
- Open: Sun Dec 20 TikTok `nyefill` held by Shout because the NYE listing 4632604539 is still the 6-page kit (12-page files not swapped yet; Mac job). Reel and Bob runs report no repo access since Dec 15 (this Archie run worked).
- New listings: Thrift Haul Society 4644253946 (Dec 19), Morning Walk Club 4643554285. eBay: Marsh Heron polo live; 15 stitched drafts waiting for Jan 1.

## Dec 20 (Archie)
- Dropbox: shirts-and-posters/ empty; ai-scenes/ unchanged (4 black lab scenes, Dec 5). No new uploads.
- Metricool Dec 20–Jan 3: nothing scheduled (Mac posts natively; Pinterest has its own scheduler).
- Posts Dec 18–20: TikTok 2 (reindeer food Dec 19 13 views, bundle week Dec 18 42 views), IG 4 reels, FB 3 + 1 image, Pinterest 5 pins. Dec 20 10 AM Morning Walk TikTok is due later today (Mac, READY TO POST). nyefill still held for the 12-page NYE swap.

## Dec 21 (Archie)
- Dropbox: shirts-and-posters/ empty; nothing new anywhere.
- Metricool Dec 21–Jan 4: nothing scheduled (Mac posts natively; Pinterest has its own scheduler).
- Posts Dec 19–20 went out: TikTok 3 (reindeer food 41, cocoa menu 66, matching-shirts 91 views), IG 5 (reels + Love Letter image), FB 4, Pinterest 4 pins (all Dec 19; none seen Dec 20). **Gap:** the Sun Dec 20 10 AM Morning Walk Club TikTok never posted; Shout already re-slotted it to Sun Dec 27 7 PM (`wk-dec21-addendum`), so no change needed. nyefill stays dropped (NYE kit stays 6 pages, owner Dec 20).
- Mon Dec 21 10 AM `nts-megabox` is READY TO POST for the Mac; recheck Dec 22.

## Dec 22 (Archie)
- Dropbox: shirts-and-posters/ empty; no new files (newest are the Dec 5 black lab AI scenes). Nothing new for Shout or Bob.
- Metricool Dec 22 – Jan 12: nothing scheduled (Mac posts natively).
- Posts: IG and FB for Dec 20–21 are out; the Pinterest public feed shows 4 pins on Dec 21 ET evening, so pins are fine (Metricool lags). TikTok Dec 20 7 PM and Dec 21 (10 AM, 7 PM) are not in Metricool yet: unconfirmed, not reposted; recheck Dec 23.
- Fixed NYE "12 pages" leftovers (kit is 6 pages): wk-dec21-plan captions, pin title and nyefill rows; reels pack; Mac upload-queue row cancelled; note on `listings/nye-kids-kit.md`.

## Dec 23 (Archie)
- Dropbox: `shirts-and-posters/` empty; no new files anywhere (newest are the Dec 5 black lab scenes).
- Metricool Dec 23 to Jan 6: nothing scheduled. **December limit reached** (the Dec 12 pin failed with "You have reached your Metricool account limit"), so it is not a fallback before January.
- Posts Dec 20 to 22 confirmed. TikTok: Dec 20 7 PM (68 views), Dec 21 10 AM (13) and 7 PM (24), Dec 22 10 AM (1 so far; Metricool lags). Pinterest: 4 pins on Dec 21 and 4 on Dec 22 (ET evenings). No gaps.
- **Open:** TikTok Dec 24 9 AM `nts-christmaseve` needs a file upload from the Mac. No pin is planned for Dec 24, by design (wk-dec21 plan).
- New assets: `listings/worn-kit/big-brother-oak/` (5 photos + video; draft product 6b2abec41902acb66406b9e2, so promote only once it is live). `social/ai-scenes/big-sister/` (AI video from Milo, 8 s): **on hold**, sleeve print on the wrong arm and wrong year colour.
- Released: `social/reels-v2/hundredday/` for Sun Jan 3, 10 AM (the listing is live).

## Dec 24 (Archie)
- Dropbox: `shirts-and-posters/` empty; no new files anywhere (newest are the Dec 5 black lab scenes).
- Metricool Dec 24 to Jan 14: nothing scheduled.
- Posts: Dec 22 10 AM TikTok and both Dec 23 pins (8:08 and 8:32 PM ET) confirmed. **Not confirmed:** TikTok Dec 23 10 AM and 7 PM and Dec 24 9 AM; Metricool shows none yet and it has lagged by a day before. Milo to confirm; nothing reposted.
- Captions dated Dec 24 to Jan 5: none names HOLIDAY20 or a sale price. No Christmas product post after Dec 25.
- **Wrong image caught:** `nye-whats-included.jpg` and `listings/images/nye-kids-kit_whats-included.jpg` say "12 printable pages" and show hats and crowns; the kit has 6 pages. New: `social/wk-dec20-live-products/nye-whats-included-6pages.jpg` (1350x1350) and `nye-pin-6pages.jpg` (1000x1500), made from the real 6-page listing photos. Packs, plans and Muse's list now use them.
- New assets: `listings/worn-kit/book-swap-crew/` (Book Swap crewneck, promote only once live); corrected back photos and videos for `listings/photo-pack/cc-tee-rest-day/`, `listings/worn-kit/puzzle-night-society/` and `listings/worn-kit/backyard-birding-society/`; `social/ai-scenes/grok-2026-12/` (65 people-wearing-it scenes for 20+ shirts, index in its README; Hundred Day Club's 3 are for social only until Jan 6). Shout can use these scenes for January posts, AI label on.

## Dec 25 (Archie)
- Dropbox: `shirts-and-posters/` empty; no new files anywhere (newest are the Dec 5 black lab scenes).
- Metricool Dec 23 to Jan 8: nothing scheduled.
- Posts: the three open TikToks went out as planned: Dec 23 10 AM (2 views), Dec 23 7 PM (92), Dec 24 9 AM (1 so far). Facebook and Instagram for Dec 22 to 24 are out too. Pinterest: one untitled pin on Dec 24 evening, probably a save; none of ours was planned.
- Dec 26 to Jan 3, all packs: no Christmas product post, no sale named, no "12 pages", hats or crowns in any row or caption. `nye-early` checked at 6 points in the video: 6 pages, $5.99.
- **Repeat caught:** `nye-zoomin.jpg` (Dec 31) is the same file as `01-zoomin-nye.jpg` (Dec 26). Dec 31 now uses `listings/nye-kit-photos/03.jpg` ("Type their name. Print. Done."). `listings/nye-kit-photos/01` to `04` all show the real 6 pages and are safe for posts.
- **New assets:** `listings/worn-kit/big-sister-bloom/` (front-only Big Sister toddler sweatshirt, $29.99) and `listings/worn-kit/love-letter-crew/` (Love Letter Society crewneck, planned Dec 26). Each has 5 photos at 2000x2000 (00, 01, 03, 04, 05; no 02 because the back is plain) and an 11 s video, 1080x1920. Real Printify renders, girl model only on Big Sister. Both products are plain-backed. Promote each only once it is live. The Mac uploads are queued.

## Dec 26 (Archie)
- Dropbox: `shirts-and-posters/` empty, no new files. Metricool Dec 24 to Jan 16: nothing scheduled.
- **Every image and video dated Dec 26 to Jan 3 opened** (Meta, Pinterest, TikTok): no Christmas, Santa or sale in any picture, video or caption; New Year's kit 6 pages, $5.99. `social/humor-pins/14-golf-nohat.jpg` is clean.
- **Caught in Mixtape:** the catch-up rule could still have posted `vcr-timer` (holiday special, date 12/24) and `christmas-eve-awake`. Both are on hold until next December. `catalog-circle` lost its Christmas hashtag. Safe to post: `catalog-circle`, `cartridge-blow`, `dialup-phone`, `tape-pencil`, `vhs-rewind`, `snow-day`, `cd-burn`.
- Never use `social/humor-pins/14-golf.jpg` or `14-golf-tiktok.mp4` until next December (Santa hat).
- TikTok `nye-early` (Dec 26, 10 AM): not in Metricool at 1:30 PM ET. Metricool has lagged by a day before, so this is unconfirmed, not missed.
- TikTok views in Metricool (posted, ET): Dec 18 7 PM 41, Dec 19 10 AM 67, Dec 19 7 PM 92, Dec 20 7 PM 68, Dec 21 10 AM 14, Dec 21 7 PM 24, Dec 22 10 AM 4, Dec 23 10 AM 2, Dec 23 7 PM 92, Dec 24 9 AM 1. All under 150.

## Dec 27 (Archie)
- Dropbox: `shirts-and-posters/` empty, no new files. Metricool Dec 24 to Jan 10: nothing scheduled.
- **Confirmed:** TikTok `nye-early` went out Dec 26, 10:00 AM ET (0 views in Metricool so far; it lags). Pinterest Dec 26: the New Year's Eve pin and the Black Lab Mom pin are out.
- **Not confirmed:** today's 10 AM TikTok (`bookswap`) is not in Metricool at 1:30 PM ET. Lag is likely, so nothing reposted. The 7 PM one (`morningwalk`) is not due yet.
- **Meta, Dec 26 (read only):** Facebook shows the New Year's kit twice (12 PM and 7 PM), Instagram the ZOOM IN post. The two Black Lab Mama posts planned for 12 PM do not show on either network.
- **Repeat caught:** the Jan 1 Date Night post repeats Instagram Dec 22 and Facebook Dec 24. Suggested to Mack: use the Jan 1 slot for the missed Black Lab Mama posts.
- Winter Rules TikTok (Dec 29, 7 PM): contact sheet clean, no Christmas, price $28.99. Waits for the listing number.
- Pins for Jan 2 (Love Letter Keeper tee) and Jan 3 (heron polo) checked and added to `docs/uploads-2026-12-27.md`.

## Dec 28 (Archie)
- Dropbox: `shirts-and-posters/` empty; no new folders. Metricool Dec 26 to Jan 18: nothing scheduled.
- **Posts seen in Metricool:** Pinterest: both New Year's Eve pins (Dec 26 and 27, 9 AM) and Black Lab Mama (Dec 26, 8 PM). Facebook and Instagram Dec 27 (Group Chat, Black Lab Dad) are out. The Dec 26 Black Lab Mama posts are still not there, so the Jan 1 row stands.
- **TikTok not confirmed:** Dec 27 10 AM (`bookswap`), Dec 27 7 PM (`morningwalk`), Dec 28 10 AM (`loveletters`). The two from Dec 27 may be lag or missed; Milo checks first and reposts only if missing. `nye-early` (Dec 26) still reads 0 views after 48 h; that may be lag, so no verdict on the hook yet.
- **Jan 2, 7 PM TikTok: one video, `social/reels-v2/snackad/`.** `snackcrew` is a spare. Contact sheet checked: print text right, $28.99, no Christmas. It waits for the listing number (Dec 30).
- **Held:** Jan 4 to 6, 7 PM TikTok, for three commercials that wait for the owner's go.
- **Next pin:** Jan 5, `love-letter_desk.jpg` (print text checked against the real back render), ready in `docs/uploads-2026-12-28.md`.
- **To redo:** Easter pin (old pages; listing now Jan 4) and Tooth Fairy pin (no separate listing any more).
- New worn kits: `winter-rules-crew/` (live), `love-letter-keeper-crew/` (due Dec 28), `snack-crew/` (due Dec 30). Promote the last two only once live; `-etsy.mp4` for Etsy, `-worn.mp4` for social.

## Dec 29 (Archie)
- Dropbox: nothing new (newest file Dec 5); `shirts-and-posters/` still empty. Metricool Dec 27 to Jan 12: nothing scheduled.
- **Went out Dec 27 and 28 (Metricool):** Pinterest: NYE kit, big sister flower sweatshirt, golf print. Facebook: Group Chat, NYE kit, golf humor. Instagram: Black Lab Dad, NYE kit, Winter Rules.
- **Golf humor, Facebook Dec 28:** the caption that ran ("Dad's resolution lasted one round") is not the one in `social/humor-pins/HUMOR_pins_job.md`. Harmless. The picture was not checked.
- **TikTok:** Metricool shows only the Dec 26 video. Milo's read is the one to use (all public, 0 or 1 view).
- **Ready today:** Big Brother acorn tee pack, `listings/photo-pack/toddler-tee-big-brother-oak/` (10 photos, video). Hero checked: large front print, on-model, no AI scene. Don't use `listings/worn-kit/big-brother-oak/`.
- **On hold until live:** `snack-crew/` and `snackad` (Jan 17), `kitchen-crew/` (Jan 18). `lookout` needs its back-print shot rebuilt.
- **Gaps:** no TikTok for Sat Jan 2, 7 PM (snack video held). No pins after Jan 5. The Easter pin needs new images before Jan 16.

## Dec 30 (Archie)
- Dropbox: nothing new; `shirts-and-posters/` still empty. Metricool Dec 28 to Jan 14: nothing scheduled.
- **Went out Dec 29 (Metricool):** Facebook: 100 Days tee, Winter Rules crewneck. Instagram: Love Letter crewneck pair. Pinterest: Love Letter tees pin.
- **Pinterest copies:** Metricool shows three pins that link to our Instagram posts, two of them about 35 minutes after the post. This looks automatic; the setting was not checked.
- **TikTok:** Metricool shows the four videos from Dec 26 to Dec 28, 10 AM, at 0 or 1 view.
- **Ready:** Big Sister flower tee pack, `listings/photo-pack/toddler-tee-big-sister-flower/` (10 photos, video). `lookout` is rebuilt (plain back) for Jan 7; `partyover` runs tonight.
- **Owner's Big Sister AI video (Dec 31, three networks, posted by Milo):** the file is not in the repo, so its print was not checked. An earlier AI video, held Dec 23, shows the $43.99 name sweatshirt; the caption links to 4648470200 ($29.99, no name).
- **Gaps:** no TikTok for Sat Jan 2, 7 PM. No pins from Jan 5 (one image ready). Easter pin needs new images before Jan 16.

## Dec 31 (Archie)
- Dropbox: nothing new (newest file Dec 5); no `shirts-and-posters/` files. Metricool Dec 30 to Jan 14: nothing scheduled.
- **Went out Dec 30 (Metricool):** Facebook: Classroom Card tee (noon), NYE kit (7 PM). Instagram: NYE kit (7 PM). Pinterest: Big Cousin sweatshirt (noon), Black Lab Dad (8 PM). Today's posts don't show there yet; Shout saw the noon pin live.
- **Black Lab Mama prices, read in Printify today:** Etsy 4622869328 $28.99 / $30.99 / $33.99; eBay 860226208915 $38.99 / $40.99 / $43.99. No conflict, two shops. Plan D names no price and stands as written.
- **New: the owner's 8 Grok video clips, ON HOLD. Do not use until the owner decides.** Team folder `/mnt/project-files/grok-2026-12/task-5/`, not in this repo: `originals/` (8 clips), `trimmed/` (8 silent clips from 7 of them, 1080x1920, 24 fps), `usable-clips.jpg` (contact sheet) and a README. AI-made: AI label and AI caption line needed. Milestone & Meaning only, never Mixtape. None shows a product or a print.

| Clip | Length | Fits | State |
|---|---|---|---|
| `1-letter-fold` | 3.9 s | Love Letter Society | usable |
| `2-shoebox-envelope` | 4.5 s | Love Letter Keeper | usable |
| `3a-lab-shake-start`, `3b-lab-shake-end` | 1.2 s, 1.9 s | Muddy Paws, Black Lab Mama | short cuts only |
| `4-muddy-paws-towel` | 6 s | Muddy Paws | usable |
| `5-chalk-tally` | 6 s | Hundred Day Club (social only until Jan 6) | usable |
| `7-seed-placing` | 1.9 s | Seed Starting Society | first part only |
| `8-golf-rolling` | 1.2 s | golf prints, Winter Rules | short cut only |
| `6-takeout-boxes` (original only) | | Date Night pair | rejected, boxes change shape |

- **Ready:** `soup19` for Sat Jan 2, 7 PM; Big Cousin acorn tee pack, `listings/photo-pack/toddler-tee-big-cousin-acorn/`.
- **Gaps:** no pins scheduled from Jan 5 (Jan 5 to 8 are ready and wait for the owner's yes). Easter pin needs new images before Jan 16.
- **Jan 1, 2027:** no new assets. The four Dec 31 zips in the team uploads folder are the same 8 Grok clips (still on hold).
