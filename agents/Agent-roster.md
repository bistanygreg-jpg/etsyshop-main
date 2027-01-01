# Agent roster: Milestone & Meaning

| Agent | Owns | How to run it |
|---|---|---|
| **Shout** | **All social promotion:** content creation, captions, calendars and Metricool scheduling for every product (printables, big sibling shirts, golf posters), across Pinterest, Instagram, Facebook and TikTok | Skill `anthropic-skills:shout-etsy-social-promoter` |
| **Archie** | **Content management:** content library and inventory, intake of new uploads, Metricool calendar hygiene, naming and versioning, shop memory upkeep (CLAUDE.md, roster, log), public-repo safety | Project skill `archie-content-manager` (`.claude/skills/archie-content-manager/SKILL.md`) |
| **Reach** | **All research and analysis:** product ideas, pricing benchmarks, Etsy SEO and visibility, promotion tactics, and weekly performance analysis. Works with **Hawk**, the existing watcher agent (weekly scheduled shop check), who supplies the numbers. | Project skill `reach-research-analyst` |
| **Hawk** | Watcher: weekly shop check and goal progress. On autopilot, Mondays 7:43 PM ET, in the team workspace since Nov 10. Writes `hawk/Hawk-log.md` and the HQ stats. | Scheduled task delivered to the workspace |
| **Mack** | Manager: daily brief and routing approvals. Already on autopilot, daily 8:52 AM ET. | Scheduled task |
| **Penny** | Listings and pricing: titles, tags, descriptions, attributes, and the CLAUDE.md price table. Paste-ready changes until there's Etsy access. | Project skill `penny-listings-pricing` |
| **Bob** | Design and production: printables (fillable PDFs), 300-dpi renders, listing images, product videos. Sellable files never go in the public repo. | Project skill `bob-design-production` |

All seven agents run on autopilot as scheduled tasks; the times are in CLAUDE.md. Each agent also has a subagent file in `.claude/agents/<name>.md`, so it can run unattended (for example as a scheduled task).

**Owner, Dec 22 2026: one scheduled run.** Mack's daily run in the Milestone and Meaning project (1:12 PM ET) starts every other agent. Order, days and job files: `docs/mack-daily-run.md`. No agent has its own schedule any more, in the cloud or on the Mac, and no one creates another one. Any older time, "workspace session" or separate run named below is history.

## Escalation policy (all agents)

Every agent tries to solve a problem on its own before bringing it to the owner.

**1. Solve it yourself first.** Before escalating, try at least two reasonable approaches:
- Re-read CLAUDE.md, this roster, `agents/content-inventory.md` and the conversation log. The answer is often already recorded.
- Look in every source you can reach: the repo, the Dropbox social folder, Metricool (scheduled posts, analytics, best times) and web search.
- Ask another agent. Archie finds or fixes assets, Shout handles anything about posting, Reach handles research and numbers, Penny handles listing copy and prices, and Bob handles renders.
- Use a safe default the house rules allow, and note it in the log. For example: pick a posting time from Metricool's best-time data, write alt text yourself, or trim hashtags to the platform limit.

**Owner autonomy rule (Nov 24, overrides the list below where they differ):** the owner taps approve only for new spending. Publishing up to 1 new listing a day, editing live listings, posting and scheduling, and redesigns are the agents' own calls; report them on the HQ feed.

**2. Escalate only when the owner is truly needed:**
- something only the owner can do: money and new spending; credentials and logins; physical product photos; Etsy account settings the agents can't reach yet (until Chrome access is set up)
- a house rule requires the owner's approval: spending money, deleting or unpublishing posts or listings
- a safety or permission block. Never work around a refusal, bot check or permission denial. Report it instead.
- the fix would change a decision the owner already made

**3. When you escalate, send one short message** with:
- what you tried
- the specific thing you need
- your recommended option, so the owner can just say "yes"

Batch several asks into one message. Don't send a drip of questions.

**4. Log it.** Record what you solved yourself and what you escalated in `docs/conversation-log.md`.

## Shout campaign log

| Campaign | Products | Channels | Dates | Status | Doc |
|---|---|---|---|---|---|
| Launch posts (Metricool batches 01/02, weeks 1–2) | Nice List Kit, Mega Bundle, Wish List | Pinterest, IG, FB, TikTok | Nov 4–17, 2026 | Scheduled or published (made before Shout took ownership) | Dropbox `/Milestone & Meaning – Social/2026-Christmas/` |
| Viral carousel trends (7) | Mega Bundle, Nice List Kit, shop intro | IG, FB, TikTok | Nov 9–21, 2026, 12pm ET | Scheduled | `social/carousel-trends/SHOUT_trend-carousels_campaign.md` |
| Shirts and golf posters, TikTok series (6) | Big sibling shirts, golf posters | TikTok | Nov 10–22, 2026, 6pm ET | Scheduled | `social/tiktok/SHOUT_shirts-golf-tiktok_campaign.md` |
| Shirts and golf posters, product round | Big sibling shirts, golf posters | TikTok (+ IG, Pinterest) | Nov 9–22 | Unblocked Nov 8: uses real Printify mockups (Dropbox folder still empty); now inside the two hand-post packs below | n/a |
| Hand-post pack, week of Nov 9–15 (9 posts) | Golf prints, Wish List, big sibling shirts, sale reminder | IG, FB, TikTok (by hand) | Nov 9–15, 2026 | Rebuilt and pushed Nov 8; owner approved (HQ `ap-shout-pack-nov9`) | `social/wk-nov9-pack/SHOUT_week-nov9_pack_campaign.md` |
| Hand-post pack, week of Nov 16–22 (9 posts) | Mega Bundle and Nice List sale, last day, shirts (+ Big Cousin if live), golf prints | IG, FB, TikTok (by hand) | Nov 16–22, 2026 | Rebuilt and pushed Nov 8; owner approved (HQ `ap-shout-pack-nov16`) | `social/wk-nov16-pack/SHOUT_week-nov16_pack_campaign.md` |
| Metricool fallback pack (18 posts) | Trend carousels, TikTok shirt and golf series, pins | IG, FB, TikTok, Pinterest (Chrome job) | Nov 13–22, 2026 | Approved Nov 14; waiting on the Mac Chrome job to run | `social/wk-nov12-fallback-pack/SHOUT_metricool-fallback_campaign.md` |
| New this week: family shirts (2 posts) | Nice List family tees, Cookie Taster tees, Grandma/Grandpa/Aunt tees, toddler sweatshirts | IG, FB (Chrome job) | Nov 19–20, 2026 | Waiting on HQ card `ap-shout-new-nov19` | `social/wk-nov19-new-pack/SHOUT_new-this-week_campaign.md` |
| Nov 22 | `SHOUT_cyber-week-motion_campaign.md` (social/wk-nov25-motion-pack): 3 reels (Nice List Kit, Hot Cocoa, Black Friday) + 2 pins, Nov 25–29; card `ap-shout-motion-nov25` | Hawk: hold rate, watch time, link taps, social and Pinterest visits Nov 23–29 |
| Nov 29 | `SHOUT_wk-nov30_campaign.md` (social/wk-nov30-motion-pack): new "Promoted by Santa" reveal reel + 5 worn-kit TikToks, Dec 1–6, all scheduled in Metricool (ids 446736400–446736652); IG/FB copies for the Mac job. Hawk: TikTok views per post, Social/Direct visits, shirt orders before Dec 8 |
| Dec 1 | `SHOUT_couples-party_campaign.md` (social/wk-dec1-couples): first AI-people video, couples party in the Mulled + No Nog crewnecks, Dec 2 6 PM TikTok/IG/FB (448731562). Hawk: shares, saves, crewneck visits |
| Dec 6 | `SHOUT_wk-dec7_campaign.md` (social/wk-dec7-plan): week Dec 7–13. Last 2 Metricool December slots: Wish List pin Dec 11 (456751023) and reindeer food tags pin Dec 12 (456751052), so December is at 20/20. Reel briefs for Dec 8 (last-day reveal sweatshirt) and Dec 11–13 (Wish List, reindeer food, Mega Bundle A/B winner). Mac IG/FB: Dec 8 reveal cross-post, Dec 9 Black Lab Mama AI carousel (AI label), Dec 13 Wish List. Hawk: Pinterest outbound clicks on the new pins, IG saves on the AI carousel, Dec 8 sweatshirt orders. |
| Dec 27 | `SHOUT_wk-dec28_campaign.md` (social/wk-dec28-plan): Dec 28 to Jan 4 rows for Muse (Winter Rules, Love Letter crewneck pair, Black Lab, Morning Walk, Snack, Book Swap ZOOM IN, Big Brother acorn) + 3 pins. Hawk: visits by network vs Dec 21 to 27, TikTok 48 h views |

## Reel activity log

| Date | What |
|---|---|
| Dec 4 | Created (owner-approved operating plan). First 3 videos to the 8-point standard: Battery tee, Nice List typing demo, golf gift; pack `social/TIKTOK_reels-v2_pack.md`. |
| Dec 4 (first scheduled run) | Sat Dec 5 posts already built. Friday A/B pair: Mega Bundle "christmas eve box ideas", hook A "no Pinterest guilt" vs B "with their name on it" (`social/reels-v2/megabox-a`, `megabox-b`), gate 8/8, scheduled Wed Dec 9 + Thu Dec 10 at 10 AM. No Mixtape kit (Riff's week starts Sunday). |
| Dec 5 | NYE kids kit TikTok (tonight 6 PM, the free slot) and Big Cousin toddler sweatshirt TikTok (Sun 10 AM), gate 8/8; CTA switched to "Find MilestoneAndMeaning on Etsy" on TikTok. No Mixtape kit (Riff's week starts Sunday). |
| Dec 6 | Mega Bundle A/B re-rendered at $14.99 with the Etsy CTA (to-do t-reel-megabox-price-dec5 done). Built the sibling-announcement TikTok (Big Sister + Big Brother toddler sweatshirts) for Mon 10 AM, last shirt push before Dec 8, gate 8/8. |
| Dec 7 | Built Tue Dec 8 10 AM TikTok "last day to order" (toddler reveal sweatshirts, gift-box reveal), gate 8/8; also the Dec 8 6 PM IG/FB Reel. No Mixtape kit (owner has no role). |
| Dec 8 | Built Sat Dec 12 reindeer-food TikTok ahead (cb-2 voice, real tag crop), gate 8/8; Dec 9 Mega Bundle A already built. |
- Dec 22, Reel: built ahead `nye-early` (Sat Dec 26, READY TO POST) and `hundredday` (Sun Jan 3, ON HOLD until the Etsy listing is live), both 8/8; Dec 23 was already scheduled.

## Archie activity log

| Date | What Archie did |
|---|---|
| 2026-11-08 | Built `agents/content-inventory.md`. Checked the calendar: added missing alt text to 5 humor and product posts (Nov 8–12; Metricool gave them new ids). Flagged 4 stale drafts dated in the past and 6 humor posts with fewer than 8 IG hashtags (passed to Shout). |
| 2026-11-09 | Daily run: no new Dropbox uploads; no failed Metricool posts; cap forecast and ranked fallback recorded in the inventory; 6 stale drafts flagged; Etsy links for shirts and golf prints added to CLAUDE.md. |
| 2026-11-10 | Found TikTok rejecting PNG photo posts (the Nov 9 carousel failed on TikTok). Converted all 12 upcoming TikTok posts to JPEG and recorded the new ids. Added JPEG copies to the packs. Flagged a duplicate Nov 9 carousel on Instagram and Facebook. |
| 2026-11-11 | Daily run: no uploads, no failures; the JPEG fix confirmed (the Nov 10 TikTok published). About 19 November posts published, so the cap may hit today or tomorrow; watching. |
| 2026-11-12 | Metricool's free limit hit on Nov 11: the 8 PM posts failed. Moved the 18 remaining November posts into a ranked fallback pack for Shout's Chrome job (`social/wk-nov12-fallback-pack/`), added Pinterest and an approval gate to the Chrome prompt, and made TikTok JPEGs. HQ card `ap-archie-metricool-fallback`. Synced CLAUDE.md with HQ. |
| 2026-11-13 | No uploads. The Metricool limit is still failing posts; the fallback card is pending. Moved and dropped past-dated pack items, added urgency to the card, and flagged that the Chrome job left no log for Nov 12 (owner to-do). |
| 2026-11-14 | No uploads. Two more Metricool failures (Nov 13 carousel and pin). Re-slotted them in the fallback pack. Owner asks unchanged (no HQ activity since Nov 12). |
| 2026-11-15 | No uploads. The fallback card is approved, but the Chrome job has never logged a run, so posting is stopped. Merged the two Chrome to-dos into one urgent owner ask. Re-slotted 2 lost posts. |
| 2026-11-16 | No uploads. Two more Metricool failures (Nov 15). Re-slotted carousel B and pin P4. The Chrome job still hasn't run. |
| 2026-11-17 | No uploads. Metricool still capped. Backlog run reported done but unconfirmed. Stopped re-slotting; `docs/posting-backlog.md` is the plan. |
| 2026-11-18 | No uploads. Posting confirmed working (5 posts scheduled for Nov 18 by the Mac job). Recorded the image-upload fix in the Chrome prompt doc. |
| 2026-11-19 | Daily check: no uploads; the Mac job scheduled 4 Nov 19 posts. Fixed the "New this week" pack status (approved Nov 16, skipped by mistake) and clarified the Chrome prompt's approval check. Metricool still capped. |
| 2026-11-20 | Daily check: no uploads. The Mac job scheduled 4 posts on Nov 19, including "New this week". Pinterest still not posting. Metricool still capped. CLAUDE.md updated: shirts continue (owner rejected the pause). |
| 2026-11-21 | Daily check: no uploads. The Mac job scheduled 2 posts for Nov 21; the Walking Through carousel was missed (flagged to Shout). Metricool still capped. CLAUDE.md and the change tracker record the owner's approval of the Cyber Specials checklist. |
| 2026-11-22 | Daily check: no uploads. Meta Business Suite is signed out on the Mac, so Nov 21–22 posts didn't go out and the approved Cyber Specials reel is at risk. One urgent HQ to-do for the owner to sign back in. |
| Nov 23 | Daily check: no uploads; Metricool only the 3 known cap failures, nothing queued to Dec 7; marked the Nov 25 pack approved; inventory adds Printify on-model camera ids; CLAUDE.md notes the Mixtape TikTok store is a separate brand |
| Nov 24 | Nov 23 reel missed (Mac job blocked at sign-in); re-dated to Nov 24 6 PM TikTok first; Black Lab Mama reel to Nov 28; both packs READY TO POST; sign-in to-do refreshed; Archie prompt updated to the autonomy rule |
| 2026-11-25 | No uploads; Metricool empty. Nov 24 reels were scheduled by the Mac agent (analytics lag, so Hawk confirms). Mixtape posts moved to direct posting at the noon Mac run after TikTok's scheduling prompt blocked them; the owner's to-do is cleared. Filed the Field Trip worn kit, redesign before/after and Lights Tour. |
| 2026-11-26 | No uploads; Metricool empty. Confirmed the Cyber Specials reel (TikTok 47 views, IG) and the Nice List IG reel posted. Mixtape 00–02 were already live, so 03–07 moved up a day (Dial-Up today). Closed 8 stale owner to-dos on HQ. Filed the 6 new photo packs. |
| 2026-11-27 | No uploads; Metricool empty. TikTok reels at 75 and 62 views. No Mac run on Thanksgiving, so the Black Friday reel became a NOW row, and the Mac job got a catch-up rule (missed rows post next run, oldest first, no duplicates). |
| 2026-11-28 | Mac agent silent since Nov 25 (2 runs missed). Black Friday reel re-dated to today on all networks; owner Mac to-do updated (check the task and Run now). No uploads; Metricool empty. |
| 2026-11-29 | Mac agent silent 3 days. Black Friday reel limited to Nov 29; Cyber Monday re-post of the Cyber Specials reel added for Nov 30. TikToks pre-scheduled earlier went out (79 and 84 views). Plan: Metricool backup from Dec 1. |
| Nov 30 | Dropbox empty; Metricool Dec 1–6 (9 posts) clean; TikTok handle now @milestonemeaning, updated in CLAUDE.md and the Mac steps; Dec 1 TikTok publish is the connection check; Black Friday TikTok confirmed live |
| Dec 1 | Dropbox empty; Metricool 10 posts Dec 1–14 clean; Black Lab + Cyber Monday TikToks confirmed; inventory adds couples video, Mixtape AI test, Seed Starting kit |
| Dec 2 | Dropbox empty. **Dec 1 Metricool TikToks failed ("high spamming risk")**: 5 TikTok-only posts set to draft, TikTok taken off the couples post, 7-row native TikTok pack queued for the Mac (`social/wk-dec2-tiktok-native/`). Pins and FB/IG fine. |
| Dec 3 | Dropbox empty. Dec 2 Metricool posts all out. **Mac Chrome signed out of Etsy/Pinterest/Meta since Dec 1**: 6 Big Cousin pins moved to Metricool (Dec 3–7); one batched owner sign-in to-do. |
| Dec 4 | Dropbox empty; Metricool clean (Dec 3 pins out, 4 posts today). Mac signed in to Etsy/Meta again; TikTok blocked by app safety check; sign-in to-do trimmed. |
| 2026-12-05 | Dropbox empty (ai-scenes, shirts-and-posters). Mac's Dec 4 catch-up worked: Battery TikTok live 6:20 PM, golf TikTok live 4:07 PM, Nice List TikTok + 3 days of Reels scheduled, NYE kit live (4632604539), Seed Starting photos uploaded. Added alt text to 7 pending pins (new ids). reels-v2 pack statuses updated; Sat 6 PM TikTok slot freed for Reel. |
| 2026-12-06 | 4 Leonardo Black Lab Mama scenes reviewed: 3 approved (social/ai-scenes/black-lab-mama/), 1 rejected (cut lettering). Dec 5 pins out; calendar clean. 16 upload-queue rows marked done. Mega Bundle $14.99 recorded in CLAUDE.md; Reel to fix A/B on-screen price. |
| Dec 7 | Daily check: Dropbox upload folder empty; Metricool clean (Dec 5–6 pins out, Dec 7–12 queued, Dec cap 20/20); Mac confirmed Dec 6 TikTok live and Dec 7 scheduled; Room Parent Etsy link 4633814277 recorded. |
| Dec 8 | Daily check: Dropbox empty; Metricool clean (Dec 7 pin out, Dec 8–12 queued); flagged "packing it up" wording on the first-order post to Shout; Grandma POST.md got a no-duplicate check. |

## Reach activity log

| Date | What Reach did |
|---|---|
| 2026-11-17 | Brief 3 (`research/2026-11-17_weekly-brief.md`): first digital-downloads deep dive. Competitor read puts the Mega Bundle at the top of the $4–9 kit market. Proposed a $19.99 complete printables bundle and a $5.99 NYE kit, and flagged Cyber Specials enrollment by Nov 20. |
| 2026-11-24 | Brief 4 (`research/2026-11-24_weekly-brief.md`): $0 of $200, 6 days left. Found that the whole-shop CYBER26 sale puts every shirt at or below cost, and added a Mac job step to narrow it to printables. The Complete Bundle and NYE kit are still unpublished (PDF location unknown). TikTok: golf and humour hooks break out, product-first posts stall at about 100 views; post at 10 AM. Valentine classroom set from Dec 6. Trend list T23–T25. |
| 2026-11-10 | Brief 2 (`research/2026-11-10_weekly-brief.md`): $0 and almost no social traffic (0 Pinterest outbound clicks), so Etsy search carries the season. Top ideas: Nice List family set, Grandpa/Aunt/Uncle tees, baby bodysuit. Backlog re-ranked. |
| 2026-11-08 | First brief (`research/2026-11-08_weekly-brief.md`); started the product-idea backlog, pricing benchmarks and growth playbook. Top ideas: Tooth Fairy Kit and Easter Bunny Kit. |
| Dec 1 | Brief #5 (`research/2026-12-01_weekly-brief.md`): $0, Nov 30 checkpoint missed; Google is our best source, Etsy search 0. Handoffs: printable pins (Shout), NYE kit rebuild if no PDF by Dec 2 (Bob), classroom Valentines from Dec 6 (Bob), CYBER26 end check (Penny). New T31/T32. |

## Hawk activity log

| Date | What Hawk did |
|---|---|
| 2026-11-09 | Last claude.ai run: $0, 0 sales, 17 listings live. Summary copied to `hawk/Hawk-log.md` and HQ. |
| 2026-11-10 | Moved into the team workspace; the first workspace run is Mon Nov 16. |
| 2026-11-16 | Weekly check: $0, 100% behind the Nov 30 checkpoint; traffic is the gap (1 Etsy search visit in 30 days). Etsy fetch blocked (403), so used owner stats. Flagged Cyber Specials enrollment by Nov 20 and a New Year's printable to launch now. |
| Nov 23 | Weekly check: Etsy 403; Printify 0 orders, 42 live; TikTok 653 of ~680 impressions (96%); $0 confirmed, 100% behind Nov 30; one change: TikTok first |
| Nov 30 | Weekly check: $0 (checkpoint $200 missed); Cyber Monday 0 views; TikTok 413 views/week, Mixtape 2 violations; Etsy Search the gap; actions: Mac applies printable SEO, Shout+Bob push reveal + couples before Dec 8, Bob starts classroom Valentines |
| Dec 7 | Weekly snapshot: $89.56 (first order); 84% behind the Dec 15 checkpoint; Complete Bundle found missing from Etsy; 3 actions to Penny/Mac, Mac, Shout/Reel. |
| 2026-12-21 | Weekly check: $128.55 (no new orders), net ~-$21.79, 19 Etsy visits; test cards opened; announcement fix and stats read queued for the Mac. |
| 2026-12-28 | Weekly check: $128.55 (no new orders), net ~-$14.53, 30 Etsy visits, 1 from search; one change: acorn tee front print only at $19.99 (Bob, Penny); digest `hawk/digests/2026-12-28.md`. |

## Penny activity log

| Date | What Penny did |
|---|---|
| 2026-11-11 | First weekly run: paste-ready listing files for the 3 core printables, shirt title fixes for Bob, pricing table synced to Printify, sale calendar (Dec 15–23 sale proposed). No caption price mismatches. |
| 2026-11-14 | Tag refresh (owner asked): 5 stale or weak tags swapped on 18 Printify products; tags pushed to Etsy for the 17 live ones. |
| 2026-11-18 | Weekly check: all 37 Printify prices match the plan; Big Cousin kids tee AI note fixed; 3 over-long draft tags fixed; captions match prices; card `ap-penny-listings-nov18` (Cyber Specials, Nice List Kit ads, publish bundle + NYE kit). |
| 2026-11-25 | Audited all 53 Printify products: every price clears the 20% floor, titles ≤140, AI line present; fixed 3 over-length Cookie Exchange tags. Queued the Field Trip and Snow Day worn kits (waiting until live) and the HOLIDAY20 printables-only sale (Dec 15–23) for the Mac agent. Captions match live prices. |
| Dec 2 | Weekly check: all 62 products ≥20% margin; golf prints + 3 drafts got gift-search/WHO lines; captions match live prices; Thursday CYBER26-ended check queued. |
| Dec 23 (eBay) | published the front-only Big Brother sweatshirt once from Printify's website; it failed ("Unexpected error occurred. Please contact support for help."). Not live, no copy on eBay. Needs Printify support. |

## Bob activity log

| Date | What Bob did |
|---|---|
| 2026-11-08 | First daily Printify draft: Big Cousin kids tee (6af0cee97a7a4ea34b0b0fe3). |
| 2026-11-09 | Published the Big Cousin kids tee to Etsy (listing 4613415513); drafted the Big Cousin toddler tee (6af20dc1fdce7ca0fe081e2e), waiting for approval. |
| 2026-11-11 | Published the Nov 10 batch (Nice List kids tee, Grandma tee, Big Brother sweatshirt, kids Big Sister tee). Batch 2: Nice List adult and toddler tees, Big Sister sweatshirt. |
| 2026-11-10 | Published the toddler Big Cousin tee (listing 4614211984). First 3-a-day batch: Nice List kids tee, Grandma adult tee, Big Brother youth sweatshirt, on one HQ card. |
| 2026-11-12 | Published the Nov 11 batch (Nice List adult and toddler tees, Big Sister sweatshirt). Applied the 3 kids-tee title fixes. Batch 3 drafts: Grandpa tee, Cookie Taster kids tee, Big Brother toddler sweatshirt (new bp 1644). Made first-photo images for the Nice List Kit and the Mega Bundle. |
| 2026-11-13 | Nothing to publish (batch 3 pending). Batch 4 drafts: Aunt tee, Cookie Taster toddler tee, Big Sister toddler sweatshirt. Backlog extended to 23. |
| 2026-11-14 | Published 6 approved shirts (batches 3 and 4). Batch 5 drafts: Uncle tee, Nice List youth sweatshirt, Nice List adult crewneck (new bp 49). Backlog extended to 26. |
| 2026-11-15 | Nothing to publish (batch 5 pending). Batch 6 drafts: Cookie Baker adult tee, Cookie Taster youth sweatshirt, Big Cousin toddler sweatshirt. Backlog extended to 29. |
| 2026-11-16 | Published batches 5 and 6 (6 listings). First trend-led batch: Cookie Crew kids tee, Hot Cocoa crewneck, pickleball tee. |
| 2026-11-17 | Published batch 7 (first trend-led). Batch 8 drafts: Reindeer in Training kids tee, Coffee crewneck, 100 Days teacher tee. Trend list topped up (T10–T12). |
| 2026-11-18 | Published batch 8 (Reindeer kids tee, Coffee crewneck, 100 Days teacher tee). Batch 9 drafts: Not Sorry About the Tree cat crewneck (Christmas slot), Hello 2027 NYE tee (T8), Class Valentine Distributor kids tee (T9). T7 skipped: CLAUDE.md still says a dateless big-sibling tee is "not now". |
| 2026-11-19 | Batch 9 rejected by the owner (left unpublished). Thursday work: lifestyle photos for the Nice List Kit and Mega Bundle. No shirt drafts; asked on HQ `ap-bob-shirts-nov19` whether to pause shirts for printables. |
| 2026-11-20 | Nothing to publish. Batch 10 drafts: Grandma crewneck (#25), Sideline Parent soccer crewneck (T11), plant-parent tee (T12). Trend list topped up with T13–T16. |
| 2026-11-21 | Nothing to publish (batch 10 pending). Batch 11 drafts: Grandpa crewneck (#26), Kindergarten teacher team tee (T10), dog-parent tee (T13). Trend list topped up with T17–T18. |
| Nov 22 | Published batch 10; backs + 20% prices on 12 toddler/youth items; 3 Comfort Colors retail drafts (card `ap-pf-batch-2026-11-22`); reveal-front redesign of the live kids tees blocked by a permission check |
| Nov 23 | Published batch 12 (3 Comfort Colors tees); batch 10 links complete; 3 new drafts (Lights Tour, Chapter Chasers, Rest Day) on `ap-pf-batch-2026-11-23`; redesign rollout still paused on the permission block |
| Nov 24 | First no-tap day: published Lights Tour Committee (listing 4624782705); rolled the "Promoted by Santa" reveal fronts onto the 3 live kids tees (backs kept; before/after in `listings/printify/redesign/`); new draft Field Trip Survivors Club (T20) 6b05d4c93bd19e59d60273e1 with its worn kit. |
| Nov 25 | Published Chapter Chasers (4625581199); new fronts on the 3 toddler reveal tees; new draft Snow Day Committee (T23) with worn kit; bundle/NYE PDFs not reachable from the cloud, so asked the owner where they are on the Mac. |
| Nov 26 | Published Rest Day (4626334094); redesigned the Big Brother/Sister youth sweatshirts and the Grandma tee (new adult "Official" lockup); new draft Sourdough Starter Club (T24) + worn kit; Grandma photo pack queued (youth sweatshirt cameras not found yet). |
| Nov 27 | Published Field Trip Survivors (4627001872); redesigned the Grandpa, Aunt and Uncle tees; photo packs and story photos for those 3; new draft Puzzle Night Society (T25) + worn kit; trend list T26–T27 added. |
| Nov 28 | Published Snow Day (4627679915); redesigned the Nice List kids and toddler tees and the Grandma crewneck; Nice List kids photo pack queued; new draft Bottomless Brunch Society (T21) + worn kit; Mixtape crewnecks confirmed live. |
| Nov 29 | Published Sourdough Starter Club (4628361454); redesigned the Nice List adult tee, crewneck and youth sweatshirt (the Nice List line is done); new draft Mile Club 2027 (T27) with a worn kit; queue: Puzzle Night, Brunch, Mile Club |
| Nov 30 | Published Puzzle Night (4629129483); Cookie Taster kids/toddler/youth sweatshirt redesigned; new draft Seed Starting Society (T26) + worn kit; queue: Brunch, Mile Club, Seed Starting |
| Dec 1 | No publish (Mulled crewneck used the slot). Cookie Baker adult tee redesigned; new draft Snack Board Society (T28) 6b0f0f00d44f481a6a0c9de3 + worn kit; queue No Nog Dec 2 → Snack Board Dec 6 |
| Dec 2 | Published No Nog Regrets (4630780243); Reindeer in Training + Cookie Crew kids tees redesigned; new draft Room Parent Committee (T31) 6b10606b683ba99dde0cca99 + worn kit, queued Dec 7 |
| Dec 3 | Published Bottomless Brunch (4631586765); Coffee, Dinker and Hibernation Club redesigned (trend-v3); new draft Soup Season Society (T32) 6b11b209e81cbe88d202efc3 + worn kit, queued Dec 8 |
| Dec 4 | Published Seed Starting Society (4632390908); Plants, Sideline Parent and 100 Days redesigned (trend-v3, trend shirts done); new draft Backyard Birding Society (T30) 6b1303876089914595015bd2 + worn kit, queued Dec 9; added T33–T34 for Reach |
| Dec 5 | Published Snack Board Society (4633119849); redesign rollout complete (only the owner-chosen bold couples pair remains); new draft Morning Walk Club (T33) 6b14549ecb9da4b10d05def5 + worn kit, queued Dec 10 |
| Dec 6 | Published Room Parent Committee; built the owner-priority personalized Big Sister toddler sweatshirt draft 6b15a62cd3cf4df8eb0e64e8 ($43.99); Mac job step 0c adds the Name + Year personalization layers and publishes |
| Dec 7 | Published Soup Season Society (4634613494); built Thrift Haul Society draft 6b16f7a4bafafbd0540bb86b + worn kit; queue Mile Club Dec 8 → Thrift Haul Dec 11. |
| Dec 8 | Published Mile Club 2027; built Love Letter Society (Valentine's) draft + worn kit; queued Dec 12. |

- **Dec 11 (backlog sprint, owner ask):** 9 Printify drafts (retail19 + retail20: Book Swap, Kitchen Rules, Snack Distribution, Muddy Paws, Group Chat, Date Night, Hundred Day Club, Egg Hunt kids, Classroom Card kids held for owner OK), worn kits + photo packs; 3 fillable 2027 printables (Tooth Fairy Add-On, Easter Egg Hunt Clues, First Communion); humor pins batch 2 + TikToks; `SHOUT_backlog-2027_campaign.md` (Valentine's + printables launch pins; Hawk metrics: pin impressions, saves, outbound clicks at 7 days).

- **Dec 11 (Archie):** Dropbox empty; Metricool clean; Dec 9–10 TikTok/IG out, FB Dec 10 1 of 2 (flagged to the Mac); inventory updated for the backlog sprint.

- **Dec 11 (Reel):** built `nicelist-a` (A/B hook A, Wed Dec 16, 8/8); B = `nts-santaletter` (Dec 22). Dec 12 posts were already ready.

- **Dec 11 (Bob run):** published Love Letter Society 4637999108; NYE kit 6 → 12 pages + photo 1 grid (Mac to swap files).

- **Dec 12 (Archie):** calendar clean; CLAUDE.md synced (EARLY20, eBay live, boosts); cookie-note TikTok re-rendered at the $11.99 sale price; TikTok Dec 11 recheck Dec 13.

- **Dec 12 (Reel):** built Mon Dec 14 `ninepm` TikTok (8/8); Dec 13 already ready.

- **Dec 12 (Bob run):** published Love Letter Keeper 4638742319; Game Night Score Book printable built (Mac lists Dec 13); Love Letter pair photo queued.

- **Dec 13 (Archie):** Dropbox/Metricool empty; TikTok Dec 11 confirmed; Dec 12 evening posts recheck Dec 14; inventory updated.

- **Dec 13 (Reel):** built `cocoamenu` (Dec 17) and `nyefill` (Dec 20), both 8/8.

- **Dec 13 (Bob run):** score book photo 2; Date Night Chair/Co-Chair pair (new 6b1ee0b3277d86d2dc0d5f15) + worn kits.

- **Dec 13 (Shout weekly):** `SHOUT_wk-dec21_campaign.md` (Dec 21–27: Nothing-to-ship TikToks, Christmas Day thank-you, Dec 26 NYE pivot, ZOOM IN NYE); wk-dec14 plan updated (EARLY20 prices, built videos, eBay caption line, Love Letter pair replaces the thrift card). Hawk metrics: printable orders Dec 21–24, TikTok 48 h views, nicelist A/B, NYE views Dec 26–31.

- Dec 14, Riff (weekly, fired Dec 13 4:19 PM, done Dec 14): built `mixtape/wk-dec14-pack/` with 4 nostalgia TikToks: toy catalog 1993 (Mon), game cartridge 1996 (Wed), VCR timer 1995 (Fri) and dial-up interrupted by the phone 1999 (Sun). All are fully animated, with af_nicole voice (Kokoro reinstalled), question endings, 10–11 s and about 3 MB each. Frame check: at most 1 near-identical frame in a row. No products. None of last week's 4 videos shows as posted on HQ (the Mac's browser was signed out), so Tue, Thu and Sat carry them, oldest first. Generator: `mixtape/tools/gen_dec14.py`. The Mac's job step for Mixtape is updated.

- Dec 14, Archie (7:17 AM run, done at 12:55 PM): Dropbox `shirts-and-posters/` is empty. Nothing is in Metricool for Dec 14–21. Posting checks: Dec 12 shows TikTok 2 (132 views), Instagram 2 and Facebook 1; Dec 13 shows TikTok 2 (40 views), Instagram 1 and Facebook 0 so far (recheck Tuesday). Synced CLAUDE.md with the Dec 13–14 HQ decisions: a new section for the Board of Advisors and the 90-day plan ($60 loss limit to mid-March, keep listing, no new printables until one sells, prices kept, narrower search phrases), the Dec 31 targets, the first eBay sale and the Big Sister keepsake draft (don't publish it or edit it through the API).

- Dec 14, Reel (9:37 AM run): Tuesday's 10 AM TikTok (salelaunch) was already built and gated 8/8, with no 6 PM slot. Built Reach's Dec 13 promo rec ahead: `social/reels-v2/scorebook/` (Game Night Score Book: score argument, then the printer, then the wager cards, $4.99), 12 s, cb-2 voice, still run 4, gate 8/8. It's ON HOLD in `social/TIKTOK_reels-v2_pack.md` until the listing is live. Low-resolution page previews are in `social/reels-v2/assets/gn-*.jpg`.

- Dec 14, Reach (daily market read, 12:43 PM): `research/daily/2026-12-14.md`. No new Mac 100-product read today, so market rows carry over from Dec 13. Facts used: Etsy Search sent 0 of 70 visits in 7 days; family-role and lab items are what sells; the Big Sister keepsake went live. Recs: publish Group Chat Society from the queue; build a Big Brother keepsake draft to pair it (owner OK before publishing); keep the pair matched; Big Sister photo 1 = girl render; promo 'her name on the shirt'; HOLIDAY20 check. Library rows added to all 7 market files. Tomorrow's searches lean toward siblings, labs, golf and Galentine's.

- Dec 14, Bob (1:13 PM run): published Group Chat Society https://www.etsy.com/listing/4640218575 (Reach pick). Built the Personalized Big Brother keepsake sweatshirt 6b203251ed8b2e259806b7ba, a draft that waits for the Mac's personalization check and the owner's OK (oak leaf + acorn, His name + Year text layers, $43.99, art `design/apparel-kit/keepsake-brother.html`; API text layers needed scale 0.275 / 0.16). Queued the girl on-model render as Big Sister keepsake photo 1 and the Group Chat Ivory hero as photo 1. CLAUDE.md updated (keepsake live, Group Chat link, Big Brother draft). No redesigns due.

- Dec 14, Hawk (weekly, 7:43 PM): $128.55 from 2 orders (Etsy + eBay, checked in Printify), 23% of the $550 Dec 15 checkpoint. Net about -$13.79 (Etsy Ads Dec 8–14 and the Mega Bundle boost estimated at their caps; boosts and eBay costs added to the ledger). 70 Etsy visits, 0 from search. TikTok 807 views (was 376). Mixtape 0 posts. Top 3: Mac confirms HOLIDAY20 + clears the TODAY FIRST rows; Penny narrow-phrase edits; Mixtape posting. Updated Hawk-log, ledger, change-tracker 'Seen afterwards' (6 rows), HQ shop/ledger + goal.

## Open items from Hawk's pipeline (Nov 9)

These printables are overdue or due soon in Hawk's goal plan. They need the owner's go-ahead before Bob builds them in full, and Reach should rank them in the next brief:
- all-sports awards pack (due Nov 8)
- Nice List Kit in 2 more colour themes (Nov 12)
- New Year's Eve kit (Nov 15)
- Winter Break kit (Nov 19)
- gift tags and thank-you notes (Nov 26)

Merging the two tooth fairy kits into one listing is an Etsy edit: Penny writes the copy, and the owner makes the change.

## Open items for Shout

1. **Etsy Share & Save links** (Shop Manager → Marketing → Share & Save) for every listing. Sales from these earn a fee credit. Put them in the Instagram and TikTok bio links and the Pinterest pin links. The owner has to generate them, because Claude has no Etsy access.
2. Listing links for the shirts and golf posters, so Pinterest pins can link straight to them.
3. Real product photos of the shirts and posters.
- 2026-12-08 Reach: brief 6, digital downloads deep dive (D19–D21), T36–T37, hand-offs to Penny (Complete Bundle copy), Bob (classroom Valentines), Shout (HOLIDAY20 printables push).
- 2026-12-09 Shout: SHOUT_wk-dec14_campaign.md (HOLIDAY20 printables push, Dec 14–20). Metrics: sale orders, TikTok 48 h views, ZOOM IN shares, pin clicks.
- 2026-12-09 Archie: calendar clean; Moments pin re-routed to Chrome; synced the 2027 printables build order (Valentines/100th Day dropped) into memory and research.
- 2026-12-09 Reel: built ahead the Dec 15 HOLIDAY20 launch TikTok (salelaunch, cb-2, gate 8/8); Dec 10–12 were already built. No Reach promo rec yet (first daily read 12:43 PM).
- 2026-12-09 Bob: published Backyard Birding Society; built the Complete Bundle first photo and Mega Bundle what's-included grid (Reach Dec 9 recs); Dec 10 slot goes to the Complete Bundle (Mac).
- 2026-12-09 Penny: Complete Bundle copy ready for the Mac (Dec 10); 2 worn-kit rows queued; prices unchanged; captions match.
- 2026-12-10 Archie: calendar clean; Dec 11 IG/FB Reel re-flagged for the Mac; model-photo-mix decision written into memory.
- 2026-12-10 Reel: Fri Dec 11 already built; built ahead the Complete Bundle 'whole Christmas week' TikTok from Reach's promo rec (social/reels-v2/bundleweek/, gate 8/8), for Thu Dec 17 6 PM if the bundle is live and on sale.
- 2026-12-10 Bob: no publish (bundle's day); fixed Big Sister toddler tee (front, back, $26.99, pack); Nice List Kit what's-included grid; built Love Letter Keeper (couples partner) + worn kit; queue Love Letter Society Dec 11, Keeper Dec 12.
- 2026-12-19 Archie: first working run since Dec 14; calendar empty, Dec 17–19 posts confirmed; CLAUDE.md and inventory synced.
- 2026-12-19 Reel: built Sun Dec 20 10 AM Morning Walk Club TikTok (social/reels-v2/morningwalk/, Reach Dec 19 promo rec, cb-2, gate 8/8), READY TO POST; nyefill held until the 12-page NYE files are live.
- 2026-12-20 Archie: Dropbox empty, calendar empty, Dec 18–20 posts confirmed (TikTok 2, IG 4, FB 4, Pinterest 5); nothing to fix.
- Dec 20, Reel: no new build needed (Dec 21–24 nts videos ready); Dec 26 NYE story + Valentine's pair post due on the Dec 25 build.
- Dec 20, Bob: published Date Night Chair (4644907845); photo-1 rows queued; Co-Chair next (Dec 21).
- Dec 21, Bob: published Date Night Co-Chair (4645616401); Hundred Day Club next (Dec 22).
- 2026-12-20 Shout (weekly): built `social/wk-dec21-addendum/` (READY TO POST): Date Night pair IG Dec 22 + FB Dec 24, black lab valentine IG Dec 26, Morning Walk TikTok re-slotted Dec 27; Schedule-not-Share rule and HOLIDAY20 check added. Metricool still capped (Mac posts natively). Campaign file: `social/wk-dec21-addendum/SHOUT_wk-dec21-addendum_campaign.md`.
- 2026-12-21 Archie: Dropbox empty, calendar empty; Dec 19–20 posts out (TikTok 3, IG 5, FB 4, Pinterest 4). Only miss: Dec 20 Morning Walk TikTok, already re-slotted Dec 27 by Shout. CLAUDE.md matches HQ.
- Dec 21, Reel: no new build needed (Dec 22–24 already READY TO POST, 8/8); Reach Dec 20 promo rec queued for the Dec 25 build.
- 2026-12-22 Archie: Dropbox and calendar empty; fixed NYE 12-page leftovers before the Dec 26-27 posts; synced CLAUDE.md; closed 2 setup to-dos. TikTok Dec 20-21 unconfirmed, recheck Dec 23.
- Dec 22, Bob: published Hundred Day Club (4646399068); built the Big Brother acorn crest toddler tee draft + worn kit; Muddy Paws next (Dec 23).
- 2026-12-22 Reach: brief 7 (deep dive D22–D24, owed Jan–Mar lineup, Milo first pass, Kit picked for email, 3 pitches). Hand-offs: Penny (Hundred Day title A; tooth fairy as update, not new listing), Shout (ads off Christmas items Dec 24), Bob (T39, front-only Big Sister, T43 cost check), Hawk (Ads figure), Mac (email form, Insights).
- 2026-12-23 Shout (Mack's run, first pass): Dec 23 TikToks and pins confirmed queued; Dec 24 9 AM TikTok not scheduled (no file upload in this run); Etsy read 100/100 on HQ; 48 h TikTok 13 and 24 views; 1 reply, 4 compliments; one accidental repost, reported on HQ.
- 2026-12-23 Archie: Dropbox and calendar empty; TikTok and pins for Dec 20-22 all confirmed; Metricool's December limit is used up, so Dec 24 9 AM TikTok needs a Mac upload; Milo's Big Sister AI video held (print mismatch); Hundred Day video released for Jan 3.
- 2026-12-23 Reach: daily read (100 products); Book Swap front-only crewneck to Bob for Dec 24; Muddy Paws photo 1 must show the lab; first-frame payoff rule to Reel; Milo's Dec 21-22 reports logged, no new one.
- 2026-12-23 Reach: Milo's R-1223 and X-1223 handled; test order now coach poster (earliest Jan 7), teammate poster (from Jan 21, planned April), rest wait for 3 askers.
- 2026-12-24 Reach: daily read (morning run); Love Letter front-only crewneck to Bob for Dec 26, Classroom Card tee as fallback and Dec 27 pick; coach poster check; no Milo report yet.
- 2026-12-24 Reach (1:12 PM run): Milo's R-1224 handled (room parents, PTA). 4 recs unchanged. Class-signed room parent poster parked until the coach poster readout; asker count corrected to 5 people; note on the Hundred Day card.
- 2026-12-23 Bob: published Muddy Paws (4647009418); built the Book Swap crewneck draft + worn kit (Dec 24); front-beside-back photo queued; eBay sweatshirt still not live, Chrome steps written.
- 2026-12-24 Penny (with Tally and Cora, 1:12 PM run): no new orders or messages; Big Sister toddler tee text fixed on Etsy; AI-photo line synced to 25 Printify descriptions, unpublished; eBay Black Lab Mama Ivory raised to 3 per size.
- 2026-12-23 Penny: Hundred Day version A live 8:25 AM ET (Hawk: clock); Muddy Paws photo 1, title, tags; 2 more titles; Book Swap draft text; toddler sweatshirt price card on HQ; eBay sweatshirt blocked by Printify sign-in in Chrome.
- 2026-12-23 Hawk: test cards completed (2 of 2 open). Hundred Day clock started Dec 23; Penny swaps to version B Dec 30; scored Jan 6; second reading Jan 11-24. eBay card closes Jan 4.
- 2026-12-23 Reel: built bookswap (payoff line on frame 1, 8.0 s, gate 8/8), ON HOLD until the Book Swap crewneck is live; no other build while uploads are blocked.
- 2026-12-23 Shout and Tally (Mack's run, second pass): 7 PM TikTok confirmed; upload queue checked against Etsy (15 stale rows closed, no edits needed, rest need a Mac upload); stats, Ads and fees read; no new orders on Etsy or eBay.
- 2026-12-24 Bob (Mack's run, first job): 7 cut-off prints fixed and republished; packs and Grok scenes rebuilt; Etsy photo swaps queued for the Mac; cut-off check added. 4 tiny cut-offs left.
- 2026-12-24 Shout, Tally and Cora (Mack's morning run, first pass): no new orders or messages; eBay tee shipped, tracking matches; NYE pins already scheduled for Dec 26-27; Etsy read 100/100; stats 10 visits; HOLIDAY20 ended, prices normal; Etsy Ads still on at $1 a day (reported).
- 2026-12-24 Archie (Mack's morning run): Dropbox and calendar empty; no sale or late-Christmas captions left; replaced a wrong "12 pages" New Year's image in the Dec 27, 28 and 31 posts; CLAUDE.md synced (Big Sister front-only Dec 25, sale ended). TikTok Dec 23-24 unconfirmed.
- 2026-12-24 Bob (Mack's morning run): published Book Swap crewneck (4647798993), today's one listing; 3 small cut-offs fixed and republished; front-only Big Sister sweatshirt ready for Dec 25; built Love Letter Society crewneck for Dec 26; photo rows queued.
- 2026-12-24 Reel (Mack's morning run): Book Swap video released, Morning Walk rebuilt, Love Letter pair built (all 8/8, READY TO POST for Milo, Dec 27-28); no passing video for live-products TikTok rows 5, 11, 14, 18; 7 replaced, 16 skipped.
- 2026-12-24 Shout, Penny and Tally (Mack's morning run, second pass): Etsy Ads paused on the owner's choice; both NYE pins already correct (6 pages); announcement fixed; boy photos moved last on 4609447926; prices right after the republish; 5 search edits; no new orders; upload list in `docs/uploads-2026-12-24.md`; production partner missing on most made-to-order listings.
- 2026-12-25 Shout (Mack's run, first pass): 3 pins confirmed for Dec 26-27, none missing; Etsy read 100/100 for Reach; stats 17 visits, 0 orders, 0 from Etsy search; 10 Pinterest saves; Mixtape not posted.
- 2026-12-25 Archie (Mack's run): Dropbox and calendar empty; Dec 26 to Jan 3 clean (no Christmas, no sale, 6 pages); replaced a repeated New Year's picture on Dec 31 and wrote a spare Dec 30 post; Dec 23-24 TikToks confirmed; R-1225 safe; 2 worn kits filed.
- 2026-12-25 Reach (Mack's run): daily read; Winter Rules Society golf crewneck to Bob for Dec 27; Santa off the Big Cousin toddler tee (Bob, Penny); Love Letter photo 1 in Light Pink; New Year's Eve video for Dec 30; Milo's R-1225 handled, no change to tests.
- 2026-12-25 Bob (Mack's run): published front-only Big Sister sweatshirt (4648470200, $29.99); built Winter Rules golf crewneck for Dec 27; Santa off the Big Cousin toddler tee (Penny: text today); Light Pink Love Letter photo ready; eBay Black Lab Mama slot 1 is the AI scene (Penny).
- 2026-12-25 Reel (Mack's run): built `nye-today` for Wed Dec 30, 10 AM (New Year's kit, 9 s, 8/8); A/B hook pair is `nye-early` (Dec 26) vs `nye-today` (Dec 30).
- 2026-12-25 Penny and Tally (Mack's run, second pass): Big Cousin toddler text fixed; expired Christmas line off 58 listings; production partner on 65 (71 of 77 done); new listing gate on 4648470200; NYE label note; no new orders. Open: 13 eBay photo-1 swaps need a session that can drag photos.
- 2026-12-26 Shout (Mack's run, first pass): Dec 26 New Year's pin live, 2 pins scheduled; Santa hat taken off the Dec 28 golf humor image; 2 pin uploads listed for the Mac; Etsy read 100/100; stats 24 visits, 0 orders, 0 from Etsy search; 10 saves; Mixtape not posted.
- 2026-12-26 Archie (Mack's run): Dropbox and calendar empty; every Dec 26 to Jan 3 image and video opened, all clean; 2 Christmas Mixtape videos put on hold; today's 10 AM TikTok unconfirmed in Metricool; Muse list changes sent to Mack.
- 2026-12-26 Reach (Mack's run): daily read; Love Letter Keeper crewneck to Bob for Dec 28; Santa off the two Big Brother tees (Bob, Penny); pair photo; golf humor video for Dec 29, 7 PM; no Milo report today, R-1225 follow-ups handled.
- 2026-12-26 Bob (Mack's run): published Love Letter Society crewneck (4649044161); Santa off both Big Brother tees (Penny: text today); built Love Letter Keeper crewneck 6b30093d0fefbf347206c1c0 for Dec 28 with pair photo; kids Big Brother photo pack rebuilt (upload).
- 2026-12-26 Penny and Tally (Mack's run): Big Brother tees year-round text; production partner on all 78; Christmas line off 19 eBay listings; Love Letter crewneck gate; Keeper name clear for Dec 28; no new orders. eBay mockup back as photo 1 on all 13; all 19 eBay ads at 5%; AI box ticked on 2. Mack: replace the kids Big Brother video (still names Santa).
- 2026-12-26 Reel (Mack's run): Winter Rules golf video for Tue Dec 29, 7 PM (`social/reels-v2/winterrules/`, 8/8); waits for the listing number.
- 2026-12-27 Shout (Mack's run, first pass): NYE pin live, 2 pins scheduled; Dec 30 Black Lab pin listed for the Mac (title fixed); Etsy read 100/100; stats 29 visits, 0 orders, 1 from Etsy search; 15 saves; Mixtape not posted.
- 2026-12-27 Archie (Mack's run): Dropbox and calendar empty; Dec 26 TikTok confirmed, today's 10 AM unconfirmed; Black Lab Mama not seen on Meta Dec 26, swap for the repeated Jan 1 Date Night post sent to Mack; Jan 2 and 3 pins added to the upload list.
- 2026-12-27 Reach (Mack's run): daily read; Snack Distribution crewneck to Bob for Dec 30, slots Dec 29 to Jan 6 filled or marked open; Santa off the Big Sister poster (Bob, Penny); Easter clues recommended for Jan 4 instead of Jan 18; tooth fairy pages go into the live kit; snack humor video to Reel for Jan 2. No Milo report.
- 2026-12-27 Bob (Mack's run): published Winter Rules golf crewneck (4649665973); Santa off the Big Sister poster 4634962026 (Penny: text today); Etsy versions of worn-kit videos without "link in bio"; built Snack Distribution crewneck 6b315b5778a1624730027fa8 for Dec 30; Easter clues cover and PDFs rebuilt for Jan 4.
- 2026-12-27 Shout (Mack's run, weekly plan): `social/wk-dec28-plan/` built, 4 new images, upload rows 7 to 9 added; nothing posted.
- 2026-12-27 Reel (Mack's run): snack counter video for Sat Jan 2, 7 PM (`social/reels-v2/snackcrew/`, 8/8), waits for the Dec 30 listing number; Winter Rules row completed (4649665973).
- 2026-12-27 Penny and Tally (Mack's daily run, second pass): no new orders; golf crewneck gate done; Big Sister poster text without Santa; Fine Art posters $27.99; 3 titles; AI box on 25 more (40 of 89); mugs and one eBay print still say Santa (Bob).
- 2026-12-28 Shout (Mack's run, first pass): 8 pins confirmed, one a day through Jan 4; Etsy 30 visits, 0 orders, 1 from search; eBay 2,083 impressions, 5 views, 0 sold; bestsellers 100/100; TikTok Top Products page gone, hashtags read; 14 saves; Mixtape not posted.
- 2026-12-28 Archie (Mack's run): Dropbox and calendar empty; Jan 2 TikTok is `snackad` only; Jan 4-6 7 PM held; Jan 5 pin ready for the owner's yes; three TikToks (Dec 27 x2, Dec 28 10 AM) unconfirmed; Easter and Tooth Fairy pins need new images.
- 2026-12-28 Reach (Mack's run): daily read; Jan 2 Book Swap tee, Jan 3 Egg Hunt tee front-only or empty; couples titles to "matching couple" (Penny); coach poster needs a name field and a marker check; acorn tee photo 1; no Milo report.
- 2026-12-28 Bob (Mack's run): published Love Letter Keeper crewneck (4650424994); Santa off 6 live sibling listings and the eBay Big Brother draft (Penny: text today); built Kitchen Rules crewneck 6b32af43e5eb192e2b03de8c for Jan 1; acorn tee photo 1 and crest fixed for Dec 31; coach poster has a "Coach's name" text layer (Mac check open); photo packs rebuilt (uploads).
- 2026-12-29 Reel (Mack's run): humor test `partyover` for Wed Dec 30, 7 PM, and `lookout` rebuilt (front print, $19.99) for Thu Jan 7, 7 PM, both 8/8; Plan J text and images updated.
- 2026-12-28 Reel (Mack's run): Big Brother acorn tee video for Thu Jan 7, 7 PM (`social/reels-v2/lookout/`, 8/8), waits for the Dec 31 listing number; Jan 4 to 6 left free.
- 2026-12-28 Penny and Tally (Mack's run, second pass): 0 new orders; 6 sibling listings without Santa on Etsy and in Printify; Keeper crewneck gate done; "matching couple" titles on 2; 10 of 10 edits used; AI box 66 of 90; 3 videos still say Santa (uploads); front-only Big Brother sweatshirt needs photos (Bob).
- 2026-12-29 Shout (Mack's run, first pass): 10 pins confirmed through Jan 4, none doubled; Etsy 7 days 34 visits, 0 orders; bestsellers 100/100 plus sibling prices; 12 saves; no Pinterest messages; Mixtape not posted.
- 2026-12-29 Archie (Mack's run): Dropbox and calendar empty; Dec 27-28 posts confirmed; listing dates moved by the sibling block fixed in CLAUDE.md, the upload queue and 2 listing files; snack TikTok marked on hold.
- 2026-12-29 Reach (Mack's run): daily read and brief 8; Big Sister flower tee to Bob for Dec 30, then name sweatshirts; back prints off 6 sibling tees at lower prices proposed to the owner; spare eBay suppliers named; teardown, five groups and three pitches done; Milo's six reports handled. Use-case finder run 1: state float project (California).
- 2026-12-29 Bob (Mack's run): published the Big Brother acorn tee (4651075880, $19.99); built the Big Sister flower tee 6b33d136dc7b484d1d09a120 for Dec 30 and the front-only photo set for 4645778550; read front-only costs ($11.02 toddler, $7.36 kids); upload rows 5 and 6 open.
- 2026-12-29 Bob (Mack's run, second job): back print off 6 live sibling tees, toddler $19.99 and kids $16.99 (owner's yes); 6 front-only packs built; upload rows 7 to 12 open and urgent.
- 2026-12-29 Penny and Tally (Mack's run, second pass): 0 new orders; acorn tee gate and shorter title; Christmas out of the Holiday field on 4 sibling listings; photo-timing line on 6 sweatshirts; Love Letter pair linked; poster tag test; AI box 90 of 91; big cousin phrases convert best (Reach); kids tees need a real size chart photo (Bob).
- 2026-12-30 Shout (Mack's run, first pass): noon Big Cousin pin live; 8 pins scheduled through Jan 4, none from Jan 5; Instagram-style posts also land on our Pinterest board "Social"; Etsy 7 days 63 views, 37 visits, 0 orders; bestsellers 100/100; 12 saves; no messages; Mixtape not posted.
- 2026-12-30 Archie (Mack's run): Dropbox and calendar empty; Dec 29 posts confirmed; sibling rules added to Bob's and Reel's job files and skills; coach poster date Jan 14 everywhere; owner's Big Sister video for Dec 31 needs a product check by Milo.
- 2026-12-30 Reach (Mack's run): daily read; Big Cousin acorn tee to Bob for Dec 31, name sweatshirt once the field is tested; bigger prints; first photo swap on 4618717339; grade-team line on Hundred Day Club; Milo's seven files handled.
- 2026-12-30 Bob (Mack's run): Big Sister flower tee live (4652013129, $19.99); Big Cousin acorn tee built for Dec 31; size chart photos for the 3 kids tees; Big Sister name sweatshirt drafted, name field open; uploads in `docs/uploads-2026-12-30.md`.
- 2026-12-30 Penny (Mack's run): 10 edits; flower tee gate, Hundred Day version B, cousin sweatshirt photo order, kids tee sizes, photo-timing lines; audit of 93 clean; prices clear the floor; Insights on cousin sweatshirts and the float kit.
- 2026-12-30 Reel (Mack's run): `soup19` (Soup Season tee) for Sat Jan 2, 7 PM, 8/8; 3-a-day test still on hold.
- 2026-12-31 Shout (Mack's run, first pass): noon Big Brother pin live; 6 pins scheduled through Jan 4; Etsy 7 days 33 visits, 51 views, 0 orders; bestsellers 111; 12 saves; no messages; Mixtape not posted.
- 2026-12-31 Archie (Mack's run): Dec 30 posts confirmed; Black Lab Mama price question settled (Etsy $28.99, eBay $38.99, both right); last two Jan 15 coach poster dates now Jan 14; owner's Grok clips inventoried, on hold.
- 2026-12-31 Reach (Mack's run): daily read; Big Brother name tee ($19.99) to Bob for Jan 2; Big Sister name sweatshirt keeps Jan 1 as a single try, no brother or cousin version yet; paired photo for the acorn and flower tees; Milo's four files handled.
- 2026-12-31 Bob (Mack's run): Big Cousin acorn tee live (4652737279, $19.99); photo pack for the Big Sister name sweatshirt, ready for Jan 1; Big Brother name tee drafted for Jan 2 (6b36a21b956d909d2a037598), name field open; pair photo for the acorn and flower tees; uploads in `docs/uploads-2026-12-31.md`.
- 2026-12-31 Reel (Mack's run): `nodiapers` (Big Cousin acorn toddler tee) for Fri Jan 8, 7 PM, 8/8; 3-a-day test still on hold.
- 2027-01-01 Reel (Mack's run): `noname` (Big Sister toddler sweatshirt with a name) for Sat Jan 9, 7 PM, 8/8; humor test read early (0 vs 1 view, no winner); 3-a-day test still on hold.
- 2026-12-31 Penny, Bob's editor step, Shout's queue and Tally (Mack's run, second pass): cousin acorn tee gate done; name field on and tested on the Big Brother name tee, unpublished; flower tee line on the Big Sister poster; coach poster description done; queue triaged; no new orders. Bob: Christmas mockups off the coach poster before Jan 14.
- 2027-01-01 Shout (Mack's run, first pass): 5 pins scheduled through Jan 4, none doubled; Etsy 7 days 26 visits, 1 from Etsy search, 0 orders; bestsellers 100; 12 saves; no messages; Mixtape not posted.
- 2027-01-01 Archie (Mack's run): Dec 31 posts confirmed, including the owner's Big Sister video on all three networks; its caption promises a name and sleeve print the linked listing lacks (sent to Mack); Jan 1 noon posts unconfirmed; no new Milo file; Dropbox and calendar empty.
- 2027-01-01 Reach (Mack's run): daily read; matching kids cousin shirt ($16.99) to Bob for Jan 3, without the words "Cousin Crew" (trademark in Australia); paired photo for the cousin acorn tee; signed example photo for the coach poster; no new Milo report; sports parents questions for Jan 2.
- 2027-01-01 Bob (Mack's run): Big Sister name sweatshirt live (4653312975, $29.99); Big Brother name tee photos ready for Jan 2; kids cousin shirt drafted for Jan 3 (6b37f27bfbaff7058a081109, $16.99); acorn pair and coach signature photos; 15 eBay stitched drafts checked; uploads in `docs/uploads-2027-01-01.md`.
- 2027-01-01 Bob (Mack's run, eBay): 4 stitched caps live on eBay ($44.99, no fee, no ad); 11 drafts wait for room in the selling limit ($392.30 left); Christmas line out of 34 Printify descriptions; eBay traffic read for Hawk.
- 2027-01-01 Penny (Mack's run, second pass): name sweatshirt gate done, returns off; flower tee pair photo first, sibling links added; coach poster Christmas mockups off; cousin shirt title and tags set for Jan 3; audit of 95 clean; no new orders. Left: photos and video for 4653312975 (Mac).
- 2027-01-01 Bob (Mack's run, second eBay step): lab and heron crewnecks live on eBay (860284476346, 860284478840); ads off on two toddler sweatshirts; 8 tees at 3 per size; $13,034.94 of the limit left, enough for the other 9 drafts.
