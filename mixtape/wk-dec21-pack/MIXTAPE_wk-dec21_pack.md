> **STATUS: REPLACED Dec 27** by `../wk-dec28-pack/MIXTAPE_wk-dec28_pack.md`. Post in that file's order, not from this calendar.

> **Old status: ready to post** (Mixtape Mercantile, a separate brand). **Nostalgia rows only (no products).** Mac: post on the **Mixtape Mercantile TikTok account only**, from the Claude desktop app's built-in browser (Chrome stays on @milestonemeaning). Check the active account first; if you can't confirm it's Mixtape, post nothing and say so on HQ.

# Mixtape week Dec 21–27 (built by Riff, Sun Dec 20)

## Last week (Dec 14–20)
No Mixtape result line appears on the HQ feed for Dec 14–20 (no views, comments or "posted" lines; the Mac's posting runs were stopped or signed out most days). **So the wk-dec14 videos (catalog, cartridge, VCR, dial-up) and the wk-dec7 videos are probably still unposted.** Best post on record is still **Burning a CD, 262 views**. Nothing to rank, so this week stays on the same format: short "take me back" nostalgia with one question that invites comments.

## Why no product videos this week
The Nov 25 still-frame violations came from animated stills, and a product video needs real-motion footage (a real Printify on-model image moved around is a still). Riff tried the free route Dec 20: Leonardo's API refuses the call ("not enough api tokens", the free tokens are web-only), so no product footage could be made in the cloud. **Free ways to unlock product videos:** (a) the Mac runs one Leonardo web image-to-video clip from a Printify on-model render (free web tokens; print must be checked frame by frame); (b) Canva AI video after the Dec 31 reset. Until then no product is shown or tagged. Live products on the Shop tab (Printify store 29843816, all 12 visible and published): Roller Rink Regular, Totally Analog, Can't Talk Burning a CD, Sleepover Season, Skate Park Sundays, Sorry I Was On Dial-Up, Pixel Paradise, Arcade After Dark (tees) and the 4 crewnecks (Roller Rink, Sleepover Season, Totally Analog, Burning a CD). **No product is stuck publishing.**

## Frame check (every video, ffmpeg)
Fully animated (CSS motion, no photos, no slow zooms). Longest run of near-identical frames: **0** in all five; lowest mean frame difference 0.33 (answering machine) to 2.88 (video store). Stills reviewed from each video (hook, middle, end card). Lengths 10.8–11.4 s, 3–4.0 MB each.

## Calendar (7–8 PM ET, Post not Schedule, one a day max)

| Day | File | Product to tag | Pin? |
|---|---|---|---|
| Mon Dec 21 | `wk-dec21-pack/discman-skip/mixtape-discman-skip.mp4` (11 s) | none | no |
| Tue Dec 22 | `wk-dec21-pack/video-store/mixtape-video-store.mp4` (11 s) | none | no |
| Wed Dec 23 | `wk-dec21-pack/answering-machine/mixtape-answering-machine.mp4` (11 s) | none | no |
| Thu Dec 24 | `wk-dec21-pack/christmas-eve-awake/mixtape-christmas-eve-awake.mp4` (11 s, Christmas Eve) | none | no |
| Fri Dec 25 | `wk-dec21-pack/polaroid-shake/mixtape-polaroid-shake.mp4` (11 s) | none | no |
| Sat Dec 26 | oldest unposted wk-dec14 video (catalog-circle, cartridge-blow, dialup-phone; **not vcr-timer**), else oldest unposted wk-dec7 video, else skip | none | no |
| Sun Dec 27 | next unposted from the same list, else skip | none | no |

**Archie, Dec 26: hold two videos until next December, even if unposted: `christmas-eve-awake` (Christmas Eve) and wk-dec14 `vcr-timer` (holiday special, timer set for 12/24). The catch-up rule skips them.**

If a day is missed, post the oldest unposted row next (catch-up rule). Voice is built in (Kokoro af_nicole) with burned-in captions: **turn on "AI-generated content"** and add no TikTok sound. Covers: `cover.jpg` in each folder. Older captions: `../wk-dec14-pack/MIXTAPE_wk-dec14_pack.md`, `../wk-dec7-pack/MIXTAPE_wk-dec7_pack.md`.

## Captions (paste exactly)

**Mon, discman-skip:**
1998: every step to the bus stop, your Discman skips. You carry it flat, like a tray of soup 💿🚶 How did you carry yours? AI voice.
#90snostalgia #discman #90skids #y2k #takemeback

**Tue, video-store:**
1996: Friday night at the video store, and the one you wanted was already out 📼🍿 What did you rent anyway? AI voice.
#90snostalgia #videostore #90skids #childhoodmemories #takemeback

**Wed, answering-machine:**
1994: you walk in and the red light is blinking. Press play, hold your breath ☎️🔴 Who did you hope it was? AI voice.
#90snostalgia #answeringmachine #90skids #throwback #takemeback

**Thu, christmas-eve-awake:**
1997: Christmas Eve, and you are definitely not asleep. Every creak is a reindeer 🔔🌙 What did you hear first? AI voice.
#90snostalgia #christmaseve #90skids #christmasmemories #takemeback

**Fri, polaroid-shake:**
1995: the picture slides out and everybody shakes it. Slowly, the faces come back 📸✨ Who was in yours? AI voice.
#90snostalgia #polaroid #90skids #childhoodmemories #takemeback

## Getting traction (same rules)
1. Reply to every real comment within the run, in the brand voice, with a question back. No links in replies.
2. After posting, leave 3–5 genuine comments on other 90s-nostalgia creators' recent posts (no links, no "check out our shop").
3. Don't delete or repost a weak video. Hawk reads views at 48 h: under 150, kill the format; over 500, make 3 variations.
4. If TikTok shows any new Shop violation or warning, stop all Mixtape posting and post it on HQ the same run.
5. If a commenter asks where to buy something from the 90s, reply "our tees are on the Shop tab on our profile".
6. **Mac: please log one HQ line per post (date, video name, views at ~24 h, comments).** Riff can't rank weeks without it.

## Source
`mixtape/tools/gen_dec21.py` builds the 5 `video.html` files and voice (needs `pip install kokoro-onnx soundfile` and the model files, `KOKORO_DIR=<folder>`). Render with `node social/motion/render.js ../../mixtape/wk-dec21-pack/<slug>/video.html out.mp4` (path is relative to social/motion), then mux with the voice (loudnorm -14) at libx264 crf 24.
