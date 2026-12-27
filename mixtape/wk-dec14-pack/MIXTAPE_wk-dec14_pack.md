> **STATUS: REPLACED Dec 27** by `../wk-dec28-pack/MIXTAPE_wk-dec28_pack.md`. Post in that file's order, not from this calendar.

> **Old status: ready to post** (Mixtape Mercantile, a separate brand). **Nostalgia rows only (no products).** Mac: post on the **Mixtape Mercantile TikTok account only**, from the Claude desktop app's built-in browser (Chrome stays on @milestonemeaning). Check the active account first; if you can't confirm it's Mixtape, post nothing and say so on HQ.

# Mixtape week Dec 14–20 (built by Riff, Sun Dec 13, finished Mon Dec 14)

## Last week (Dec 7–13)
No Mixtape post shows on the HQ feed for Dec 7–13. The Mac's runs list "Mixtape" as not done (Dec 8, Dec 13), and the built-in browser was signed out most days. So **last week's 4 videos are probably still unposted**. This week uses them in the gap days (see calendar). Best post so far is still **Burning a CD, 262 views**.

## Why the videos look like this (unchanged rule)
The two Nov 25 still-frame violations came from animated stills. Every video here is fully animated: page flips and pen circles, TV static and a shaking cartridge, a ticking clock with a blinking 12:00, dancing modem bars and a lifting phone. Riff checked each video frame by frame: the longest run of near-identical frames is 0–1 (catalog 1, the other three 0), and the lowest mean frame difference is 0.27–0.49. There are no photos and no slow zooms, and no product is shown or tagged.

Shoppable posts still wait on real-motion footage. Free routes, as before: Canva AI video after the Dec 31 reset; Leonardo's free motion tokens via the Mac; or any 10 s clip.

## Calendar (7–8 PM ET, Post not Schedule, one a day max)

| Day | File | Product to tag | Pin? |
|---|---|---|---|
| Mon Dec 14 | `wk-dec14-pack/catalog-circle/mixtape-catalog-circle.mp4` (11 s) | none | no |
| Tue Dec 15 | oldest unposted wk-dec7 video (order: tape-pencil, vhs-rewind, snow-day, cd-burn); if all 4 are posted, skip | none | no |
| Wed Dec 16 | `wk-dec14-pack/cartridge-blow/mixtape-cartridge-blow.mp4` (10 s) | none | no |
| Thu Dec 17 | next unposted wk-dec7 video, or skip | none | no |
| Fri Dec 18 | `wk-dec14-pack/vcr-timer/mixtape-vcr-timer.mp4` (11 s) | none | no |
| Sat Dec 19 | next unposted wk-dec7 video, or skip | none | no |
| Sun Dec 20 | `wk-dec14-pack/dialup-phone/mixtape-dialup-phone.mp4` (10 s) | none | no |

If a day is missed, post the oldest unposted row next. Each video has the voice built in (Kokoro af_nicole) and burned-in captions. **Turn on "AI-generated content"** (the voice is AI). Don't add a TikTok sound over the voice. Covers: `cover.jpg` in each folder. wk-dec7 captions are in `../wk-dec7-pack/MIXTAPE_wk-dec7_pack.md`.

## Captions (paste exactly)

**Mon, catalog-circle:**
1993: the big toy catalog shows up and you circle everything. In pen. So nobody could argue 🖊️📖 What did you circle first? AI voice.
#90snostalgia #90skids #childhoodmemories #toycatalog #takemeback

**Wed, cartridge-blow:**
1996: the game won't load, so you blow on it and try again 🎮💨 Did that ever actually work, or did we just believe it did? AI voice.
#90snostalgia #retrogaming #90skids #childhoodmemories #takemeback

**Fri, vcr-timer:** *(Archie, Dec 26: HOLD until next December. The video shows a holiday special and the date 12/24.)*
1995: the holiday special is on at eight, and you set the VCR timer twice to be safe 📼⏰ What did it end up taping instead? AI voice.
#90snostalgia #vcr #90skids #christmasmemories #takemeback

**Sun, dialup-phone:**
1999: one song, 47 minutes, halfway there. Then somebody picks up the phone ☎️💻 Who in your house always cut you off? AI voice.
#90snostalgia #dialup #y2k #90skids #takemeback

## Getting traction (same rules)
1. Reply to every real comment within the run, in the brand voice, with a question back. No links in replies.
2. After posting, leave 3–5 genuine comments on other 90s-nostalgia creators' recent posts (no links, no "check out our shop").
3. Don't delete or repost a weak video. Hawk reads views at 48 h: under 150, kill the format; over 500, make 3 variations.
4. If TikTok shows any new Shop violation or warning, stop all Mixtape posting and post it on HQ the same run.
5. Two of this week's moments match live products on the Shop tab: dial-up matches the **Sorry I Was On Dial-Up** tee, and the cartridge matches the **Pixel Paradise** tee. Don't tag them (the videos don't show the product). If a commenter asks, reply "it's on our Shop tab".

## Source
`mixtape/tools/gen_dec14.py` builds the 4 `video.html` files. Render with `node social/motion/render.js`, then mux with the voice (loudnorm -14) at libx264 crf 24.
