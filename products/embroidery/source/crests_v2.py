"""eBay crest line, round 2 (Bob, Dec 18, 2026).

Builds the v2 embroidery marks: trimmed SVG masters, 300 dpi transparent PNGs at stitch size,
a presentation sheet with fabric close-ups and true-scale garment crops, and a US Letter
true-size print sheet. Usage: .venv/bin/python tools/shirts/crests_v2.py
Nothing here talks to Printify.
"""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/shirts"))
import crest_marks_v2 as M

OUT = ROOT / "products/ebay/crest-line/v2"
SCR = ROOT / "build/crests-v2"
FONT = (ROOT / "node_modules/@fontsource/cormorant-garamond/files").as_uri()
LORA = (ROOT / "node_modules/@fontsource/lora/files").as_uri()

NAVY, SLATE, FOREST, RUST, GOLD, CREAM = "#1F2E4A", "#3A5570", "#2C4A36", "#9C4527", "#B08D45", "#EFE6D2"
FABRIC = {"White": "#F4F3EF", "Stone": "#D9D1C0", "Sand": "#D8C7A8", "Ash": "#D9D9D6", "Sport Grey": "#B9BBBC",
          "Navy": "#22304A", "Khaki": "#BFAE88"}

# The six keepers (the culled two, oak and swallow, are rendered on the sheet's cull strip).
CRESTS = [
    dict(key="heron", name="Marsh Heron", set="River", thread=NAVY, tname="Navy", alt=(CREAM, "Navy"),
         garments=("White", "Ash"), body_h=2.4, cap_h=2.1,
         scores=dict(silhouette=8, elegance=8, embroidery=8, premium=8)),
    dict(key="trout", name="Rising Trout", set="River", thread=SLATE, tname="Slate blue", alt=(CREAM, "Navy"),
         garments=("White", "Sport Grey"), body_w=2.25, cap_w=2.4,
         scores=dict(silhouette=8, elegance=7, embroidery=9, premium=7)),
    dict(key="pointer", name="Pointer on Point", set="Field", thread=FOREST, tname="Forest", alt=(CREAM, "Navy"),
         garments=("Stone", "Sand"), body_w=2.25, cap_w=2.4,
         scores=dict(silhouette=9, elegance=8, embroidery=9, premium=8)),
    dict(key="pheasant", name="Ring-neck Pheasant", set="Field", thread=FOREST, tname="Forest", alt=(CREAM, "Navy"),
         garments=("Sand", "Ash"), body_w=2.2, cap_w=2.4,
         scores=dict(silhouette=8, elegance=8, embroidery=8, premium=8)),
    dict(key="stag", name="Highland Stag", set="Heritage", thread=FOREST, tname="Forest", alt=(CREAM, "Navy"),
         garments=("White", "Stone"), body_h=2.5, cap_h=2.2, laurel=GOLD,
         scores=dict(silhouette=8, elegance=7, embroidery=8, premium=7)),
    dict(key="fox", name="Running Fox", set="Hunt", thread=RUST, tname="Rust", alt=(CREAM, "Navy"),
         garments=("Sand", "Sport Grey"), body_w=2.25, cap_w=2.4,
         scores=dict(silhouette=7, elegance=7, embroidery=8, premium=7)),
]
CULLED = [dict(key="oak", name="Oak & Acorn", why="leaves read as holly at 2 in; acorns clumsy",
               scores=dict(silhouette=6, elegance=6, embroidery=7, premium=6)),
          dict(key="swallow", name="Barn Swallow", why="wing and tail shapes read as a trident, not a bird",
               scores=dict(silhouette=5, elegance=6, embroidery=8, premium=5))]
PAIRS = [("heron", "trout", "River set: same navy/slate family, both water birds and fish in motion, quiet and coastal."),
         ("pointer", "pheasant", "Field set: dog on point and the bird it is pointing at, both forest thread on stone/sand.")]
CLASHES = [("fox", "heron", "Rust fox on sand vs navy heron on white: warm hunt vs cool coast. Do not pick both if the 4 should read as one line."),
           ("stag", "trout", "Gold-laurel heritage stag vs clean slate trout: formal vs sporty. They look like two brands.")]


def measure(page):
    """Bounding box of each mark in 1000-unit space (cut-outs do not change the outline)."""
    boxes = {}
    for key in list(M.MARKS):
        for lc in ([None, GOLD] if key == "stag" else [None]):
            d, g = M.group(key, "#000", "x", lc)
            page.set_content(f'<svg id=s xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width=1000 height=1000 overflow=visible><defs>{d}</defs><g id=g>{g}</g></svg>')
            b = page.evaluate("(()=>{const b=document.getElementById('g').getBBox();return [b.x,b.y,b.width,b.height]})()")
            boxes[key + ("-laurel" if lc else "")] = b
    return boxes


_uid = [0]


def mark_svg(key, color, box, w_px=None, h_px=None, laurel=None, filt=None, pad=0.02):
    _uid[0] += 1
    x, y, w, h = box
    p = max(w, h) * pad
    vb = f"{x - p:.1f} {y - p:.1f} {w + 2 * p:.1f} {h + 2 * p:.1f}"
    d, g = M.group(key, color, f"u{_uid[0]}", laurel)
    size = ""
    if w_px:
        size = f'width="{w_px:.1f}" height="{w_px * (h + 2 * p) / (w + 2 * p):.1f}"'
    elif h_px:
        size = f'width="{h_px * (w + 2 * p) / (h + 2 * p):.1f}" height="{h_px:.1f}"'
    f = f' filter="url(#{filt})"' if filt else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" {size} overflow="visible"><defs>{d}</defs><g{f}>{g}</g></svg>'


def stitch_size(c, box, cap=False):
    """Return (width_in, height_in) for the polo/cap placement."""
    _, _, w, h = box
    if cap:
        if "cap_w" in c:
            return c["cap_w"], c["cap_w"] * h / w
        return c["cap_h"] * w / h, c["cap_h"]
    if "body_w" in c:
        return c["body_w"], c["body_w"] * h / w
    return c["body_h"] * w / h, c["body_h"]


# ------------------------------------------------------------------ embroidery + fabric filters
FILTERS = """
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="emb" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="2.2" result="b"/>
  <feSpecularLighting in="b" surfaceScale="4" specularConstant="0.55" specularExponent="16" lighting-color="#fff" result="spec">
    <feDistantLight azimuth="235" elevation="38"/></feSpecularLighting>
  <feComposite in="spec" in2="SourceAlpha" operator="in" result="specIn"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.035 0.9" numOctaves="2" seed="4" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 1.25" result="nd"/>
  <feComposite in="nd" in2="SourceAlpha" operator="in" result="streak"/>
  <feComponentTransfer in="streak" result="streak2"><feFuncA type="linear" slope="0.30"/></feComponentTransfer>
  <feGaussianBlur in="SourceAlpha" stdDeviation="2.5" result="sb"/><feOffset in="sb" dx="1.8" dy="2.6" result="so"/>
  <feFlood flood-color="#000" flood-opacity="0.32"/><feComposite in2="so" operator="in" result="shadow"/>
  <feMerge><feMergeNode in="shadow"/><feMergeNode in="SourceGraphic"/><feMergeNode in="streak2"/><feMergeNode in="specIn"/></feMerge>
 </filter>
 <filter id="embs" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="0.7" result="b"/>
  <feSpecularLighting in="b" surfaceScale="2" specularConstant="0.45" specularExponent="14" lighting-color="#fff" result="spec">
    <feDistantLight azimuth="235" elevation="40"/></feSpecularLighting>
  <feComposite in="spec" in2="SourceAlpha" operator="in" result="specIn"/>
  <feGaussianBlur in="SourceAlpha" stdDeviation="0.8" result="sb"/><feOffset in="sb" dx="0.6" dy="0.9" result="so"/>
  <feFlood flood-color="#000" flood-opacity="0.3"/><feComposite in2="so" operator="in" result="shadow"/>
  <feMerge><feMergeNode in="shadow"/><feMergeNode in="SourceGraphic"/><feMergeNode in="specIn"/></feMerge>
 </filter>
 <filter id="pique" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="turbulence" baseFrequency="0.42" numOctaves="2" seed="7" result="t"/>
  <feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.55 0.30" result="a"/>
  <feComposite in="a" in2="SourceGraphic" operator="in" result="tx"/>
  <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="tx"/></feMerge>
 </filter>
 <filter id="fleece" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.9 0.35" numOctaves="3" seed="2" result="t"/>
  <feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.5 0.30" result="a"/>
  <feComposite in="a" in2="SourceGraphic" operator="in" result="tx"/>
  <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="tx"/></feMerge>
 </filter>
 <filter id="twill" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.6 0.08" numOctaves="2" seed="9" result="t"/>
  <feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.6 0.36" result="a"/>
  <feComposite in="a" in2="SourceGraphic" operator="in" result="tx"/>
  <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="tx"/></feMerge>
 </filter>
 <radialGradient id="light" cx="35%" cy="25%" r="85%"><stop offset="0" stop-color="#fff" stop-opacity=".22"/>
   <stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></radialGradient>
 <linearGradient id="fold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>
   <stop offset=".55" stop-color="#000" stop-opacity=".07"/><stop offset=".62" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
</defs></svg>"""


def shade(hexc, f):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if f < 0:
        r, g, b = (int(v * (1 + f)) for v in (r, g, b))
    else:
        r, g, b = (int(v + (255 - v) * f) for v in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


def polo_crop(c, box, color, ppi):
    """Wearer's left chest of a polo, true scale: 7 x 5.6 in crop. Placket on the left edge."""
    W, H = 7 * ppi, 5.6 * ppi
    base = FABRIC[color]
    wi, hi = stitch_size(c, box)
    # centre of mark: 3.6 in right of the placket centre, 7 in below the shoulder (crop starts 1.5 in below)
    cx, cy = 0.9 * ppi + 3.4 * ppi, (2.1 + hi / 2) * ppi
    m = mark_svg(c["key"], c["thread"], box, w_px=wi * ppi, laurel=None, filt="embs")
    plk = 0.9 * ppi
    btn = "".join(f'<circle cx="{plk*0.5}" cy="{y*ppi}" r="{0.22*ppi}" fill="{shade(base,-0.05)}" stroke="{shade(base,-0.22)}" stroke-width="1.2"/>'
                  f'<circle cx="{plk*0.5-0.05*ppi}" cy="{y*ppi}" r="2" fill="{shade(base,-0.35)}"/><circle cx="{plk*0.5+0.05*ppi}" cy="{y*ppi}" r="2" fill="{shade(base,-0.35)}"/>'
                  for y in (0.8, 3.0))
    return f'''<div class=gar style="width:{W}px;height:{H}px">
  <svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
    <rect width="{W}" height="{H}" fill="{base}" filter="url(#pique)"/>
    <path d="M0 0 H{2.6*ppi} C{2.2*ppi} {0.5*ppi} {1.6*ppi} {0.9*ppi} {plk} {1.2*ppi} L0 {1.3*ppi} Z" fill="{shade(base,-0.03)}" filter="url(#pique)"/>
    <path d="M0 0 H{2.6*ppi} C{2.2*ppi} {0.5*ppi} {1.6*ppi} {0.9*ppi} {plk} {1.2*ppi} L0 {1.3*ppi}" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="3"/>
    <rect x="{plk-2}" y="0" width="3" height="{4.2*ppi}" fill="#000" opacity=".10"/>
    <path d="M{plk} {4.2*ppi} h-{plk}" stroke="#000" stroke-opacity=".10" stroke-width="2"/>
    <line x1="{plk-7}" y1="0" x2="{plk-7}" y2="{4.2*ppi}" stroke="#000" stroke-opacity=".10" stroke-dasharray="3 3"/>
    {btn}
    <rect width="{W}" height="{H}" fill="url(#fold)"/><rect width="{W}" height="{H}" fill="url(#light)"/>
  </svg>
  <div style="position:absolute;left:{cx - wi*ppi/2}px;top:{cy - hi*ppi/2}px">{m}</div>
  <span class=tag>Golf polo · {color} · {wi:.2f} × {hi:.2f} in</span></div>'''


def fleece_crop(c, box, color, ppi, label):
    W, H = 7 * ppi, 5.6 * ppi
    base = FABRIC[color]
    wi, hi = stitch_size(c, box)
    cx, cy = 4.3 * ppi, (2.2 + hi / 2) * ppi
    m = mark_svg(c["key"], c["thread"], box, w_px=wi * ppi, filt="embs")
    rib = "".join(f'<line x1="{x}" y1="0" x2="{x+0.5*ppi}" y2="{1.1*ppi}" stroke="#000" stroke-opacity=".07" stroke-width="2"/>' for x in range(0, int(3.4 * ppi), 5))
    return f'''<div class=gar style="width:{W}px;height:{H}px">
  <svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
    <rect width="{W}" height="{H}" fill="{base}" filter="url(#fleece)"/>
    <path d="M0 0 H{3.4*ppi} C{3.1*ppi} {0.7*ppi} {1.8*ppi} {1.25*ppi} 0 {1.35*ppi} Z" fill="{shade(base,-0.04)}"/>
    <g clip-path="none">{rib}</g>
    <path d="M{3.4*ppi} 0 C{3.1*ppi} {0.7*ppi} {1.8*ppi} {1.25*ppi} 0 {1.35*ppi}" fill="none" stroke="#000" stroke-opacity=".14" stroke-width="3"/>
    <rect width="{W}" height="{H}" fill="url(#fold)"/><rect width="{W}" height="{H}" fill="url(#light)"/>
  </svg>
  <div style="position:absolute;left:{cx - wi*ppi/2}px;top:{cy - hi*ppi/2}px">{m}</div>
  <span class=tag>{label} · {color} · {wi:.2f} × {hi:.2f} in</span></div>'''


def cap_crop(c, box, color, thread, ppi):
    """Front of a structured golf cap, true scale (front panels about 6.6 in wide, 4 in tall)."""
    W, H = 7.6 * ppi, 6.0 * ppi
    base = FABRIC[color]
    wi, hi = stitch_size(c, box, cap=True)
    m = mark_svg(c["key"], thread, box, w_px=wi * ppi, filt="embs")
    cx, cy = W / 2, 2.55 * ppi
    k = f"{c['key']}{color.replace(' ', '')}{thread[1:]}"
    L, R, top, bot = 0.5 * ppi, W - 0.5 * ppi, 0.35 * ppi, 4.35 * ppi
    crown = (f"M{L} {bot} C{L} {2.0*ppi} {1.3*ppi} {top} {W/2} {top} C{W-1.3*ppi} {top} {R} {2.0*ppi} {R} {bot} "
             f"C{W-1.6*ppi} {bot-0.25*ppi} {1.6*ppi} {bot-0.25*ppi} {L} {bot} Z")
    brim = (f"M{0.15*ppi} {bot-0.05*ppi} C{1.6*ppi} {bot-0.45*ppi} {W-1.6*ppi} {bot-0.45*ppi} {W-0.15*ppi} {bot-0.05*ppi} "
            f"C{W-0.5*ppi} {bot+1.35*ppi} {0.5*ppi} {bot+1.35*ppi} {0.15*ppi} {bot-0.05*ppi} Z")
    under = (f"M{0.15*ppi} {bot-0.05*ppi} C{0.5*ppi} {bot+1.35*ppi} {W-0.5*ppi} {bot+1.35*ppi} {W-0.15*ppi} {bot-0.05*ppi} "
             f"C{W-0.6*ppi} {bot+1.15*ppi} {0.6*ppi} {bot+1.15*ppi} {0.15*ppi} {bot-0.05*ppi} Z")
    eyelets = "".join(f'<circle cx="{x}" cy="{1.05*ppi}" r="3.2" fill="{shade(base,-0.35)}"/>' for x in (1.45 * ppi, W - 1.45 * ppi))
    return f'''<div class=gar style="width:{W}px;height:{H}px;background:#ECEAE4">
  <svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">
    <defs><clipPath id="cc{k}"><path d="{crown}"/></clipPath>
      <linearGradient id="bg{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient></defs>
    <ellipse cx="{W/2}" cy="{bot+1.25*ppi}" rx="{3.4*ppi}" ry="{0.22*ppi}" fill="#000" opacity=".16"/>
    <path d="{crown}" fill="{base}" filter="url(#twill)"/>
    <g clip-path="url(#cc{k})">
      <path d="M{W/2} {top} V{bot}" stroke="#000" stroke-opacity=".16" stroke-width="2"/>
      <path d="M{W/2-5} {top} V{bot}" stroke="#000" stroke-opacity=".09" stroke-dasharray="3 3"/>
      <path d="M{W/2+5} {top} V{bot}" stroke="#000" stroke-opacity=".09" stroke-dasharray="3 3"/>
      <path d="M{1.1*ppi} {top} C{1.0*ppi} {2*ppi} {0.9*ppi} {3*ppi} {0.95*ppi} {bot}" stroke="#000" stroke-opacity=".10" fill="none" stroke-width="2"/>
      <path d="M{W-1.1*ppi} {top} C{W-1.0*ppi} {2*ppi} {W-0.9*ppi} {3*ppi} {W-0.95*ppi} {bot}" stroke="#000" stroke-opacity=".10" fill="none" stroke-width="2"/>
      <rect width="{W}" height="{H}" fill="url(#light)"/>
    </g>
    <path d="{crown}" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="1.5"/>
    {eyelets}
    <ellipse cx="{W/2}" cy="{top+2}" rx="{0.28*ppi}" ry="{0.1*ppi}" fill="{shade(base,-0.12)}"/>
    <path d="{brim}" fill="{shade(base,-0.05)}" filter="url(#twill)"/>
    <path d="{brim}" fill="url(#bg{k})"/>
    <path d="{under}" fill="{shade(base,-0.4)}" opacity=".55"/>
    <path d="M{0.45*ppi} {bot+0.1*ppi} C{1.8*ppi} {bot-0.22*ppi} {W-1.8*ppi} {bot-0.22*ppi} {W-0.45*ppi} {bot+0.1*ppi}" fill="none" stroke="#000" stroke-opacity=".14" stroke-dasharray="4 3"/>
    <path d="M{0.35*ppi} {bot+0.35*ppi} C{1.0*ppi} {bot+1.05*ppi} {W-1.0*ppi} {bot+1.05*ppi} {W-0.35*ppi} {bot+0.35*ppi}" fill="none" stroke="#000" stroke-opacity=".12" stroke-dasharray="4 3"/>
  </svg>
  <div style="position:absolute;left:{cx - wi*ppi/2}px;top:{cy - hi*ppi/2}px">{m}</div>
  <span class=tag style="top:8px;bottom:auto">Golf cap · {color} · {wi:.2f} × {hi:.2f} in</span></div>'''


def closeup(c, box, color, size):
    base = FABRIC[color]
    m = mark_svg(c["key"], c["thread"], box, w_px=size * 0.72 if box[2] >= box[3] else None,
                 h_px=size * 0.74 if box[2] < box[3] else None, filt="emb")
    return f'''<div class=gar style="width:{size}px;height:{size}px">
  <svg width="{size}" height="{size}" style="position:absolute;left:0;top:0">
    <rect width="{size}" height="{size}" fill="{base}" filter="url(#pique)"/>
    <rect width="{size}" height="{size}" fill="url(#light)"/></svg>
  <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{m}</div>
  <span class=tag>Close-up · {c['tname']} thread on {color}</span></div>'''


def sheet(boxes):
    ppi = 58  # garment crops drawn to true scale at 58 px per inch
    css = f"""@font-face{{font-family:Corm;src:url({FONT}/cormorant-garamond-latin-500-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:600;src:url({FONT}/cormorant-garamond-latin-600-normal.woff2)}}
@font-face{{font-family:Lora;src:url({LORA}/lora-latin-400-normal.woff2)}}
body{{margin:0;background:#F6F3EC;font-family:Lora;color:#2a2a2a;width:2400px}}
h1{{font-family:Corm;font-weight:600;font-size:76px;margin:0;letter-spacing:.5px;color:#1F2E4A}}
h2{{font-family:Corm;font-weight:600;font-size:52px;margin:0 0 6px;color:#1F2E4A}}
.sub{{font-size:22px;color:#555;margin-top:8px;line-height:1.45}}
.row{{display:flex;gap:22px;padding:30px 60px;border-top:1px solid #ddd5c4;align-items:flex-start}}
.gar{{position:relative;overflow:hidden;border-radius:6px;box-shadow:0 2px 10px rgba(0,0,0,.12);flex:none}}
.tag{{position:absolute;left:10px;bottom:8px;font-size:15px;background:rgba(255,255,255,.82);padding:3px 8px;border-radius:3px;color:#333}}
.info{{width:380px;flex:none;font-size:19px;line-height:1.5}}
.sw{{display:inline-block;width:22px;height:22px;border-radius:50%;vertical-align:middle;margin-right:6px;border:1px solid rgba(0,0,0,.2)}}
.score{{font-size:18px;margin-top:10px}} .score b{{font-family:Corm;font-size:30px;color:#1F2E4A}}
.col{{display:flex;flex-direction:column;gap:18px}}
.pair{{display:flex;gap:30px;align-items:center;background:#fff;border-radius:8px;padding:22px 30px;margin:0 60px 18px}}
.pair .lab{{font-size:20px;line-height:1.45;width:900px}}"""
    rows = []
    for i, c in enumerate(CRESTS):
        b = boxes[c["key"]]
        g1, g2 = c["garments"]
        wi, hi = stitch_size(c, b)
        cw, ch = stitch_size(c, b, cap=True)
        sc = c["scores"]
        avg = sum(sc.values()) / 4
        alt_thread, cap_col = c["alt"]
        heritage = ""
        if c.get("laurel"):
            hb = boxes["stag-laurel"]
            heritage = (f'<div style="margin-top:14px"><b>Heritage variant</b> (2 threads, forest + gold)<br>'
                        f'<div style="background:{FABRIC["White"]};display:inline-block;padding:14px;border-radius:6px;margin-top:6px">'
                        f'{mark_svg("stag", FOREST, hb, w_px=200, laurel=GOLD)}</div></div>')
        rows.append(f'''<div class=row>
  {closeup(c, b, g1, 714)}
  <div class=col>{polo_crop(c, b, g1, ppi)}{fleece_crop(c, b, g2, ppi, "Crewneck / hoodie")}</div>
  <div class=col>{cap_crop(c, b, "Navy", alt_thread, ppi)}{cap_crop(c, b, "Khaki", c["thread"], ppi)}
</div>
  <div class=info><h2>{i+1}. {c["name"]}</h2>
    <div><span class=sw style="background:{c["thread"]}"></span>{c["tname"]} thread · 1 colour</div>
    <div><span class=sw style="background:{CREAM}"></span>Cream on navy for the cap</div>
    <div style="margin-top:8px">Chest: {wi:.2f} × {hi:.2f} in<br>Best on: {g1}, {g2}<br>Set: {c["set"]}</div>
    <div class=score style="color:{'#2C4A36' if avg >= 8 else '#9C4527'}">{'Meets the 8/10 bar' if avg >= 8 else 'Below the 8/10 bar: needs another pass'}<br>Silhouette <b>{sc["silhouette"]}</b> · Elegance <b>{sc["elegance"]}</b><br>Embroidery <b>{sc["embroidery"]}</b> · Premium <b>{sc["premium"]}</b><br>Average <b>{avg:.1f}</b> / 10</div>
    {heritage}
  </div></div>''')
    def duo(a, bkey, text, bad=False):
        ca = next(x for x in CRESTS if x["key"] == a)
        cb = next(x for x in CRESTS if x["key"] == bkey)
        cells = "".join(closeup(x, boxes[x["key"]], x["garments"][0], 300) for x in (ca, cb))
        title = ("Clash: " if bad else "Goes together: ") + f'{ca["name"]} + {cb["name"]}'
        return f'<div class=pair>{cells}<div class=lab><h2 style="font-size:40px;color:{"#9C4527" if bad else "#2C4A36"}">{title}</h2>{text}</div></div>'
    pairs = "".join(duo(a, b, t) for a, b, t in PAIRS) + "".join(duo(a, b, t, True) for a, b, t in CLASHES)
    culled = "".join(f'<div style="background:#fff;border-radius:6px;padding:14px;text-align:center;width:330px">'
                     f'{mark_svg(x["key"], "#888", boxes[x["key"]], w_px=180 if boxes[x["key"]][2] >= boxes[x["key"]][3] else None, h_px=None if boxes[x["key"]][2] >= boxes[x["key"]][3] else 180)}'
                     f'<div style="font-size:17px;margin-top:6px"><b>{x["name"]}</b>: cut ({sum(x["scores"].values())/4:.1f}/10)<br>{x["why"]}</div></div>' for x in CULLED)
    return f"""<html><head><meta charset=utf-8><style>{css}</style></head><body>{FILTERS}
<div style="padding:56px 60px 30px"><h1>Crest Line · Round 2 · six marks for the Dec 23 pick</h1>
<div class=sub>Embroidered left-chest marks, 1 thread colour each, tone-on-tone. Every garment crop is drawn to true scale (58 px per inch) so the mark sits at its real size against the placket, neckline and cap seams.
Close-ups simulate satin stitch on piqué. These are renders, not photos of a sew-out. Honest bar check: Pointer, Pheasant and Heron score 8+; Trout, Stag and Fox are 7 to 7.8 and still below the bar (marked below). Safe line of 4 today: Field set + Heron + Trout.</div></div>
{''.join(rows)}
<div style="padding:30px 60px 10px;border-top:1px solid #ddd5c4"><h2>Pairs</h2></div>{pairs}
<div style="padding:20px 60px 50px"><h2 style="font-size:36px">Drafted and cut (below the 8/10 bar)</h2><div style="display:flex;gap:20px">{culled}</div></div>
</body></html>"""


def true_size(boxes):
    """US Letter at 96 css px per inch; print at 100% to see real stitch sizes."""
    ppi = 96
    cells = []
    for c in CRESTS:
        b = boxes[c["key"]]
        wi, hi = stitch_size(c, b)
        cells.append(f'<div style="width:{3.6*ppi}px;height:{3.0*ppi}px;display:flex;flex-direction:column;align-items:center;justify-content:center">'
                     f'{mark_svg(c["key"], c["thread"], b, w_px=wi*ppi, pad=0)}'
                     f'<div style="font:12px Lora;margin-top:8px">{c["name"]} · {wi:.2f} × {hi:.2f} in</div></div>')
    return f"""<html><head><meta charset=utf-8><style>@font-face{{font-family:Lora;src:url({LORA}/lora-latin-400-normal.woff2)}}
body{{margin:0;width:816px;height:1056px;background:#fff}}</style></head><body>
<div style="padding:40px 48px 0;font:15px Lora">Crest Line round 2: true-size chest marks. Print at 100% (no scaling) on US Letter. Internal proof, not for buyers. No resale. (c) 2026 Milestone &amp; Meaning</div>
<div style="display:flex;flex-wrap:wrap;padding:10px 24px">{''.join(cells)}</div></body></html>"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    SCR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1000, "height": 1000})
        boxes = measure(pg)
        (OUT / "bboxes.json").write_text(json.dumps(boxes, indent=1))
        # masters: SVG per colourway + transparent 300 dpi PNG at chest and cap size
        for c in CRESTS:
            b = boxes[c["key"]]
            variants = [("", c["thread"], None), ("_cream", CREAM, None)]
            if c.get("laurel"):
                variants.append(("_heritage", c["thread"], GOLD))
            for suf, col, lau in variants:
                bb = boxes["stag-laurel"] if lau else b
                (OUT / f'{c["key"]}{suf}.svg').write_text(mark_svg(c["key"], col, bb, w_px=1000, laurel=lau, pad=0))
                for place, cap in (("chest", False), ("cap", True)):
                    wi, hi = stitch_size(c, bb, cap)
                    if lau:
                        wi = hi = 2.25 if not cap else 2.2
                    W, H = round(wi * 300), round(hi * 300)
                    pg2 = br.new_page(viewport={"width": W, "height": H})
                    pg2.set_content(f'<html><body style="margin:0;background:transparent">{mark_svg(c["key"], col, bb, w_px=W, laurel=lau, pad=0)}</body></html>')
                    pg2.screenshot(path=str(OUT / f'{c["key"]}{suf}_{place}_{wi:.2f}in_300dpi.png'), omit_background=True,
                                   clip={"x": 0, "y": 0, "width": W, "height": H})
                    pg2.close()
        html = sheet(boxes)
        (SCR / "sheet.html").write_text(html)
        pg3 = br.new_page(viewport={"width": 2400, "height": 1200})
        pg3.goto((SCR / "sheet.html").as_uri())
        pg3.wait_for_timeout(800)
        pg3.screenshot(path=str(OUT / "crest-v2-sheet.png"), full_page=True)
        (SCR / "true.html").write_text(true_size(boxes))
        pg4 = br.new_page(viewport={"width": 816, "height": 1056}, device_scale_factor=300 / 96)
        pg4.goto((SCR / "true.html").as_uri())
        pg4.wait_for_timeout(400)
        pg4.screenshot(path=str(OUT / "crest-v2-true-size-letter.png"))
        pg4.pdf(path=str(OUT / "crest-v2-true-size-letter.pdf"), width="8.5in", height="11in", print_background=True)
        br.close()
    sys.path.insert(0, str(ROOT / "tools/printables"))
    import ipkit
    from pypdf import PdfReader, PdfWriter
    pdf = OUT / "crest-v2-true-size-letter.pdf"
    w = PdfWriter(clone_from=PdfReader(str(pdf)))
    ipkit.clean_meta(w, "Crest Line round 2: true-size marks", "Embroidery mark proofs")
    with open(pdf, "wb") as fh:
        w.write(fh)
    print("done", OUT)


if __name__ == "__main__":
    main()
