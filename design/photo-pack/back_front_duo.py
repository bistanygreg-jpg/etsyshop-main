"""One square photo: the back print large, the front tee smaller beside it (real Printify renders, cut out).
Usage: python3 design/photo-pack/back_front_duo.py <product_id> <variant_id> <back_cam> <front_cam> <out.jpg>"""
import io, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
pid, var, bc, fc, out = sys.argv[1:6]
def tee(cam):
    i = Image.open(io.BytesIO(subprocess.run(['curl', '-sS', '--retry', '3', f'https://images.printify.com/mockup/{pid}/{var}/{cam}/x.jpg?s=2048'], capture_output=True, check=True).stdout)).convert('RGB')
    f = i.copy(); ImageDraw.floodfill(f, (2, 2), (255, 0, 255), thresh=14)
    a = Image.fromarray((~(np.array(f) == (255, 0, 255)).all(2) * 255).astype('uint8')).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
    i.putalpha(a); return i.crop(a.getbbox())
c = Image.new('RGBA', (2000, 2000), '#F3ECDD')
def put(t, w, x, y, edge=0):
    t = t.resize((w, t.height * w // t.width), Image.LANCZOS)
    s = Image.new('RGBA', c.size); s.paste((40, 50, 40, 75), (x, y + 14), t.getchannel('A')); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(22)))
    if edge:  # cream edge, so the front tee stands out from the back one
        e = Image.new('RGBA', c.size, (243, 236, 221, 0)); e.paste((243, 236, 221, 255), (x, y), t.getchannel('A')); e = e.filter(ImageFilter.MaxFilter(edge)); c.alpha_composite(e)
    c.alpha_composite(t, (max(x, 0), y), (max(-x, 0), 0)); return t.height
put(tee(bc), 1900, -110, 60)
put(tee(fc), 1000, 965, 1110, 25)
c.convert('RGB').save(out, quality=90)
