"""First photo for matching shirts: three real Printify front renders in three colours, cut from their white background and set together (2000x2000).
Nothing on the shirts is redrawn. Dark or bright shirts only (a white shirt can't be cut out this way).
Usage: python3 design/photo-pack/trio.py <product> <camera> <variant top> <variant left> <variant right> <out.jpg>"""
import base64, io, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
p, cam, *vs, out = sys.argv[1:]
S = 1340; BG = (243, 236, 221)
def shirt(v):
    raw = subprocess.run(['curl', '-sS', '-f', f'https://images.printify.com/mockup/{p}/{v}/{cam}/x.jpg?s=2048'], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(raw)).convert('RGB'); a = np.array(im).astype(int)
    m = Image.fromarray(np.where((a.min(2) < 150), 255, 0).astype('uint8')).convert('L')
    big = Image.new('L', (m.width + 2, m.height + 2), 0); big.paste(m, (1, 1))  # fill the cream print back in: only the outside is background
    ImageDraw.floodfill(big, (0, 0), 128); m = big.point(lambda x: 0 if x == 128 else 255).crop((1, 1, m.width + 1, m.height + 1))
    m = m.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    return im.resize((S, S), Image.LANCZOS), m.resize((S, S), Image.LANCZOS)
c = Image.new('RGB', (2000, 2000), BG)
for v, (cx, top) in zip(vs, [(1000, -150), (548, 690), (1452, 690)]):
    im, m = shirt(v); xy = (cx - S // 2, top)
    sh = Image.new('L', c.size, 0); sh.paste(m, (xy[0], xy[1] + 16)); sh = sh.filter(ImageFilter.GaussianBlur(20)).point(lambda x: x * .28)
    c.paste((60, 45, 30), (0, 0), sh); c.paste(im, xy, m)
t = tempfile.mkdtemp(prefix='trio_'); h = os.path.join(t, 'html'); os.makedirs(h); b = io.BytesIO(); c.save(b, 'PNG')
open(os.path.join(h, 'trio.html'), 'w').write(f"""<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700&display=swap" rel="stylesheet">
<body style="margin:0;width:2000px;height:2000px;position:relative"><img src="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}" style="display:block">
<div style="position:absolute;left:0;right:0;top:1878px;text-align:center;font:700 74px 'Barlow Condensed';letter-spacing:.06em;color:#204D39">Each shirt sold separately</div>""")
subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots.js'), h, t], check=True)
os.makedirs(os.path.dirname(out), exist_ok=True); shutil.move(os.path.join(t, 'trio.jpg'), out); print('wrote', out)
