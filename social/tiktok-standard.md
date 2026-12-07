# TikTok standard (approved Dec 4, 2026). The 8-point gate

Applies to every TikTok and Reel on both accounts. A video ships only when all 8 are true; the maker logs "gate 8/8" in the pack row.

1. **Hook with motion in the first second:** a relatable line and movement on frame 1 (punch-in text, camera move, hand). Never a static title card. Prefer a bold statement or a POV line over a question (Printify's seller guidance, Dec 4).
2. **Moment first, product by second 3–4:** the product answers the moment. Never open on a price or a sale.
3. **Voice on every video:** the Milestone & Meaning house voice: **Chatterbox "cb-2"** (owner, Dec 7: Chatterbox cloned from the Bella+Nova blend, exaggeration 0.8; built with `social/reels-v2/tools/vo_cb.py`). Hooks lean on the "friend with a secret" style the owner liked ("Wait, wait, wait! You're doing a ___ this year?"). Fallback if Chatterbox can't run:  (owner, Dec 7: a 60/40 blend of Kokoro af_bella + af_nova; upbeat mom/auntie energy), voiced phrase by phrase with natural pauses by `social/reels-v2/tools/vo.py` (default voice); conversational script with commas and short punchy phrases. Mixtape keeps af_nicole. Speed about 1.15, with burned-in captions synced to the words.
4. **Keyword triple:** the search phrase from `social/keyword-library.md` is on screen in the first 2 s, spoken in the first sentence, and in the first line of the caption.
5. **No still frames:** something moves at least every 0.7 s (TikTok Shop still-frame policy; mandatory for Mixtape shoppable posts).
6. **7–12 s, loopable:** the last frame leads back into the first.
7. **One next step:** Milestone "link in bio" (Etsy); Mixtape the attached product.
8. **Labels and truth:** AI label on (`isAigc` / TikTok's AI-generated toggle), the AI line in the caption, real prices and claims only, AI people only per the house rule.

**Caption:** `[keyword phrase, natural] + [the joke or benefit, 1 line] + [CTA]`, then 4–5 hashtags: 1 broad, 2 niche, 1 community, 1 product.

**Reply prompt (Instagram + Facebook, owner Dec 5):** about 1 in 3 IG/FB captions ends with one easy, product-related question just before the hashtags, e.g. "Which would your kid open first, the boarding pass or the magic key?" The product, price and link-in-bio line stay in the caption. Never a comment-keyword CTA ("comment WORD"), never a controversy bait. TikTok captions keep the single CTA.

**Weekly mix per account (7):** 4 relatable hooks (product is the punchline) · 2 product in use (printables: a name being typed into the real page; shirts: the print revealed in motion) · 1 trend or participation ("rate this 1–10", "send this to whoever's buying his gift").

**Proof from our own data (Nov 4–Dec 3):** relatable hooks 255–723 views; product in use 165–201; price or sale pitches 15–117.

**Build kit:** `social/motion/render.js` (HTML → mp4), Kokoro TTS (`mixtape/tools/vo.py` pattern), ffmpeg mux. Reference builds: `social/reels-v2/`.

## Impulse triggers (Dec 5, from Printify's "No sales yet?" email)
- **Real urgency only:** "order by Dec 8 for Christmas" (shirts), "instant download, print tonight" (printables), real sale end dates (HOLIDAY20, Dec 15–23).
- **Never:** "only a few left" (print on demand never runs out) or "everyone's grabbing this" (we have no sales yet). Both break our honesty rule and risk the Etsy account.


**Product shots in videos (owner, Dec 7):** never a product photo on a white rectangle. Use transparent cutouts of the real Printify render (front camera, full-size `?s=1600`, white background removed by flood fill from the edges; pick a colour that contrasts with the scene, e.g. Heather on cream), with a soft drop shadow, so the product looks like it's really in the scene (rising out of the box, on the table). Examples: `social/reels-v2/assets/*-cut.png`.
