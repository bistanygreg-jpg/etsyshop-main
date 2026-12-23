# Builds the fillable Shoebox Parade Float Kit PDFs. Usage: python3 build.py <outdir>
# Output PDFs are SELLABLE FILES: write them outside the repo, never commit them.
import json,subprocess,sys,os
from reportlab.pdfgen import canvas
from PIL import Image
from reportlab.lib.colors import Color
out=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__))
js=r"""
const {chromium}=require('playwright');
(async()=>{const [file,size,dir]=process.argv.slice(2);const b=await chromium.launch();
const W=size==='a4'?8.27:8.5,H=size==='a4'?11.69:11;
const p=await b.newPage({viewport:{width:Math.round(W*96),height:Math.round(H*96)},deviceScaleFactor:300/96});
const res=[];
for(let pg=1;pg<=13;pg++){await p.goto('file://'+file+'?size='+size+'&page='+pg,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 const f=await p.$$eval('.f',els=>els.map(e=>{const r=e.getBoundingClientRect();return {name:e.dataset.name,x:r.left,y:r.top,w:r.width,h:r.height,fs:+e.dataset.fs,bold:+e.dataset.bold,ml:+e.dataset.ml,val:e.dataset.val,light:+(e.dataset.light||0),align:+e.dataset.align}}));
 await p.screenshot({path:dir+'/'+size+'-'+pg+'.png',clip:{x:0,y:0,width:W*96,height:H*96}});res.push(f);}
console.log(JSON.stringify(res));await b.close();})();
"""
open(os.path.join(out,'_r.js'),'w').write(js)
for size,(W,H) in {'letter':(8.5,11),'a4':(8.27,11.69)}.items():
    fields=json.loads(subprocess.run(['node',os.path.join(out,'_r.js'),os.path.join(here,'kit.html'),size,out],capture_output=True,text=True,check=True).stdout)
    pdf=os.path.join(out,f'Shoebox-Parade-Float-Kit-{"US-Letter" if size=="letter" else "A4"}.pdf')
    c=canvas.Canvas(pdf,pagesize=(W*72,H*72)); c.setTitle("Shoebox Parade Float Kit | Milestone & Meaning"); c.setAuthor('Milestone & Meaning')
    for i,fl in enumerate(fields):
        jpg=os.path.join(out,f'{size}-{i+1}.jpg')  # JPEG keeps each PDF under Etsy's 20 MB file limit
        Image.open(os.path.join(out,f'{size}-{i+1}.png')).convert('RGB').save(jpg,quality=90,subsampling=0,dpi=(300,300))
        c.drawImage(jpg,0,0,W*72,H*72)
        for f in fl:
            x=f['x']*.75; w=f['w']*.75; h=f['h']*.75; y=H*72-f['y']*.75-h
            flags='multiline' if f['ml'] else ''
            c.acroForm.textfield(name=f'p{i+1}_{f["name"]}',x=x,y=y,width=w,height=h,value=f['val'],fontName='Helvetica-Bold' if f['bold'] else 'Helvetica',fontSize=f['fs'] if not f['ml'] else 0,
              borderWidth=0,fillColor=Color(1,1,1,alpha=0),textColor=Color(.984,.965,.925) if f.get('light') else Color(.2,.12,.33),forceBorder=False,fieldFlags=flags,
              maxlen=0 if f['ml'] else 200,annotationFlags='print')
        c.showPage()
    c.save()
    from pypdf import PdfReader,PdfWriter
    from pypdf.generic import NameObject,NumberObject,BooleanObject,DictionaryObject
    al={f'p{i+1}_{f["name"]}' for i,fl in enumerate(fields) for f in fl if f['align']}
    r=PdfReader(pdf); wr=PdfWriter(); wr.append(r)
    for pg in wr.pages:
        for a in pg.get('/Annots',[]) or []:
            o=a.get_object()
            if o.get('/T') in al: o[NameObject('/Q')]=NumberObject(1)
    # reportlab writes one /Font entry per font, so list both fonts in one dictionary
    fonts=DictionaryObject({NameObject(k):wr._add_object(DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject(v),NameObject('/Encoding'):NameObject('/WinAnsiEncoding')})) for k,v in {'/Helv':'/Helvetica','/HeBo':'/Helvetica-Bold'}.items()})
    wr._root_object['/AcroForm'].get_object()[NameObject('/DR')]=DictionaryObject({NameObject('/Font'):fonts})
    wr._root_object['/AcroForm'][NameObject('/NeedAppearances')]=BooleanObject(True)
    wr.add_metadata({'/Title':"Shoebox Parade Float Kit | Milestone & Meaning",'/Author':'Milestone & Meaning'})
    wr.write(pdf); print(pdf, os.path.getsize(pdf)//1024,'KB')
