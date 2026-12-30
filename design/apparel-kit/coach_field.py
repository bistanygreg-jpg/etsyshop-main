"""Coach poster draft: jersey name as a Printify text layer called "Coach's name" (Dec 28, 2026). Edits the unpublished draft only; never publishes.
The sample text is COACH, so the print still reads right if the field is left unswitched. Turning on personalization needs Printify's editor.
Usage: python3 design/apparel-kit/coach_field.py <dir with coach_18x24.jpg and coach_24x36.jpg> [sample text]
Printify stretches the text to the layer width, so a very short name alone ("AL") prints huge: ask buyers to type "COACH AL"."""
import base64, json, subprocess, sys, tempfile, os
sys.exit('Stop: the name field has been on since Dec 30, 2026; running this would wipe it.')
A = 'https://api.printify.com/v1/'; P = 'shops/29591075/products/6b2b248e864e3d8c7b067925.json'
def call(m, p, b=None):
    c = ['curl', '-sS', '-X', m, '-H', 'Authorization: Bearer proxy-injected', '-H', 'Content-Type: application/json', A + p]
    if b is not None:
        f = os.path.join(tempfile.mkdtemp(), 'b.json'); open(f, 'w').write(json.dumps(b)); c += ['-d', '@' + f]
    return json.loads(subprocess.run(c, capture_output=True, text=True, check=True).stdout)
NAME = sys.argv[2] if len(sys.argv) > 2 else 'COACH'
d = call('GET', P); assert not (d.get('external') or {}).get('id'), 'live listing: stop'
pa = []
for a in d['print_areas']:
    s, y = ('24x36', .3667) if 43150 in a['variant_ids'] else ('18x24', .3535)
    u = call('POST', 'uploads/images.json', {'file_name': f'coach-{s}-blank-name.jpg', 'contents': base64.b64encode(open(f'{sys.argv[1]}/coach_{s}.jpg', 'rb').read()).decode()})
    pa.append({'variant_ids': a['variant_ids'], 'background': '#ffffff', 'placeholders': [{'position': 'front', 'images': [
        {'id': u['id'], 'x': .5, 'y': .5, 'scale': 1, 'angle': 0},
        {'name': "Coach's name", 'type': 'text/svg', 'height': 260, 'width': 2400, 'x': .5, 'y': y, 'scale': .30, 'angle': 0, 'font_family': 'Graduate', 'font_size': 220,
         'font_weight': 400, 'font_color': '#1F3A5F', 'font_style': 'normal', 'input_text': NAME, 'text_align': 'center'}]}]})
r = call('PUT', P, {'print_areas': pa})
if 'variants' not in r: sys.exit(json.dumps(r)[:600])
k = lambda q: [(v['id'], v['price'], v['cost'], v['is_enabled']) for v in q['variants']]
print('variants same', k(d) == k(r), 'external', r.get('external'))
for a in r['print_areas']: print(len(a['variant_ids']), [(i['name'], i['x'], i['y'], i['scale'], i.get('input_text')) for i in a['placeholders'][0]['images']])
