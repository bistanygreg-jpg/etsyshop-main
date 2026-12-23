# Validation batch, Dec 22 2026. Creates UNPUBLISHED Printify drafts only: this file never calls publish.json.
#   python3 make_drafts.py check            validate titles, tags and art (no network)
#   python3 make_drafts.py update <artdir>  re-upload art and placement to the drafts already in created.json
#   python3 make_drafts.py create <artdir>  upload art and create the drafts, copying variants and prices from a proven product
# Art: node design/apparel-kit/render.js validation1.html <artdir>; posters need 3x (render_posters.js).
import json,sys,os,base64,math,urllib.request,subprocess
SHOP=29591075; API='https://api.printify.com/v1'; HERE=os.path.dirname(os.path.abspath(__file__))
AI='AI design tools were used in creating this design.'
CC='• Comfort Colors 1717, heavyweight garment-dyed cotton, relaxed fit. Size up for an oversized look.\n• Small print on the left chest, large print on the back.\n• Printed to order and shipped to you. Care: wash cold, inside out, tumble dry low.'
TOD='• Bella+Canvas 3001T toddler tee, soft jersey cotton, sizes 2T to 5T.\n• One forest-green ink. The art looks stitched, but it is printed, not embroidered.\n• Printed to order and shipped to you.'
POS='• Matte poster, 18 x 24 or 24 x 36 inches, unframed.\n• The jersey is left open for signatures. Lay it flat, sign, and let the ink dry before you roll it.\n• Works for any sport: there is no team name, league or logo.\n• Printed to order and shipped to you.'
TEE,TODR,SWR,POSR='6b1b661bf39fa301ca05f625','6b2abec41902acb66406b9e2','6b29a82057aea9a39806bfc4','6aee7a7a95c04f1e240a1ba4'
D=[
 dict(id='assistant-coach',ref=TEE,front='ac_front',back='ac_back',title='Assistant Coach Shirt, Assistant Coach Gift, End of Season Coach Thank You, Youth Sports Coach Tee, Comfort Colors Shirt',
  desc='The one who knew every name by week two, and also carried the cones. A shirt for the assistant coach your team would be lost without.\n\nFRONT: "Assistant Coach Committee" with a small whistle.\nBACK: "Assistant Coach. Knew every name by week two. Also carried the cones."\n\nGOOD TO KNOW\n'+CC,
  tags=['assistant coach gift','assistant coach','coach thank you gift','coach shirt','youth sports coach','soccer coach gift','basketball coach','end of season gift','volunteer coach','team gift for coach','coach appreciation','comfort colors tee','coach dad gift']),
 dict(id='team-manager',ref=TEE,front='tm_front',back='tm_back',title='Team Manager Shirt, Team Mom Gift, Sports Mom Shirt, Soccer Team Manager Gift, Funny Team Parent Tee, Comfort Colors Shirt',
  desc='Roster: done. Snack sign-up: done. Rain plan: done. My own lunch: still thinking about it. A shirt for the parent who said yes to running the group chat.\n\nFRONT: "Team Manager Committee" with a small clipboard.\nBACK: "Yes, I sent the schedule" over a checklist with one box left open.\n\nGOOD TO KNOW\n'+CC,
  tags=['team manager gift','team manager shirt','team mom shirt','team mom gift','sports mom shirt','soccer mom gift','team parent','youth sports mom','team thank you gift','funny sports mom','basketball mom','comfort colors tee','volunteer mom gift']),
 dict(id='folding-chair',ref=TEE,front='fc_front',back='fc_back',title='Folding Chair Society Shirt, Sideline Parent Gift, Sports Mom Shirt, Sports Dad Shirt, Tournament Weekend, Comfort Colors Tee',
  desc='Both games. Any weather. You know which chair is yours. A shirt for the parents who set up along the line every Saturday.\n\nFRONT: "Folding Chair Society" with a small camp chair.\nBACK: "Both games, any weather. Sideline chapter, every Saturday."\n\nGOOD TO KNOW\n'+CC,
  tags=['sideline parent','sports mom shirt','sports dad shirt','soccer mom shirt','soccer dad gift','baseball mom shirt','tournament mom','game day shirt','sideline mom gift','funny sports parent','team parent gift','comfort colors tee','weekend sports mom']),
 dict(id='gimme',ref=TEE,front='gc_front',back='gc_back',title='Gimme Committee Golf Shirt, Funny Golf Gift for Dad, Golf Grandpa Shirt, Golf Buddy Gift, Fathers Day Golf Tee, Comfort Colors',
  desc='"That’s good. Pick it up." For the golfer whose rulings are final until the next tee.\n\nFRONT: "Gimme Committee" with a small flag and ball.\nBACK: "Inside the leather, more or less. That’s good. Pick it up. Rulings final until the next tee."\n\nGOOD TO KNOW\n'+CC+'\n• Not affiliated with any club or tour.',
  tags=['funny golf shirt','golf gift for dad','golf grandpa','golf buddy gift','golf shirt for men','fathers day golf','golf humor','golfer gift','golf dad shirt','golf trip shirt','mens golf gift','comfort colors tee','weekend golfer']),
 dict(id='rodeo-day',ref='6b1b62489297a323bf0afb10',front='rd_front',back='rd_back',title='Kids Rodeo Day Shirt, Western Day at School Outfit, Little Cowboy Cowgirl Tee, Boots and Hat Shirt, Rodeo Birthday, Kids Gift',
  desc='Boots on before breakfast, and the hat stays on at snack time. A shirt for the kid who has been ready for rodeo day all week.\n\nFRONT: "Rodeo Day Committee" with a small cowboy hat.\nBACK: "Boots on before breakfast. Rodeo Day Committee. The hat stays on at snack time."\n\nGOOD TO KNOW\n• Gildan 5000B kids tee, sizes XS to XL. Check the size chart before you order.\n• Printed to order and shipped to you, so order at least two weeks ahead of your date.\n• Not affiliated with any rodeo or event.',
  tags=['rodeo day shirt','kids rodeo shirt','western day outfit','little cowboy shirt','cowgirl shirt kids','kids western shirt','rodeo birthday','school western day','cowboy hat shirt','boots and hat','kids graphic tee','texas kids shirt','rodeo outfit kids']),
 dict(id='sister-tee',ref=TODR,front='bs_front',back='bs_back',title='Big Sister Shirt Toddler, Big Sister 2027, New Big Sister Gift, Sibling Announcement Tee, Pregnancy Reveal, Matching Siblings',
  desc='She’s about to show someone small how it’s done. A keepsake tee for a new big sister, with a full bloom beside one little acorn.\n\nFRONT: round "Big Sister, Est. 2027" crest.\nBACK: "Big Sister. Showing someone small how it’s done."\n\nGOOD TO KNOW\n'+TOD,
  tags=['big sister shirt','big sister toddler','big sister 2027','new big sister gift','sibling announcement','pregnancy reveal','promoted big sister','matching siblings','big sister gift','toddler girl shirt','baby announcement','second baby reveal','big sis shirt']),
 dict(id='cousin-tee',ref=TODR,front='bc_front',back='bc_back',title='Big Cousin Shirt Toddler, Big Cousin 2027, New Cousin Announcement, Cousin Crew Tee, Pregnancy Reveal to Family, Cousin Gift',
  desc='Saving a seat at the kids’ table. A tee for the cousin who just got promoted, with three acorns in order of size.\n\nFRONT: round "Big Cousin, Est. 2027" crest.\nBACK: "Big Cousin. Saving a seat at the kids’ table."\n\nGOOD TO KNOW\n'+TOD,
  tags=['big cousin shirt','big cousin toddler','cousin crew','new cousin gift','cousin announcement','pregnancy reveal','big cousin 2027','promoted to cousin','toddler shirt','family reveal','cousin shirts','baby announcement','cousin gift']),
 dict(id='sister-sweatshirt',ref=SWR,front='bsw_front',back=None,price=2999,title='Big Sister Sweatshirt Toddler, Big Sister 2027, New Big Sister Gift, Sibling Announcement, Pregnancy Reveal, Fall Winter Pullover',
  desc='A cozy keepsake for a new big sister: one full bloom, one little acorn, and the year it all started.\n\nFRONT: "Big Sister, Est. 2027". The back is plain.\n\nGOOD TO KNOW\n• Rabbit Skins toddler fleece crewneck, sizes 2T to 7T.\n• One forest-green ink. The art looks stitched, but it is printed, not embroidered.\n• Printed to order and shipped to you.',
  tags=['big sister sweater','big sister toddler','big sister 2027','new big sister gift','sibling announcement','pregnancy reveal','big sister gift','toddler sweatshirt','matching siblings','baby announcement','promoted big sister','big sis pullover','second baby reveal']),
 dict(id='coach-poster',ref=POSR,poster='coach',title='Coach Thank You Gift, Team Signed Poster, Coach Appreciation Print, End of Season Gift from Team, Any Sport Signature Keepsake',
  desc='"We were listening the whole time." One jersey, the whole team’s names. Lay it on a table at the last practice, hand round a marker, and give your coach something they’ll hang up.\n\nReads: "Thank you, Coach. Signed by the whole team."\n\nGOOD TO KNOW\n'+POS,
  tags=['coach thank you gift','team signed gift','coach appreciation','coach gift from team','end of season gift','soccer coach gift','basketball coach','baseball coach gift','signature poster','youth sports coach','coach keepsake','coach poster','team gift for coach']),
 dict(id='teammate-poster',ref=POSR,poster='team',title='Senior Night Gift, Team Signed Poster, Moving Up Player Gift, Going Away Teammate Print, 8th Grade Sports Gift, Any Sport Keepsake',
  desc='For the player who is moving up, moving on or playing their last season. The whole team signs the jersey, and it goes home with them.\n\nReads: "Always on our team. Wherever you play next. Signed by the whole team."\n\nGOOD TO KNOW\n'+POS,
  tags=['senior night gift','team signed gift','moving up gift','going away gift','8th grade gift','soccer senior gift','teammate gift','signature poster','last season gift','sports keepsake','team farewell gift','player gift','end of season gift']),
]
def desc(d): return d['desc']+'\n\n'+AI
def check():
    ok=True
    for d in D:
        for bad,msg in [(len(d['title'])>140,f"title {len(d['title'])}"),(len(d['tags'])!=13,f"tags {len(d['tags'])}"),(len(set(d['tags']))!=len(d['tags']),'duplicate tag')]+[(len(t)>20,'long tag '+t) for t in d['tags']]:
            if bad: ok=False; print('FIX',d['id'],msg)
    print('checked',len(D),'drafts:','all pass' if ok else 'see above'); return ok
def call(m,p,b=None):
    r=urllib.request.Request(API+p,method=m,data=json.dumps(b).encode() if b else None,headers={'Authorization':'Bearer proxy-injected','Content-Type':'application/json','User-Agent':'shop-drafts'})
    return json.load(urllib.request.urlopen(r,timeout=120))
# (x, y, scale) per print, set from the real mockups on Dec 22. Scale is the width of the whole art canvas, clear edges included.
CHEST,WIDE=(.76,.17,.36),(.5,.47,.98)
PLACE={'ac_front':CHEST,'tm_front':CHEST,'fc_front':CHEST,'gc_front':(.76,.17,.48),'rd_front':(.5,.26,.9),'bs_front':(.68,.23,.48),'bc_front':(.68,.23,.48),'bsw_front':(.5,.40,.9),
 'ac_back':(.5,.41,.98),'tm_back':(.5,.455,.98),'fc_back':WIDE,'gc_back':WIDE,'rd_back':(.5,.46,.98),'bs_back':(.5,.46,1.08),'bc_back':(.5,.46,1.08)}
DARK=('Bay','Sport Grey')  # these shirt colours get the darker-gold art
def areas(d,vs,art,everything=()):
    def ph(pos,n,place):
        f=next(p for p in (f'{art}/{n}.jpg',f'{art}/{n}.png') if os.path.exists(p))  # posters: the 300 dpi JPEG, not the small preview PNG
        img=call('POST','/uploads/images.json',{'file_name':'val1_'+os.path.basename(f),'contents':base64.b64encode(open(f,'rb').read()).decode()})
        return {'position':pos,'images':[dict(zip(('id','x','y','scale','angle'),(img['id'],*place,0)))]}
    if d.get('poster'): groups=[([v['id'] for v in vs if v['title'].strip().startswith(k)],[('front',f"{d['poster']}_{size}",(.5,.5,1))]) for size,k in (('18x24','18'),('24x36','24'))]
    else:
        prints=[(pos,d[pos]) for pos in ('front','back') if d[pos]]; dark=[v['id'] for v in vs if any(c in v['title'] for c in DARK)]
        groups=[(ids,[(pos,n+suf,PLACE[n]) for pos,n in prints]) for ids,suf in (([v['id'] for v in vs if v['id'] not in dark],''),(dark,'_dk')) if ids]
    assert sorted(i for g,_ in groups for i in g)==sorted(v['id'] for v in vs),'variants not matched'
    on={v['id'] for v in vs}; groups[0][0].extend(i for i in everything if i not in on)  # an update must list the switched-off variants too
    return [{'variant_ids':ids,'placeholders':[ph(*p) for p in ps]} for ids,ps in groups]
def create(art,update=False):
    log=os.path.join(HERE,'created.json'); done=json.load(open(log)) if os.path.exists(log) else {}
    for d in D:
        if (d['id'] in done)!=update: continue
        path=f'/shops/{SHOP}/products'; pid=done[d['id']]['printify_id'] if update else d['ref']
        ref=call('GET',f'{path}/{pid}.json'); vs=[v for v in ref['variants'] if v['is_enabled']]
        if update and ref.get('external'): print('skip, already on a sales channel:',d['id']); continue
        price=lambda v:d.get('price') or v['price']
        for v in vs:
            floor=(v['cost']+20)/.70
            if price(v)<floor: raise SystemExit(f"{d['id']}: {v['title']} price {price(v)} is under the 20% floor {floor:.0f}")
        body={'print_areas':areas(d,vs,art,[v['id'] for v in ref['variants']] if update else ())}
        if update: new=call('PUT',f'{path}/{pid}.json',body)
        else: new=call('POST',f'{path}.json',{**body,'title':d['title'],'description':desc(d),'tags':d['tags'],'blueprint_id':ref['blueprint_id'],'print_provider_id':ref['print_provider_id'],
            'variants':[{'id':v['id'],'price':price(v),'is_enabled':True} for v in vs]})
        worst=min((v['price']-v['cost']-.1*v['price']-20)/v['price'] for v in new['variants'] if v['is_enabled'])
        done[d['id']]={'printify_id':new['id'],'title':d['title'],'worst_margin':round(worst,3),'images':[i['src'] for i in new.get('images',[])][:6]}
        json.dump(done,open(log,'w'),indent=1); print(d['id'],new['id'],f'{worst:.1%}')
if __name__=='__main__':
    if not check(): sys.exit(1)
    if sys.argv[1] in ('create','update'): create(sys.argv[2],sys.argv[1]=='update')
