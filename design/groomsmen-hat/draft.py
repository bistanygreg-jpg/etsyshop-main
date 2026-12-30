# UNPUBLISHED mockup/cost drafts only. Never publishes.
#   python3 draft.py key bird blueprint provider position area_w "Colour a|Colour b"
import json,sys,os,base64,urllib.request
SHOP=29591075
def call(m,p,b=None):
    r=urllib.request.Request('https://api.printify.com/v1'+p,method=m,data=json.dumps(b).encode() if b else None,headers={'Authorization':'Bearer proxy-injected','Content-Type':'application/json','User-Agent':'shop-drafts'})
    try: return json.load(urllib.request.urlopen(r,timeout=120))
    except urllib.error.HTTPError as e: raise SystemExit(f'{e.code} {e.read().decode()[:600]}')
from PIL import Image
key,bird,bp,pp,pos,aw,cols=sys.argv[1:]
path=f'/tmp/{bird}.png';w,h=Image.open(path).size;scale=round(600*w/h/int(aw),4)
img=call('POST','/uploads/images.json',{'file_name':f'groomsmen-{bird}.png','contents':base64.b64encode(open(path,'rb').read()).decode()})['id']
vs=call('GET',f'/catalog/blueprints/{bp}/print_providers/{pp}/variants.json')['variants']
on=[v['id'] for v in vs if v['options'].get('color') in cols.split('|')];assert on,[v['options'] for v in vs]
r=call('POST',f'/shops/{SHOP}/products.json',{'title':f'Mockup only, do not publish: groomsmen rope hat {bird} {key}','description':'Mockup and cost check only.','blueprint_id':int(bp),'print_provider_id':int(pp),'variants':[{'id':i,'price':5999,'is_enabled':True} for i in on],'print_areas':[{'variant_ids':on,'placeholders':[{'position':pos,'images':[{'id':img,'x':.5,'y':.5,'scale':scale,'angle':0}]}]}]})
json.dump(r,open(f'/tmp/d_{key}.json','w'))
print(key,r['id'],[(v['title'],v['cost']) for v in r['variants'] if v['is_enabled']],len(r['images']),r['images'][0]['src'])
