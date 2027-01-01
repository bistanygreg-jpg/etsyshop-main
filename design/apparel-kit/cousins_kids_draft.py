"""Matching cousin shirt for kids (Jan 1, 2027; for Jan 3): creates ONE unpublished Printify draft. Never publishes.
Usage: python3 design/apparel-kit/cousins_kids_draft.py <art.png>"""
import base64, json, sys
from bigsister_name_draft import call, S
COLOURS = ('Red', 'Royal', 'Navy', 'Forest Green')
TITLE = 'Matching Cousin Shirts for Kids, Family Reunion Tee, Kids Table Regulars, Cousins Shirt for Boys and Girls, Youth XS to XL'
TAGS = ['matching cousins', 'cousin shirts kids', 'family reunion kids', 'cousins shirt', 'kids table shirt', 'cousin matching tee', 'reunion shirts kids',
        'cousin photo outfit', 'funny cousin shirt', 'cousin gift for kids', 'boys cousin shirt', 'girls cousin shirt', 'family gathering tee']
DESC = '''Matching cousin shirts for kids, for the crowd that has held down the kids' table for years. COUSINS runs right across the chest in big letters, with "kids' table regulars" underneath, so the whole group reads as a set in one photo.

EACH SHIRT IS SOLD SEPARATELY: pick a size and color for each cousin and add them to your cart one at a time. Give everyone the same color, or one color each.

WHO IT'S FOR: cousins at a family reunion, a holiday dinner, a beach week, a sleepover or a group photo.

• Kids Heavy Cotton tee (Gildan 5000B), classic crew neck
• Large front print in one cream ink: "COUSINS, kids' table regulars" with a small acorn
• Plain back
• Colors: Red, Royal, Navy, Forest Green. Sizes XS to XL
• No year and no holiday on it, so it works for every get-together
• Designed by Milestone & Meaning; made to order by our production partner

Planning a photo? Order about three weeks before.

SIZING: kids' sizes XS (4), S (6-8), M (10-12), L (14-16) and XL (18-20), from the shirt maker's size guide. Check the size chart in the photos, and size up if your child is between sizes.
CARE: wash inside out on cold, tumble dry low, don't iron the print.
PRODUCTION: made to order by our production partner, then shipped.

AI design tools were used in creating this design.'''
assert len(TITLE) <= 140 and len(TAGS) == 13 and all(len(t) <= 20 for t in TAGS), [t for t in TAGS if len(t) > 20]
assert 'crew' not in (TITLE + ' '.join(TAGS)).lower()
if __name__ == '__main__':
    vs = [v for v in call('GET', 'catalog/blueprints/157/print_providers/29/variants.json')['variants'] if v['options']['color'] in COLOURS]
    assert len(vs) == 20, len(vs)
    art = call('POST', 'uploads/images.json', {'file_name': 'cousins_kids_front.png', 'contents': base64.b64encode(open(sys.argv[1], 'rb').read()).decode()})['id']
    d = call('POST', S + '.json', {'title': TITLE, 'description': DESC, 'tags': TAGS, 'blueprint_id': 157, 'print_provider_id': 29,
        'variants': [{'id': v['id'], 'price': 1699, 'is_enabled': True, 'is_default': v['title'] == 'M / Red'} for v in vs],
        'print_areas': [{'variant_ids': [v['id'] for v in vs], 'placeholders': [{'position': 'front', 'images': [{'id': art, 'x': .5, 'y': .29, 'scale': .98, 'angle': 0}]}]}]})
    print(d['id'])
