"""Front-only Big Sister sweatshirt with a custom name (Dec 30, 2026): unpublished draft, a NEW product.
Printify text layer "Her name" sits inside the front print. Refuses to touch a product that is on Etsy, and never publishes.
Turning the layer into a buyer field needs Printify's editor (Mac). After that, never run this again: it would wipe the field.
Usage: python3 design/apparel-kit/bigsister_name_draft.py create <art.png>  |  sample <product_id> <name>"""
import base64, json, os, subprocess, sys, tempfile
A = 'https://api.printify.com/v1/'; S = 'shops/29591075/products'
COLOURS = ('Natural Heather', 'Heather', 'Pink'); PROTECTED = {'6b1fdac25b4473afa3021587', '6b30881ebe8c0cf8b305f42c', '6b35512599b30b347d03c0e9'}  # last: name field on since Dec 30
def call(m, p, b=None):
    c = ['curl', '-sS', '-X', m, '-H', 'Authorization: Bearer proxy-injected', '-H', 'Content-Type: application/json', A + p]
    if b is not None:
        f = os.path.join(tempfile.mkdtemp(), 'b.json'); open(f, 'w').write(json.dumps(b)); c += ['-d', '@' + f]
    return json.loads(subprocess.run(c, capture_output=True, text=True, check=True).stdout)
def front(art, name):
    return [{'position': 'front', 'images': [{'id': art, 'x': .5, 'y': .385, 'scale': .92, 'angle': 0},
        {'name': 'Her name', 'type': 'text/svg', 'height': 260, 'width': 1600, 'x': .5, 'y': .855, 'scale': .42, 'angle': 0, 'font_family': 'Fraunces', 'font_size': 200,
         'font_weight': 600, 'font_color': '#204D39', 'font_style': 'italic', 'input_text': name, 'text_align': 'center'}]}]
DESC = '''A personalized big sister sweatshirt for toddlers, sizes 2T to 7T, with her own name on the front. BIG is printed large enough to read across the room, with a flower for the big sister and a tiny acorn for the baby on the way.

HOW TO PERSONALIZE: type her name, up to 10 letters. We print it exactly as typed, so please check the spelling.

WHO IT'S FOR: toddlers becoming a big sister, for a pregnancy announcement, a baby shower, a family photo or the day she meets the baby.

• Rabbit Skins toddler fleece crewneck, soft and warm
• Front print: "BIG sister" with a flower, an acorn and her name, in one forest-green ink
• Plain back
• The stitched look is part of the printed design; it is not embroidery
• Colors: Natural Heather, Heather and Pink
• Designed by Milestone & Meaning; made to order by our production partner.

Planning a photo? Order about three weeks before.

SIZING: toddler sizes 2T to 7T. Please check the size chart in the photos before you order.
CARE: wash inside out on cold, tumble dry low.
PRODUCTION: made to order for you, then shipped.

AI design tools were used in creating this design.'''
TAGS = ['custom big sister', 'name sweatshirt kid', 'big sister toddler', 'personalized sister', 'custom name sweater', 'big sister gift', 'pregnancy reveal',
        'baby announcement', 'new big sister', 'toddler name shirt', 'big sister to be', 'sibling sweatshirt', 'new baby on the way']
if __name__ == '__main__':
    if sys.argv[1] == 'create':
        assert len(TAGS) == 13 and all(len(t) <= 20 for t in TAGS)
        vs = call('GET', 'catalog/blueprints/1644/print_providers/217/variants.json')['variants']
        ids = [v['id'] for v in vs]; on = [v['id'] for v in vs if v['options']['color'] in COLOURS]
        u = call('POST', 'uploads/images.json', {'file_name': 'bigsister_name_front.png', 'contents': base64.b64encode(open(sys.argv[2], 'rb').read()).decode()})
        r = call('POST', S + '.json', {'title': 'Personalized Big Sister Sweatshirt Toddler, Custom Name Pregnancy Announcement Crewneck, Flower and Acorn, 2T to 7T',
            'description': DESC, 'tags': TAGS, 'blueprint_id': 1644, 'print_provider_id': 217,
            'variants': [{'id': i, 'price': 2999, 'is_enabled': i in on} for i in on],
            'print_areas': [{'variant_ids': on, 'placeholders': front(u['id'], 'Mia')}]})
    else:
        pid, name = sys.argv[2:4]; assert pid not in PROTECTED
        d = call('GET', f'{S}/{pid}.json'); assert not (d.get('external') or {}).get('id'), 'on Etsy: stop'
        art = next(i['id'] for i in d['print_areas'][0]['placeholders'][0]['images'] if i.get('type') == 'image/png')
        r = call('PUT', f'{S}/{pid}.json', {'print_areas': [{'variant_ids': d['print_areas'][0]['variant_ids'], 'placeholders': front(art, name)}]})
    if 'id' not in r: sys.exit(json.dumps(r)[:900])
    print(r['id'], 'external', r.get('external'), sorted({(v['price'], v['cost']) for v in r['variants'] if v['is_enabled']}), sum(v['is_enabled'] for v in r['variants']), 'on')
