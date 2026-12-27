# Creates or updates the UNPUBLISHED golf wedding guest book draft. Never calls publish.
#   python3 make_draft.py <art.jpg> [names] [date]     (sample text shown in the mockups)
import json,sys,os,base64,urllib.request
SHOP=29591075;API='https://api.printify.com/v1';HERE=os.path.dirname(os.path.abspath(__file__));LOG=HERE+'/draft.json'
def call(m,p,b=None):
    r=urllib.request.Request(API+p,method=m,data=json.dumps(b).encode() if b else None,headers={'Authorization':'Bearer proxy-injected','Content-Type':'application/json','User-Agent':'shop-drafts'})
    try: return json.load(urllib.request.urlopen(r,timeout=180))
    except urllib.error.HTTPError as e: raise SystemExit(f'{e.code} {e.read().decode()[:800]}')
st=json.load(open(LOG)) if os.path.exists(LOG) else {}
names=sys.argv[2] if len(sys.argv)>2 else 'Emma & Jack'; date=sys.argv[3] if len(sys.argv)>3 else 'June 12, 2027'
if 'image' not in st:
    st['image']=call('POST','/uploads/images.json',{'file_name':'golf-guestbook-v1.jpg','contents':base64.b64encode(open(sys.argv[1],'rb').read()).decode()})['id']; json.dump(st,open(LOG,'w'),indent=1)
def text(name,t,font,weight,style,x,y,scale,w,h): return {'name':name,'type':'text/svg','height':h,'width':w,'x':x,'y':y,'scale':scale,'angle':0,'font_family':font,'font_size':200,'font_weight':weight,'font_color':'#204D39','font_style':style,'input_text':t,'text_align':'center'}
VAR={43144:3999,43150:4999}; H={43144:2400,43150:2700}
def area(v):
    off=(2700-H[v])/2; Y=lambda y:(y-off)/H[v]      # design y (1800x2700) to a fraction of this size
    return {'variant_ids':[v],'placeholders':[{'position':'front','images':[{'id':st['image'],'x':.5,'y':.5,'scale':1,'angle':0},
        text('Names',names,'Fraunces',500,'italic',.5,Y(2205),st.get('sn',.74),2400,260),text('Wedding date',date,'Jost',500,'normal',.5,Y(2352),st.get('sd',.40),2400,260)]}]}
TITLE='Golf Wedding Guest Book Alternative, Personalized Golf Course Signing Poster, Fairway Guest Sign In Print, Golfer Couple Wedding Gift'
TAGS=['golf wedding','golf guest book','wedding guest book','guest book poster','golf wedding sign','guest book print','golfer wedding gift','golf couple gift','signature poster','sign in board','country club wedding','golf bridal shower','golf engagement']
DESC='''Skip the book nobody opens again. Your guests sign the fairway, and you hang the whole day on the wall.

One golf hole seen from above, with your names and wedding date underneath. It reads "Sign anywhere in bounds" at the top and "Hole No. 1, par for two" above your names.

HOW IT WORKS
1. Type your names and date. We print them exactly as you type them, so please check the spelling.
2. Lay the print flat on a table at the reception.
3. Guests sign on the fairway. Let the ink dry before you roll or frame it.

GOOD TO KNOW
\u2022 Matte poster, 18 x 24 or 24 x 36 inches. Unframed, and pens are not included.
\u2022 Try your pen on a corner of the back first.
\u2022 The hole is made up. It isn't a real course.
\u2022 Not affiliated with any club or tour.
\u2022 Printed to order. Ships to the United States and its territories.

AI design tools were used in creating this design.'''
assert len(TITLE)<=140 and len(TAGS)==13 and all(len(t)<=20 for t in TAGS)
body={'print_areas':[area(v) for v in VAR],'title':TITLE,'description':DESC,'tags':TAGS,'variants':[{'id':v,'price':p,'is_enabled':True} for v,p in VAR.items()]}
if 'id' in st:
    cur=call('GET',f'/shops/{SHOP}/products/{st["id"]}.json'); assert not cur.get('external'),'already on Etsy'
    rest=[v['id'] for v in cur['variants'] if v['id'] not in VAR]; body['print_areas'][0]['variant_ids']+=rest
    new=call('PUT',f'/shops/{SHOP}/products/{st["id"]}.json',body)
else: new=call('POST',f'/shops/{SHOP}/products.json',{**body,'blueprint_id':282,'print_provider_id':99})
st['id']=new['id'];json.dump(st,open(LOG,'w'),indent=1)
print(new['id'],new.get('external'),[(v['title'],v['cost'],v['price']) for v in new['variants'] if v['is_enabled']])
for a in new['print_areas']:
    for p in a['placeholders']:
        for im in p['images']: print({k:im.get(k) for k in('name','width','height','x','y','scale','input_text','font_family','layerType')})
json.dump(new['images'],open('/tmp/imgs.json','w'))
