"""Geometry helpers for the v2 crest marks (Bob, Dec 2026).

All marks live in a 1000 x 1000 box. Shapes are authored as point lists and turned into
smooth cubic-bezier SVG paths (Catmull-Rom -> Bezier), or as tapered strokes along a spine.
A point written as (x, y, 1) is a sharp corner.
"""
import math


def _pt(p):
    return (p[0], p[1]), (len(p) > 2 and p[2] == 1)


def blob(points, closed=True, tension=1.0):
    """Smooth path through points. Sharp points get no tangent continuity."""
    pts = [_pt(p) for p in points]
    n = len(pts)
    def P(i):
        return pts[i % n][0] if closed else pts[max(0, min(n - 1, i))][0]
    def sharp(i):
        return pts[i % n][1] if closed else (i <= 0 or i >= n - 1 or pts[i][1])
    def tangent(i):
        if sharp(i):
            return (0.0, 0.0)
        a, b = P(i - 1), P(i + 1)
        return ((b[0] - a[0]) / 6 * tension, (b[1] - a[1]) / 6 * tension)
    d = [f"M{P(0)[0]:.1f},{P(0)[1]:.1f}"]
    segs = n if closed else n - 1
    for i in range(segs):
        p0, p1 = P(i), P(i + 1)
        t0, t1 = tangent(i), tangent(i + 1)
        c1 = (p0[0] + t0[0], p0[1] + t0[1])
        c2 = (p1[0] - t1[0], p1[1] - t1[1])
        d.append(f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p1[0]:.1f},{p1[1]:.1f}")
    if closed:
        d.append("Z")
    return " ".join(d)


def _catmull(pts, samples=40):
    """Sample a Catmull-Rom spline through pts (open)."""
    out = []
    ext = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for s in range(samples):
            t = s / samples
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


def stroke(spine, widths, cap_start="round", cap_end="point"):
    """Tapered stroke along a smooth spine.

    widths: list of (t, w) pairs, t in 0..1 along the length; linear between them (eased).
    caps: 'point' (taper to the width given, sharp) or 'round'.
    Returns a closed SVG path (dense polyline smoothed by blob of the outline).
    """
    pts = _catmull([tuple(p) for p in spine], samples=30)
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.dist(a, b))
    tot = L[-1] or 1
    def W(t):
        for (t0, w0), (t1, w1) in zip(widths, widths[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / ((t1 - t0) or 1)
                u = u * u * (3 - 2 * u)
                return w0 + (w1 - w0) * u
        return widths[-1][1]
    left, right = [], []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        t = L[i] / tot
        w = W(t) / 2
        if cap_end == "point":
            w *= min(1.0, ((1 - t) / 0.14) ** 0.55)
        if cap_start == "point":
            w *= min(1.0, (t / 0.14) ** 0.55)
        left.append((p[0] + nx * w, p[1] + ny * w))
        right.append((p[0] - nx * w, p[1] - ny * w))
    def arc(c, a, b, flip, k=8):
        out = []
        ang0 = math.atan2(a[1] - c[1], a[0] - c[0])
        r = math.dist(a, c)
        for j in range(1, k):
            ang = ang0 + (math.pi * j / k) * (1 if flip else -1)
            out.append((c[0] + r * math.cos(ang), c[1] + r * math.sin(ang)))
        return out
    def tip(i, j):
        (x0, y0), (x1, y1) = pts[j], pts[i]
        m = math.hypot(x1 - x0, y1 - y0) or 1
        ext = W(1.0 if i else 0.0) * 0.9 + 4
        return (x1 + (x1 - x0) / m * ext, y1 + (y1 - y0) / m * ext)
    poly = left[:]
    if cap_end == "round":
        poly += arc(pts[-1], left[-1], right[-1], False)

    poly += right[::-1]
    if cap_start == "round":
        poly += arc(pts[0], right[0], left[0], False)

    # thin the polyline a little and emit as straight segments (dense enough to read as curves)
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in poly) + " Z"
    return d


def ellipse(cx, cy, rx, ry, rot=0):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})"/>'
