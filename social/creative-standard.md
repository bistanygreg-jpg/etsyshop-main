# Social creative standard (owner, Nov 22, 2026)

**Owner ask:** "step the social media content up. We need creativity. Animation, captivating designs that make our viewers feel excited to go check out our content."

Shout follows this for every post, and Bob builds the visuals to it. Static, flat product grids are now the exception, not the default.

## 1. Lead with motion

- **Default format: a 9:16 animated video** (Reel, TikTok, Short), **8–12 seconds**, built with `social/motion/` (HTML/CSS animation rendered frame by frame to MP4 by `social/motion/render.js`).
- At least **3 of every 5 posts are motion**. Carousels are for "save this" lists; single images are for Pinterest only.

## 2. Anatomy of a post that stops the scroll

| Beat | Time | What happens |
|---|---|---|
| **Hook** | 0–1.5 s | Motion in the first frame plus a bold promise or POV line ("Santa magic in five minutes", "For the black lab people"). Never open on a logo or a still product shot. |
| **Reveal** | 1.5–5 s | The real product in motion: pages flying in and fanning, a front-to-back shirt flip, an iris or wipe reveal of the art, a name typing in. A scene change every 1.5–2.5 s. |
| **Proof or value** | 5–7.5 s | What you get (13 pages, 4 colours, "type, print, cut"), the price slam or sale stamp. |
| **Call to action** | last 2 s | A clean end card: product name, price, a pulsing "LINK IN BIO", and the sale dates if there's a sale. |

- **Text on screen carries the story** (many people watch muted): large, at most 6 words a beat, in the brand fonts (Fraunces, Barlow Condensed).
- **Real assets only:** product page renders, Printify mockups, lifestyle photos. Never a fake mockup or a fake review.
- **Brand look:** cream and paper backgrounds, cranberry, forest and gold; gentle snow or texture for the season.
- **Loop-friendly:** the end card should flow back to the hook.
- **Sound:** add a popular royalty-free instrumental from the app's own library at posting time (Mac Chrome job). Never use copyrighted songs outside the app library.

## 3. Captions

- Line 1 repeats the hook. Line 2: the benefit or detail. Line 3: price or sale plus "link in bio".
- IG 8–12 hashtags, TikTok 4–6, Pinterest keywords in the description.
- Keep the AI disclosure: "AI design tools were used in creating this design" (and the platform's AI label where it exists).

## 4. Quality bar before posting (score each 1–5; every line must be 4 or more)

1. Hook: would I stop scrolling in the first second?
2. Motion: smooth, purposeful, nothing static for over 2.5 s?
3. Legibility: every text beat readable on a phone in under a second?
4. Product truth: real product, real price, real dates?
5. Brand: looks like Milestone & Meaning (fonts, palette, warmth)?
6. Ending: a clear, pulsing call to action, and does it loop back?

## 5. Production

- Templates: `social/motion/cyber-specials-reel.html` (printables: fly-in, typing, price slam) and `social/motion/black-lab-mama-reel.html` (shirts: iris reveal, 3D front-to-back flip, colour cycle). Copy one and swap the assets and words.
- Render: `node social/motion/render.js <file.html> <out.mp4>` (30 fps, H.264, about 30 s per 10 s video).
- Packs go in `social/wk-<date>-motion-pack/` with an MP4, a cover JPG and captions in `SHOUT_*_campaign.md`. Posting still needs the owner's tap (HQ card).

## 6. Recurring formats in every weekly plan (owner, Dec 6)

Shout puts these in every Sunday plan alongside the motion posts.

**a) "ZOOM IN!" hidden-message post: 1 a week, Instagram + Facebook feed (single image).** The one exception to "single images are for Pinterest only", because its whole job is to make people stop, zoom in and share.
- Layout: cream paper, a red Yellowtail lead-in ("psst," / "mom," / "okay family,"), "ZOOM IN!" in Fraunces forest green, a gold magnifying glass with **one tiny line (about 11 px at 1080 wide)** in the lens, and the Milestone & Meaning footer. Template and renderer: `social/wk-dec7-zoomin/` (`zoom.html?s=<lead-in>&t=<hidden line>`, `render.js`).
- The hidden line is the payoff: warm, funny or relatable, written for a parent to send to someone. It is never a price or a hard sell (the caption carries the product, price and "link in bio").
- The caption opens "Zoom in 🔍" and asks for a send or a tag ("send this to…", "tag the mom who…").
- Honest: never a line that reads as our own real-life news (e.g. "We're having a baby!"). Original art only: no copyrighted characters (the inspiration post used one).
- Rotate products: printables Dec 9–23, reveal tees until the shipping cutoff, then year-round shirts and New Year's. Mixtape version: a tiny line on a cassette label.
- Hawk reads shares and saves at 48 h. A post with more than 10 shares gets a follow-up the next week with the same lead-in.

**b) Compliment campaign: daily, run by Milo since Dec 31 (rules and numbers: `docs/muse-tasks.md`, "Compliments, every day"; the Mac keeps only the Pinterest saves).** Genuine, post-specific compliments on other accounts' recent posts (Christmas-tradition moms, baby announcements, teachers, nurses, bakers, dog moms, small shops). 10 a day each on Instagram and TikTok @milestonemeaning (15 from Dec 14 if no warnings), 5 a day on Facebook as the Page (other Pages' public posts, no Groups), and 10 Pinterest saves a day; no links or selling; stop for 48 h at the first platform warning. Rules: `social/engagement/compliment-campaign.md` (Mac job step 5b). Hawk tracks profile visits and follows each Monday.

**c) "Moments" storytelling: 1 story post a week (IG + FB + TikTok) and 2 "Moments" pins a week (owner, Dec 7).** Why: posts were almost all product; story gives people a reason to follow before they're ready to buy. Brand belief (our own words): *"Slow days, fast years. We make the small things that help you keep the moments."*
- **Honest framing only:** never an invented founder or customer story presented as real (house rule: no made-up backstory). Use clearly framed vignettes ("POV:", "Imagine…", "Someday…") or the brand belief. Don't borrow the famous "the days are long but the years are short" line word for word.
- **Shape (video):** the emotional moment first (no product for the first ~7 s), then a soft product close with the price and "Find MilestoneAndMeaning on Etsy". House voice (Chatterbox cb-2), captions, the 8-point gate.
- **Pinterest:** board **"Little Moments Worth Keeping"**, search-style titles ("Christmas Eve traditions to start this year", "How to tell a big sister about the new baby"), each linking to the matching listing. Posted natively by the Mac when Metricool's free slots are used up.
- First set (Dec 7): `social/reels-v2/moments-wishlist/` (the last year she writes to Santa → Wish List) and `social/wk-dec7-moments/` pins.

**d) "For the ___" gift guide (owner, Dec 7).** Products shown in their scenario, not on a shelf: the soup person eating soup somewhere cozy, the puzzle person mid-puzzle, the thrifter in the aisles. Warm golden light throughout. Scenes come from Leonardo (free credits, `social/ai-scenes/GIFT_GUIDE_job.md`), print-checked, AI-labelled, social only. Card layout `design/gift-guide/` ("For the ___ →", serif, tee name and price). Recipient-first captions ("For the friend who…"). Etsy listing photos stay real renders.

**e) Relatable humor pins (owner, Dec 10: "a lot of good bites… more than our other stuff").** 3+ a week on Pinterest and Facebook: a peach card, a big hand-lettered joke about a real parenting moment, one cute illustration, the handle watermark, and no product on the image (the link carries it). Early humor posts got 247–329 impressions vs 3 for a product carousel. Template and first batch: `social/humor-pins/`. Original jokes only: no borrowed viral lines, no trademarked names (say "the elf", not the brand), wit over puns.

**f) Model-photo mix (owner, Dec 9).** **Not for brother, sister or cousin products: no AI scenes there (owner, Dec 28).** **Model-photo mix (owner decision, Dec 9; recorded by Archie Dec 10 from Mack's HQ line because the Mac's commit couldn't push):** Etsy adult listings lead with **Printify's real on-model shot**, then a chest close-up and the back. Print-checked AI lifestyle scenes (e.g. Grandma, Black Lab Mama) may fill photo slots **2–6, never first**, and the description then carries one line saying some lifestyle photos were made with AI tools. Keep at least 3 real Printify renders. Social: rotate Printify model shots and AI scenes weekly, with 1+ worn pin a week. First listings done Dec 9: Room Parent, Black Lab Mama, Grandma crewneck (republish these with images:false). Never the same model photo two weeks running for one product. AI scenes keep the platform AI label and "AI-generated image. AI design tools were used in creating this design."
