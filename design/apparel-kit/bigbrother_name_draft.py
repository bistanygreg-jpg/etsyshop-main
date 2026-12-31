"""Big Brother toddler tee with a custom name, front print only (Dec 31, 2026): unpublished draft, a NEW product.
Printify text layer "His name" sits under the art. Refuses to touch a product that is on Etsy or has its name field on, and never publishes.
Turning the layer into a buyer field needs Printify's editor. After that, never run "sample" again: it would wipe the field.
Usage: python3 design/apparel-kit/bigbrother_name_draft.py create <art.png>  |  sample <product_id> <name> [scale]"""
import base64, json, sys
from bigsister_name_draft import call, S
COLOURS = ('Natural', 'White', 'Athletic Heather', 'Heather Dust')
def front(art, name, scale=.8):
    return [{'position': 'front', 'images': [{'id': art, 'x': .5, 'y': .375, 'scale': .98, 'angle': 0},
        {'name': 'His name', 'type': 'text/svg', 'height': 260, 'width': 1600, 'x': .5, 'y': .845, 'scale': scale, 'angle': 0, 'font_family': 'Barlow Condensed', 'font_size': 200,
         'font_weight': 700, 'font_color': '#204D39', 'font_style': 'normal', 'input_text': name, 'text_align': 'center'}]}]
TITLE = 'Big Brother Shirt Toddler, Custom Name Pregnancy Announcement Tee, Sizes 2T to 5T'
DESC = '''A big brother shirt for toddlers with his own name on the front, sizes 2T to 5T. BIG is printed large enough to read across the room, his name sits right under it, and between them are an oak leaf for the big brother and a little acorn for the baby on the way. There's no year and no holiday on it, so it works for an announcement any month.

HOW TO PERSONALIZE: type his name, up to 10 letters. We print it exactly as typed, so please check the spelling.

WHO IT'S FOR: toddlers becoming a big brother, for a pregnancy announcement, a baby shower, a family photo or the day he meets the baby.

• Bella+Canvas 3001T toddler tee, soft jersey cotton
• Large front print: "BIG brother" with an oak leaf, an acorn and his name, in one forest-green ink
• Plain back
• The stitched look is part of the printed design; it is not embroidery
• Colors: Natural, White, Athletic Heather, Heather Dust. Toddler sizes 2T to 5T
• Pairs with our Big Sister flower tee and Big Cousin acorn tee
• Designed by Milestone & Meaning; made to order by our production partner.

Planning a photo? Order about three weeks before.

SIZING: toddler sizes 2T to 5T. See the size chart photo; size up for room to grow.
CARE: machine wash cold inside out, tumble dry low, don't iron the print.
PRODUCTION: made to order for you, then shipped.

AI design tools were used in creating this design.'''
TAGS = ['big brother shirt', 'custom name shirt', 'personalized brother', 'big brother toddler', 'brother announcement', 'pregnancy reveal', 'baby announcement',
        'new big brother', 'big brother gift', 'toddler name shirt', 'big brother to be', 'sibling shirt', 'new baby on the way']
if __name__ == '__main__':
    if sys.argv[1] == 'create':
        assert len(set(TAGS)) == 13 and all(len(t) <= 20 for t in TAGS)
        vs = call('GET', 'catalog/blueprints/580/print_providers/39/variants.json')['variants']
        on = [v['id'] for v in vs if v['options']['color'] in COLOURS]; assert len(on) == 16, [v['title'] for v in vs]
        u = call('POST', 'uploads/images.json', {'file_name': 'bigbrother_name_front.png', 'contents': base64.b64encode(open(sys.argv[2], 'rb').read()).decode()})
        r = call('POST', S + '.json', {'title': TITLE, 'description': DESC, 'tags': TAGS, 'blueprint_id': 580, 'print_provider_id': 39,
            'variants': [{'id': i, 'price': 1999, 'is_enabled': True} for i in on], 'print_areas': [{'variant_ids': on, 'placeholders': front(u['id'], 'Benjamin')}]})
    else:
        pid, name = sys.argv[2:4]
        d = call('GET', f'{S}/{pid}.json'); assert not (d.get('external') or {}).get('id'), 'on Etsy: stop'
        assert 'personalisation' not in json.dumps(d.get('sales_channel_properties')), 'name field is on: stop'
        art = next(i['id'] for i in d['print_areas'][0]['placeholders'][0]['images'] if i.get('type') == 'image/png')
        r = call('PUT', f'{S}/{pid}.json', {'print_areas': [{'variant_ids': d['print_areas'][0]['variant_ids'], 'placeholders': front(art, name, float(sys.argv[4]) if len(sys.argv) > 4 else .8)}]})
    if 'id' not in r: sys.exit(json.dumps(r)[:900])
    print(r['id'], 'external', r.get('external'), sorted({(v['price'], v['cost']) for v in r['variants'] if v['is_enabled']}), sum(v['is_enabled'] and v['is_available'] for v in r['variants']), 'on and in stock')
