"""Coach poster photo with EXAMPLE signatures: the real Printify front render, with invented scribbles drawn on the shirt (2000x2000).
The scribbles are random pen loops, never letters or names, and the photo says "Example signatures" so nobody takes it for a customer's poster.
Only reads the public mockup picture: it never touches the product (its name field would break).
Usage: python3 design/photo-pack/example_signatures.py <product/variant/camera> <out.jpg>"""
import base64, math, os, random, shutil, subprocess, sys, tempfile
ref, out = sys.argv[1:3]; R = random.Random(27)
t = tempfile.mkdtemp(prefix='sig_'); h = os.path.join(t, 'html'); os.makedirs(h); f = os.path.join(t, 'p.jpg')
subprocess.run(['curl', '-sS', '-f', '-o', f, f'https://images.printify.com/mockup/{ref}/x.jpg?s=2048'], check=True)
def scribble(x, y, w, rot, col, sw):
    bumps = R.randint(4, 9); tall = {0} | ({R.randint(2, bumps - 1)} if R.random() < .7 else set()); loop = R.uniform(.25, 1.1); slant = R.uniform(.1, .5)
    hs = [w * (R.uniform(.24, .38) if i in tall else R.uniform(.05, .13)) for i in range(bumps)]; pts = []; n = 26
    for i, hh in enumerate(hs):  # each bump is one pen loop; a few are tall, the rest small
        step = w * .8 / bumps; wd = step * loop * (1.5 if i in tall else 1)
        for j in range(n):
            a = 2 * math.pi * j / n; up = hh * (1 - math.cos(a)) / 2
            pts.append((w * .1 + (i + j / n) * step - wd * .5 * math.sin(a) + up * slant, -up + (w * .03 * math.sin(a) if i % 2 else 0)))
    pts.append((w * R.uniform(.95, 1.08), -w * R.uniform(-.03, .08))); d = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)
    if R.random() < .4: d += f' M{w * .12:.0f} {w * .1:.0f} Q{w * .5:.0f} {w * R.uniform(.02, .16):.0f} {w * .95:.0f} {w * .06:.0f}'
    return f'<path transform="translate({x} {y}) rotate({rot:.1f})" d="{d}" stroke="{col}" stroke-width="{sw}"/>'
INK = ['#1b1b1f', '#1F3A5F', '#1b1b1f', '#7A1F1F', '#1F3A5F']
spots = [(765, 945, 215), (1040, 935, 225), (785, 1050, 180), (1030, 1060, 240), (765, 1165, 235), (1065, 1170, 205), (790, 1285, 190), (1020, 1290, 250), (765, 1400, 225), (1055, 1405, 205), (590, 885, 115), (1350, 875, 115)]
sig = ''.join(scribble(x, y, w, R.uniform(-9, 7), INK[i % 5], R.choice([5, 6, 7])) for i, (x, y, w) in enumerate(spots))
img = base64.b64encode(open(f, 'rb').read()).decode()
open(os.path.join(h, 's.html'), 'w').write(f"""<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,600&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">
<body style="margin:0;width:2000px;height:2000px;background:#fff;position:relative;overflow:hidden">
<svg viewBox="24 150 2000 2000" width="2000" height="2000" style="position:absolute;left:0;top:0"><image href="data:image/jpeg;base64,{img}" width="2048" height="2048"/><g fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".92">{sig}</g></svg>
<div style="position:absolute;left:0;right:0;bottom:0;height:262px;background:#1F3A5F;color:#fff;text-align:center"><div style="font:italic 600 104px/1 Fraunces;padding-top:38px">Example signatures</div>
<div style="font:600 58px/1 'Barlow Condensed';letter-spacing:.04em;margin-top:28px">Your poster arrives unsigned, ready for your team to sign.</div></div>""")
subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots.js'), h, t], check=True)
os.makedirs(os.path.dirname(out), exist_ok=True); shutil.move(os.path.join(t, 's.jpg'), out); print('wrote', out)
