"""Cut-off check: is every printed pixel inside the print area, on every enabled size?
Usage: python3 design/apparel-kit/check_print_area.py <product_id> [<product_id> ...]   (or: all)
       --shop 30111742 for the eBay store (default 29591075, Etsy)
Measures the real ink (alpha) of each art file, places it with the product's x / y / scale and compares it
with the print area of each enabled size. CUT = ink outside the area (Printify slices it off in print).
TIGHT = less than 1% of the area's height or width left. Exit code 1 if anything is CUT.
A word clipped inside the art file itself is caught earlier, by render.js ("CLIPPED").
Art and catalog downloads stay in a temp folder; never commit them."""
import io, json, subprocess, sys
from collections import defaultdict
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
API = 'https://api.printify.com/v1'
def curl(url, auth=True):
    h = ['-H', 'Authorization: Bearer proxy-injected'] if auth else []
    return subprocess.run(['curl', '-sSL', '--retry', '3', *h, url], capture_output=True, check=True).stdout
api = lambda p: json.loads(curl(API + p))
_cat, _ink = {}, {}
def areas(bp, pp):
    if (bp, pp) not in _cat:
        r = api(f'/catalog/blueprints/{bp}/print_providers/{pp}/variants.json?show-out-of-stock=1')
        _cat[bp, pp] = {v['id']: {p['position']: (p['width'], p['height']) for p in v['placeholders']} for v in r['variants']}
    return _cat[bp, pp]
def ink(src):
    """Ink box as fractions of the art file, plus its pixel size."""
    if src not in _ink:
        a = np.array(Image.open(io.BytesIO(curl(src, False))).convert('RGBA'))[:, :, 3] > 40
        h, w = a.shape; r = np.where(a.any(1))[0]; c = np.where(a.any(0))[0]
        _ink[src] = (c[0] / w, r[0] / h, (c[-1] + 1) / w, (r[-1] + 1) / h, w, h)
    return _ink[src]
def check(d):
    bad = False; cat = areas(d['blueprint_id'], d['print_provider_id'])
    print(d['id'], d['title'][:60])
    for a in d['print_areas']:
        ids = set(a['variant_ids'])
        for p in a['placeholders']:
            sizes = defaultdict(set)
            for v in d['variants']:
                if v['is_enabled'] and v['id'] in ids: sizes[cat.get(v['id'], {}).get(p['position'])].add(v['title'])
            for im in p['images']:
                if im.get('type') != 'image/png' or not im.get('src'):
                    print('  ', p['position'], im.get('name'), 'SKIPPED (not a PNG layer): look at the mockup'); continue
                l, t, r, b, w0, h0 = ink(im['src'])
                for wh, names in sizes.items():
                    if not wh: print('  ', p['position'], 'NO AREA in catalog for', sorted(names)); continue
                    W, H = wh; w = im['scale'] * W; h = w * h0 / w0; x = im['x'] * W - w / 2; y = im['y'] * H - h / 2
                    m = dict(left=x + l * w, top=y + t * h, right=W - x - r * w, bottom=H - y - b * h)
                    s = 'CUT' if min(m.values()) < -1 else 'TIGHT' if min(m['left'] / W, m['right'] / W, m['top'] / H, m['bottom'] / H) < .01 else 'ok'
                    if im.get('angle'): s += ' (rotated: look at the mockup)'
                    bad |= s.startswith('CUT')
                    print(f"   {s:5} {p['position']:6} {im['name'][:28]:28} {W}x{H}", {k: round(v) for k, v in m.items()})
    return bad
if __name__ == '__main__':
    a = sys.argv[1:]; shop = '29591075'
    if '--shop' in a: i = a.index('--shop'); shop = a[i + 1]; del a[i:i + 2]
    if a == ['all']:
        ps, n = [], 1
        while True:
            r = api(f'/shops/{shop}/products.json?limit=50&page={n}'); ps += r['data']
            if n >= r['last_page']: break
            n += 1
    else: ps = [api(f'/shops/{shop}/products/{i}.json') for i in a]
    sys.exit(1 if any([check(d) for d in ps]) else 0)
