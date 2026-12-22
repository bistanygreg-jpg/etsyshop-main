# Builds the fillable team printables. Usage: python3 build.py <outdir>
# Output PDFs are SELLABLE FILES: write them outside the repo, never commit them.
# Vector pages from Chromium, plus real PDF fields. Widgets that share a name become one field, so typing once fills every copy.
import json,subprocess,sys,os
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color,HexColor
from pypdf import PdfReader,PdfWriter
from pypdf.generic import *
out=os.path.abspath(sys.argv[1]); here=os.path.dirname(os.path.abspath(__file__)); os.makedirs(out,exist_ok=True)
JS=r"""
const {chromium}=require('playwright');(async()=>{const [file,doc,size,pdf]=process.argv.slice(2);const b=await chromium.launch();
const W=size==='a4'?8.27:8.5,H=size==='a4'?11.69:11;const p=await b.newPage({viewport:{width:Math.ceil(W*96),height:Math.ceil(H*96)}});
await p.goto('file://'+file+'?doc='+doc+'&size='+size,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const r=await p.$$eval('.page',ps=>ps.map(pg=>{const o=pg.getBoundingClientRect();
 const bad=[...pg.querySelectorAll('.pad,.card')].filter(e=>e.scrollHeight>e.clientHeight+2).map(e=>e.className+' '+(e.scrollHeight-e.clientHeight));
 return {bad,f:[...pg.querySelectorAll('.f')].map(e=>{const q=e.getBoundingClientRect();return {...e.dataset,x:q.left-o.left,y:q.top-o.top,w:q.width,h:q.height}})}}));
await p.pdf({path:pdf,width:W+'in',height:H+'in',printBackground:true,preferCSSPageSize:true});console.log(JSON.stringify(r));await b.close()})();
"""
js=os.path.join(out,'_r.js'); open(js,'w').write(JS)
NAMES={'soccer':('Soccer-Skill-Awards-Ages-5-8','Soccer Skill Awards, Ages 5 to 8','#1F3A5F','#B0782A'),'basketball':('Basketball-Skill-Awards-Ages-5-8','Basketball Skill Awards, Ages 5 to 8','#5A2A1A','#B5561F'),'manager':('Team-Manager-Starter-Kit','Team Manager Starter Kit','#204D39','#B0782A')}
for doc,(fn,title,ink,acc) in NAMES.items():
  for size,(W,H) in {'letter':(8.5,11),'a4':(8.27,11.69)}.items():
    bg=os.path.join(out,f'_bg-{doc}-{size}.pdf')
    res=json.loads(subprocess.run(['node',js,os.path.join(here,'kit.html'),doc,size,bg],capture_output=True,text=True,check=True).stdout)
    buf=BytesIO(); c=canvas.Canvas(buf,pagesize=(W*72,H*72)); tips={}
    for i,pg in enumerate(res):
      if pg['bad']: print('OVERFLOW',doc,size,i+1,pg['bad'])
      for j,f in enumerate(pg['f']):
        x,w,h=f['x']*.75,f['w']*.75,f['h']*.75; y=H*72-f['y']*.75-h; clear=Color(1,1,1,alpha=0); n=f['name']; tmp=f'{n}@@{i}_{j}'
        if f.get('t')=='check':
          c.acroForm.checkbox(name=tmp,x=x,y=y,size=w,buttonStyle='check',borderWidth=0,fillColor=clear,textColor=HexColor(acc),borderColor=None,forceBorder=False)
        else:
          fs=int(f.get('fs',12)); fs=min(fs,max(7,int(h*.72)))
          font='Times-BoldItalic' if f.get('serif') else 'Helvetica-Bold' if f.get('bold') else 'Helvetica'
          c.acroForm.textfield(name=tmp,x=x+1,y=y+1,width=w-2,height=h-1.5,value='',fontName=font,fontSize=fs if not f.get('ml') else 11,borderWidth=0,fillColor=clear,
            textColor=HexColor(acc if f.get('ac') else ink),forceBorder=False,fieldFlags='multiline' if f.get('ml') else '',maxlen=600 if f.get('ml') else 90,tooltip=f.get('tip') or n,annotationFlags='print')
          tips[tmp]=int(f.get('al',0))
      c.showPage()
    c.save()
    w=PdfWriter(); w.append(PdfReader(BytesIO(buf.getvalue()))); bgr=PdfReader(bg)
    assert len(bgr.pages)==len(res)==len(w.pages),(doc,size,len(bgr.pages),len(res))
    groups={}
    for p,b in zip(w.pages,bgr.pages):
      p.merge_page(b,over=False)
      for a in p.get('/Annots',[]):
        o=a.get_object(); t=o['/T']
        if tips.get(t): o[NameObject('/Q')]=NumberObject(tips[t])
        groups.setdefault(t.split('@@')[0],[]).append(a)
    top=ArrayObject()
    for n,ws in groups.items():
      if len(ws)==1:
        ws[0].get_object()[NameObject('/T')]=TextStringObject(n); top.append(ws[0]); continue
      f0=ws[0].get_object(); par=DictionaryObject({NameObject('/T'):TextStringObject(n),NameObject('/FT'):f0['/FT'],NameObject('/Kids'):ArrayObject(ws)})
      for k in ('/Ff','/V','/MaxLen','/DA'):
        if k in f0: par[NameObject(k)]=f0[k]
      ref=w._add_object(par); top.append(ref)
      for a in ws:
        o=a.get_object()
        for k in ('/T','/FT','/Ff','/V','/MaxLen'): o.pop(k,None)
        o[NameObject('/Parent')]=ref
    af=w._root_object['/AcroForm'].get_object(); af[NameObject('/Fields')]=top; fonts=DictionaryObject()
    for k,b in (('Helv','Helvetica'),('HeBo','Helvetica-Bold'),('TiBI','Times-BoldItalic'),('ZaDb','ZapfDingbats')):
      d=DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject('/'+b)})
      if k!='ZaDb': d[NameObject('/Encoding')]=NameObject('/WinAnsiEncoding')
      fonts[NameObject('/'+k)]=w._add_object(d)
    af[NameObject('/DR')]=DictionaryObject({NameObject('/Font'):fonts}); af[NameObject('/NeedAppearances')]=BooleanObject(True)
    w.add_metadata({'/Title':f'{title} | Milestone & Meaning','/Author':'Milestone & Meaning'})
    w.compress_identical_objects()
    for p in w.pages: p.compress_content_streams()
    path=os.path.join(out,f'{fn}-{"US-Letter" if size=="letter" else "A4"}.pdf'); w.write(path)
    print(path,len(w.pages),'pages',len(groups),'fields',os.path.getsize(path)//1024,'KB')
for t in os.listdir(out):
  if t.startswith('_bg-') or t=='_r.js': os.remove(os.path.join(out,t))
