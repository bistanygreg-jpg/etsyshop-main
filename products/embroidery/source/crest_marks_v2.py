"""v2 crest marks: single-colour silhouettes in a 1000 x 1000 box (Bob, Dec 2026).

Each mark returns SVG inner markup drawn with fill=currentColor. Cut-outs (eye, gill line,
leaf veins) are drawn with class="cut" and applied through a mask by the renderer.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from crestgeo import blob, stroke


def P(d):
    return f'<path d="{d}"/>'


def C(d):
    return f'<path class="cut" d="{d}"/>'


def CS(spine, w):
    """A cut-out line (negative space) along a spine."""
    return C(stroke(spine, [(0, w * 0.5), (0.25, w), (0.75, w), (1, w * 0.5)]))


def dot(cx, cy, r, cut=False):
    cls = 'class="cut" ' if cut else ""
    return f'<circle {cls}cx="{cx}" cy="{cy}" r="{r}"/>'


import math


# ---------------------------------------------------------------- heron
def heron():
    s = []
    s.append(P(blob([(380, 222), (392, 262), (386, 300), (400, 340), (432, 384), (474, 420), (520, 444),
                     (590, 484), (662, 562), (722, 652), (772, 750, 1), (690, 694), (580, 664), (480, 648),
                     (414, 596), (396, 520), (402, 452), (380, 404), (350, 364), (336, 318), (338, 280), (350, 246)])))
    s.append(P(blob([(380, 218), (354, 196), (316, 194), (286, 206), (118, 234, 1), (288, 222),
                     (316, 240), (352, 244), (380, 234)])))
    s.append(P(stroke([(374, 222), (428, 238), (480, 268)], [(0, 24), (0.5, 15), (1, 6)], "round")))
    s.append(P(stroke([(574, 652), (582, 760), (578, 920)], [(0, 34), (0.35, 24), (1, 24)], "round", "round")))
    s.append(P(stroke([(578, 920), (530, 930), (492, 944)], [(0, 24), (1, 12)], "round")))
    s.append(P(stroke([(578, 920), (620, 936)], [(0, 24), (1, 12)], "round")))
    s.append(P(stroke([(530, 650), (488, 726), (452, 770)], [(0, 34), (1, 24)], "round", "round")))
    s.append(P(stroke([(452, 770), (458, 832), (448, 872)], [(0, 24), (1, 24)], "round", "round")))
    s.append(P(stroke([(448, 872), (424, 910)], [(0, 24), (1, 12)], "round")))
    s.append(P(stroke([(448, 872), (458, 916)], [(0, 24), (1, 12)], "round")))
    s.append(dot(326, 216, 14, cut=True))
    s.append(CS([(480, 494), (568, 518), (650, 586), (726, 696)], 22))
    return s


# ---------------------------------------------------------------- stag
def stag():
    s = []
    s.append(P(blob([(222, 640), (232, 612), (264, 594), (340, 546), (414, 488), (466, 458), (524, 462),
                     (590, 514), (640, 598), (672, 700), (700, 800), (736, 858, 1), (660, 836), (600, 846), (540, 874, 1),
                     (524, 808), (494, 770, 1), (470, 736), (430, 716), (360, 702),
                     (292, 694), (252, 682, 1), (230, 664)])))
    s.append(P(blob([(526, 470), (572, 426), (656, 398, 1), (622, 454), (562, 496)])))
    s.append('<g transform="translate(490 470) scale(1.14) translate(-490 -470)">')
    s.append(P(stroke([(480, 462), (478, 380), (500, 300), (530, 220), (536, 140), (518, 70)],
                      [(0, 46), (0.5, 34), (1, 16)])))
    s.append(P(stroke([(480, 410), (438, 394), (406, 352)], [(0, 32), (1, 12)])))
    s.append(P(stroke([(500, 306), (466, 268), (456, 214)], [(0, 32), (1, 12)])))
    s.append(P(stroke([(532, 214), (566, 176), (578, 124)], [(0, 30), (1, 12)])))
    s.append(P(stroke([(506, 462), (572, 414), (644, 352), (694, 280), (714, 196), (702, 120)],
                      [(0, 42), (0.5, 32), (1, 14)])))
    s.append(P(stroke([(646, 350), (700, 346), (744, 366)], [(0, 30), (1, 12)])))
    s.append(P(stroke([(694, 282), (748, 262), (780, 222)], [(0, 30), (1, 12)])))
    s.append('</g>')
    s.append(dot(408, 536, 14, cut=True))
    s.append(CS([(246, 662), (274, 666), (300, 676)], 22))
    s.append(CS([(546, 486), (580, 538), (594, 596)], 22))
    return s


# ---------------------------------------------------------------- pointer on point
def pointer():
    s = []
    s.append(P(blob([
        (102, 328, 1), (140, 320), (212, 312), (242, 292), (290, 282), (332, 292), (384, 324), (450, 356),
        (560, 364), (640, 360), (710, 366), (742, 378),
        (772, 406), (790, 460), (790, 530), (788, 600), (796, 660), (794, 720), (790, 752), (762, 758),
        (756, 736), (766, 690), (764, 640), (748, 594), (726, 550),
        (712, 572), (702, 640), (692, 710), (690, 748), (662, 754), (662, 728), (672, 680), (676, 620), (664, 546),
        (640, 490), (600, 474), (520, 494), (440, 538), (414, 572), (414, 660), (416, 748), (384, 756),
        (382, 720), (384, 640), (376, 576), (350, 562), (316, 584), (294, 612), (286, 648), (262, 650),
        (264, 618), (280, 580), (306, 544), (336, 500), (340, 462), (318, 428), (296, 408), (240, 396), (170, 390),
        (120, 380), (104, 358, 1)])))
    s.append(P(stroke([(740, 384), (830, 362), (930, 340)], [(0, 36), (1, 8)])))
    s.append(dot(232, 320, 14, cut=True))
    s.append(CS([(296, 300), (320, 334), (322, 386), (302, 414)], 22))
    s.append(CS([(730, 500), (744, 460), (730, 420)], 22))
    return s


# ---------------------------------------------------------------- trout
def trout():
    s = []
    s.append(P(blob([
        (148, 616, 1), (170, 572), (230, 504), (316, 436), (414, 386), (470, 370), (520, 318, 1), (586, 354),
        (668, 376), (744, 410), (798, 452), (920, 396, 1), (888, 500), (916, 612, 1), (800, 540),
        (760, 524), (768, 562, 1), (716, 520), (640, 508), (586, 514), (592, 554, 1), (536, 526),
        (440, 540), (370, 574), (346, 618, 1), (318, 598), (250, 628), (196, 644), (160, 636)])))
    s.append(dot(226, 560, 14, cut=True))
    s.append(CS([(312, 484), (288, 552), (296, 612)], 22))
    s.append(CS([(380, 466), (520, 436), (680, 446), (790, 482)], 22))
    return s


# ---------------------------------------------------------------- fox in motion
def fox():
    s = []
    s.append(P(blob([
        (96, 520, 1), (140, 498), (196, 466), (226, 440), (242, 366, 1), (276, 430), (330, 432),
        (420, 404), (520, 392), (610, 410), (680, 440), (716, 470), (700, 520), (640, 540),
        (560, 534), (470, 548), (390, 562), (320, 554), (262, 538), (196, 538), (136, 532)])))
    s.append(P(blob([(680, 446), (760, 408), (860, 392), (942, 410), (972, 446, 1), (912, 462), (840, 490), (760, 512), (690, 506)])))
    s.append(P(stroke([(330, 540), (262, 584), (196, 612), (160, 620)], [(0, 54), (0.5, 32), (1, 26)], "round", "round")))
    s.append(P(stroke([(372, 552), (318, 604), (270, 636), (244, 646)], [(0, 48), (0.5, 30), (1, 26)], "round", "round")))
    s.append(P(stroke([(650, 500), (724, 556), (800, 590), (846, 598)], [(0, 74), (0.4, 32), (1, 26)], "round", "round")))
    s.append(P(stroke([(606, 520), (666, 584), (726, 626), (762, 640)], [(0, 54), (0.45, 30), (1, 26)], "round", "round")))
    s.append(P(blob([(262, 436), (290, 372, 1), (312, 436)])))
    s.append(dot(196, 478, 14, cut=True))
    s.append(CS([(890, 398), (906, 428), (906, 462)], 22))
    return s


# ---------------------------------------------------------------- pheasant
def pheasant():
    s = []
    s.append(P(blob([
        (214, 296, 1), (252, 270), (290, 258), (320, 240, 1), (330, 268), (352, 300), (372, 350),
        (430, 390), (530, 410), (620, 440), (680, 470), (690, 520), (640, 570), (560, 610), (470, 620),
        (400, 600), (346, 548), (318, 470), (304, 400), (292, 340), (262, 316)])))
    s.append(P(stroke([(610, 470), (740, 430), (860, 380), (960, 330)], [(0, 76), (0.5, 46), (1, 6)])))
    s.append(P(stroke([(626, 494), (760, 468), (884, 432)], [(0, 42), (1, 6)])))
    s.append(P(stroke([(460, 600), (452, 690), (436, 772)], [(0, 34), (0.4, 24), (1, 24)], "round", "round")))
    s.append(P(stroke([(436, 772), (390, 784)], [(0, 22), (1, 9)], "round")))
    s.append(P(stroke([(436, 772), (470, 790)], [(0, 22), (1, 9)], "round")))
    s.append(P(stroke([(520, 600), (548, 680), (590, 740)], [(0, 34), (0.4, 24), (1, 22)], "round", "round")))
    s.append(P(stroke([(590, 740), (630, 744)], [(0, 22), (1, 9)], "round")))
    s.append(dot(262, 290, 14, cut=True))
    s.append(CS([(296, 352), (336, 340), (372, 352)], 22))
    s.append(CS([(430, 440), (520, 450), (600, 500), (640, 540)], 22))
    return s


# ---------------------------------------------------------------- oak sprig + acorns
def _leaf(base, tip, width, lobes=4, sinus=0.42):
    bx, by = base
    tx, ty = tip
    L = math.dist(base, tip)
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux
    left, right = [], []
    def env(t):
        return (math.sin(math.pi * min(1, max(0, t) ** 0.85)) ** 0.6) * width / 2
    step = 0.84 / lobes
    for i in range(lobes):
        t0 = 0.1 + i * step
        for dt, f in [(0.0, sinus), (0.28, 0.86), (0.5, 1.0), (0.72, 0.86)]:
            t = t0 + dt * step
            w = env(t) * f
            px, py = bx + ux * L * t, by + uy * L * t
            left.append((px + nx * w, py + ny * w))
            right.append((px - nx * w, py - ny * w))
    t = 0.94
    tipL = (bx + ux * L * t + nx * 34, by + uy * L * t + ny * 34)
    tipR = (bx + ux * L * t - nx * 34, by + uy * L * t - ny * 34)
    pts = [(bx, by, 1)] + left + [tipL, (tx, ty), tipR] + right[::-1]
    return blob(pts)


def _acorn(cx, cy, ang):
    a = math.radians(ang)
    def R(x, y, *f):
        return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a), *f)
    cap = blob([R(-54, 14), R(-46, -18), R(-14, -40), R(14, -40), R(46, -18), R(54, 14), R(0, 22)])
    nut = blob([R(-40, 36), R(40, 36), R(44, 86), R(28, 132), R(0, 162, 1), R(-28, 132), R(-44, 86)])
    stem = stroke([R(0, -38)[:2], R(4, -70)[:2]], [(0, 26), (1, 24)], "round", "round")
    return [P(cap), P(nut), P(stem)]


def oak():
    s = []
    s.append(P(stroke([(520, 930), (512, 780), (494, 620), (470, 470)], [(0, 24), (1, 30)], "round", "round")))
    s.append(P(_leaf((472, 486), (300, 96), 270)))
    s.append(P(_leaf((494, 580), (880, 330), 240)))
    s.append(CS([(468, 470), (390, 300), (320, 150)], 22))
    s.append(CS([(510, 566), (690, 440), (836, 354)], 22))
    s.append(P(stroke([(500, 690), (440, 700), (400, 690)], [(0, 24), (1, 24)], "round", "round")))
    s.append(P(stroke([(506, 720), (560, 740), (610, 730)], [(0, 24), (1, 24)], "round", "round")))
    s += _acorn(370, 760, 22)
    s += _acorn(626, 800, -16)
    return s


# ---------------------------------------------------------------- swallow
def swallow():
    half = [(148, 500), (160, 484), (192, 472), (232, 474), (276, 466), (336, 416), (414, 330), (504, 252), (612, 194), (730, 172, 1),
            (640, 236), (566, 304), (508, 374), (472, 440), (500, 470), (570, 478), (640, 484), (770, 452), (912, 414, 1),
            (764, 482), (712, 500)]
    low = []
    for p in half[1:-1][::-1]:
        low.append((p[0], 1000 - p[1]) + ((1,) if len(p) > 2 else ()))
    pts = half + low
    return [f'<g transform="rotate(-24 520 500)">', P(blob(pts)), '</g>']


# ---------------------------------------------------------------- end
MARKS = {"heron": heron, "stag": stag, "pointer": pointer, "trout": trout,
         "fox": fox, "pheasant": pheasant, "oak": oak, "swallow": swallow}


def laurel(color="#B08D45"):
    """Two fine laurel branches meeting under the mark (heritage variant)."""
    out = []
    R, cy0 = 380, 500
    for side in (-1, 1):
        pts = [(500 + side * R * math.cos(math.radians(a)), cy0 - R * math.sin(math.radians(a)))
               for a in range(-84, 52, 8)]
        pts[0] = (500 - side * 40, cy0 + R * 0.99 + 10)
        out.append(P(stroke(pts, [(0, 22), (1, 14)], "round", "point")))
        for k, a in enumerate(range(-66, 48, 10)):
            ar = math.radians(a)
            cx, cy = 500 + side * R * math.cos(ar), cy0 - R * math.sin(ar)
            tx, ty = -side * math.sin(ar), -math.cos(ar)        # tangent toward the top
            for off in (-1, 1):
                rot = math.radians(32 * off)
                ux = tx * math.cos(rot) - ty * math.sin(rot)
                uy = tx * math.sin(rot) + ty * math.cos(rot)
                L = 74 - k * 1.6
                ex, ey = cx + ux * L, cy + uy * L
                mx, my = cx + ux * L * 0.45, cy + uy * L * 0.45
                nx, ny = -uy * 17, ux * 17
                out.append(P(blob([(cx, cy, 1), (mx + nx, my + ny), (ex, ey, 1), (mx - nx, my - ny)])))
    return out


def group(name, color, uid, laurel_color=None):
    """<defs> + <g> for embedding a mark in any SVG (1000-unit space)."""
    inner = MARKS[name]()
    solid = "".join(x for x in inner if 'class="cut"' not in x)
    cuts = "".join(x.replace('class="cut" ', '') for x in inner if 'class="cut"' in x)
    d = (f'<mask id="m{uid}" maskUnits="userSpaceOnUse" x="-300" y="-300" width="1600" height="1600">'
         f'<rect x="-300" y="-300" width="1600" height="1600" fill="#fff"/><g fill="#000">{cuts}</g></mask>')
    g = f'<g fill="{color}" mask="url(#m{uid})">{solid}</g>'
    if laurel_color:
        g = (f'<g fill="{laurel_color}">{"".join(laurel())}</g>'
             f'<g transform="translate(500 486) scale(0.66) translate(-500 -500)">{g}</g>')
    return d, g


_n = [0]


def svg(name, color="#1C2B45", size=None, bg=None, laurel_color=None):
    _n[0] += 1
    d, g = group(name, color, f"{name}{_n[0]}", laurel_color)
    sz = f' width="{size}" height="{size}"' if size else ""
    bgr = f'<rect width="1000" height="1000" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"{sz} overflow="visible"><defs>{d}</defs>{bgr}{g}</svg>'
