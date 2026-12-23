# Team Operating Plan (approved by the owner, Dec 4, 2026)

Visual version for the owner: https://claude.ai/artifact/MSqTSSzKmuNQbmj5kUNghV (private). This file is the agents' rulebook. **Every agent reads it at the start of every run** and follows it exactly.

**Owner, Dec 22 2026: one scheduled run.** Mack's daily run in the Milestone and Meaning project (1:12 PM ET) starts every other agent. Order, days and job files: `docs/mack-daily-run.md`. No agent has its own schedule any more, in the cloud or on the Mac, and no one creates another one. Any older time, "workspace session" or separate run named below is history.

## Three rules
1. **One home.** All cloud agent work happens in the one team workspace session (`session_012r2w2rnZ41aNQk7ooqxwNx`), on one branch (`claude/focused-dirac-hd5erf`), with one HQ (claude.ai/artifact/QGJopFL731DnaQX5DuNHpY). Never start another session, branch or repo for shop work. Never use fire_trigger.
2. **One job per device.**
   - **Cloud (team workspace):** builds every design, video, caption and listing change; commits; schedules Metricool; edits Printify; writes HQ. Never posts to TikTok or clicks in Etsy.
   - **MacBook (Mac Chrome agent, Claude desktop app):** posts TikTok (both accounts) and Meta from ready packs; Etsy edits and uploads; Leonardo; stats Mon + Thu; replies. Reads its steps from this branch. Never builds content or edits the repo.
   - **Owner's phone:** reads the 8:52 brief and HQ and approves new spending. **No operational role (owner, Dec 7: "I don't want to have an accountable role in this process")**: no uploads, no product tapping, no to-dos that block the team. Gives instructions only in the team workspace chat.
3. **Nothing ships unchecked.** Every video passes the 8-point gate in `social/tiktok-standard.md`. A fail goes back to its maker; it is never posted "to keep the cadence".

## Daily route (ET)
| Time | Station | Who | Device |
|---|---|---|---|
| 7:17 AM | Day check: Dropbox, Metricool, yesterday's posts, HQ; fix gaps, re-queue misses | Archie | Cloud |
| 8:52 AM | Brief to the owner | Mack | Cloud → phone |
| 9:37 AM | Build tomorrow's videos (2 per account) to the standard | **Reel** | Cloud |
| 10:00 AM | Today's TikToks go live (scheduled the day before) | Mac | MacBook |
| after Reel | Gate check of Reel's new videos (8 points + contact sheet) | Archie (or Reel self-check logged on HQ) | Cloud |
| 11:47 AM | Schedule tomorrow's TikToks + IG/FB, Etsy queue, Leonardo, replies, **Etsy bestseller read, 100 products (step 3e)** | Mac Chrome agent | MacBook |
| 12:43 PM | **Daily pick:** what's selling today (Mac's Etsy bestseller line, TikTok, web) → the one product Bob builds today and releases tomorrow, in `research/daily-pick.md` (owner, Dec 9) | **Reach** | Cloud |
| 1:13 PM | 1 listing (yesterday's Reach pick first), redesigns, build today's Reach pick + worn kit | Bob | Cloud |
| 6:00 PM | Second TikTok slot (only when planned) | Mac | MacBook |
| Evening | One HQ report line | Mac | MacBook |

## Weekly
- **Mon:** Mac reads Etsy stats + TikTok trends; 7:43 PM Hawk weekly check incl. TikTok hold rate and kill/scale.
- **Tue 1:37 PM:** Reach brief incl. TikTok search keywords → `social/keyword-library.md`.
- **Wed 3:41 PM:** Penny listings + prices.
- **Thu:** Mac second stats read; Bob listing images.
- **Fri:** Reel prepares next week's A/B hook pair.
- **Sun 2:23 PM:** Shout next week's social plan (always with 1 "ZOOM IN!" post, 1 "Moments" story video + 2 Moments pins, and the daily compliment campaign, `social/creative-standard.md` §6); **4:19 PM** Riff Mixtape week (3 shoppable + 4 nostalgia).

## Owners (one per job; blocked → one HQ to-do, nobody silently redoes it)
| Job | Owner | Checks it |
|---|---|---|
| Video scripts + edits (TikTok, Reels) | Reel | Archie |
| Weekly social plan, captions, Metricool pins | Shout | Reach / Archie |
| Mixtape plan + videos (all agent-posted) | Riff (built to Reel's standard) | Archie |
| Posting TikTok + Meta | Mac Chrome agent | Archie |
| Mixtape product link | Mac (only where TikTok's web tools offer it; otherwise the profile's Shop tab carries the products) | Riff |
| Calendar hygiene, re-queues, memory files | Archie | Mack |
| Designs + listings | Bob | Penny |
| Titles, tags, prices | Penny | Hawk |
| Keywords + trends | Reach | Shout |
| Numbers, kill/scale | Hawk | Mack |
| Daily brief, spend approvals | Mack | Owner |

## Every video, in order
1. **Pick** (Shout's plan): product, the relatable moment, the search phrase from `social/keyword-library.md`.
2. **Script** (Reel): 1-second hook, the moment, spoken keyword, CTA.
3. **Build** (Reel): real motion from frame 1, Chatterbox "cb-2" voice (cloned Bella + Nova blend, expressive; `vo_cb.py`; Mixtape: af_nicole), synced captions, 7–12 s, loops.
4. **Gate**: all 8 points + contact sheet; any miss → back to step 3.
5. **Package**: Milestone → caption + time row in the week's `TIKTOK_*` pack for the Mac. Mixtape → row in the week's `MIXTAPE_*` pack for the Mac (no phone kits, no owner to-dos).
6. **Post**: the Mac posts both accounts: Milestone from Chrome, Mixtape from the Claude desktop app's built-in browser (its own saved login, so no signing out and in).
7. **Measure** at 48 h: under 150 views → retire that hook; over 500 → 3 variations that week.

## Waking the team (owner)
- Normal day: nothing to do; read the 8:52 brief.
- Status now: open the team workspace and type **"status"**.
- Run an agent now: type **"Run <agent> now"** in the team workspace (never a new chat, never the claude.ai scheduled-task "run now", which opens a fresh session without the repo).
- Mac now: Claude desktop app on the MacBook → Scheduled → Mac Chrome agent → Run now. The Mac must be awake, plugged in, the app open and Chrome signed in at 11:47 AM.
- After days away: type **"catch me up"**.
- When the owner sends "status", "catch me up" or "Run X now" in the workspace, the session answers in that role, from HQ and the repo, following this plan.

## Never in parallel
- One session, one branch, one HQ to-do list. Pull before work, push after.
- One poster per channel: TikTok = Mac (until Metricool's TikTok link is reconnected); pins = Metricool; IG/FB = Metricool or the Mac, never both for the same post (check the pack's "Posted by" column and HQ).
- Before scheduling anything, search HQ and the pack for "DONE" lines for the same item.

## Market research library (owner, Dec 9)

Reach builds `research/market/` every day (demand, design, images, prices, promotion, keywords, our shop vs the market). Every agent reads the files for its job before working (table in `research/market/README.md`) and cites what it used on HQ.
