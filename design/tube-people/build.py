import json,os,subprocess,sys,numpy as np
from PIL import Image
from ideas import IDEAS
from figures import figure
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get('WORK','/tmp/tube'); os.makedirs(W,exist_ok=True)
OUT=os.path.join(H,'mockups'); os.makedirs(OUT,exist_ok=True)
n=0; jobs=[]
for k,*_,figs in IDEAS:
    for i,f in enumerate(figs):
        open(f'{W}/{k}-{i}.html','w').write('<style>*{margin:0}</style>'+figure(f)); jobs.append([f'{W}/{k}-{i}.html',f'{W}/{k}-{i}.png',600,1140,1])
def shoot(j):
    json.dump(j,open(f'{W}/jobs.json','w'))
    subprocess.run(['node','-e','''const {chromium}=require("playwright"),fs=require("fs");(async()=>{const b=await chromium.launch();const js=JSON.parse(fs.readFileSync(process.argv[1]));
    await Promise.all([0,1,2,3].map(async w=>{for(let i=w;i<js.length;i+=4){const [h,o,W,H,t]=js[i];const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:t?2:1.5});await p.goto("file://"+h);await p.screenshot({path:o,omitBackground:!!t});await p.close()}}));await b.close()})()''',f'{W}/jobs.json'],check=True)
shoot(jobs)
# bend each tube so it looks like it is blowing in the air
for j,(_,o,*_r) in enumerate(jobs):
    a=np.array(Image.open(o).convert('RGBA')); h=a.shape[0]; out=np.zeros_like(a); s=1 if j%2 else -1
    for y in range(h):
        t=1-y/h; d=int(s*(46*np.sin(t*np.pi*1.55)*t**.6))
        out[y]=np.roll(a[y],d,axis=0)
    Image.fromarray(out).save(o)
CSS='''*{margin:0;box-sizing:border-box}body{font-family:Poppins,Inter Display,sans-serif;overflow:hidden}.c{position:relative;width:1080px;height:1350px;background:var(--b);overflow:hidden}
.c:before{content:"";position:absolute;left:-10%;right:-10%;bottom:-160px;height:330px;border-radius:50%;background:var(--a);opacity:.22}
h2{position:absolute;top:44px;left:0;right:0;text-align:center;color:var(--a);font-size:60px;font-weight:700;line-height:1.1}p{position:absolute;top:116px;left:0;right:0;text-align:center;color:#3a3230;font-size:29px}
.f{position:absolute;bottom:92px}.f img{display:block;width:100%}.w{position:absolute;bottom:-4.2%;left:50%;transform:translateX(-50%);width:27%}
.s{position:absolute;bottom:14px;left:0;right:0;text-align:center;color:#3a3230;font-size:20px}'''
BL='<svg class="w" viewBox="0 0 160 70"><rect x="6" y="4" width="148" height="50" rx="16" fill="#2b2f38" stroke="#241a18" stroke-width="5"/><circle cx="48" cy="29" r="15" fill="#4a505e" stroke="#15171c" stroke-width="4"/><path d="M92 20h44M92 30h44M92 40h44" stroke="#15171c" stroke-width="4"/><path d="M24 54v12M136 54v12" stroke="#241a18" stroke-width="9"/></svg>'
def card(k,t,sub,bg,ac,figs):
    n=len(figs); fx=''
    if n==2: pos=[(30,575),(475,575)]
    else: pos=[(-115,570),(133,570),(382,570),(630,570)]
    if k=='whole-family': pos=[(-75,560),(595,560),(190,370),(520,370)]
    for i,(x,w) in enumerate(pos): fx+=f'<div class="f" style="left:{x}px;width:{w}px"><img src="{W}/{k}-{i}.png">{BL}</div>'
    return f'<div class="c" style="--b:{bg};--a:{ac}"><h2>{t}</h2><p>{sub}</p>{fx}<div class="s">Cartoon mock-up. Sample faces, not real people.</div></div>'
j=[]; cards=[]
for it in IDEAS:
    c=card(*it); cards.append(c); open(f'{W}/{it[0]}-card.html','w').write(f'<meta charset=utf8><style>{CSS}</style>{c}'); j.append([f'{W}/{it[0]}-card.html',f'{W}/{it[0]}-card.png',1080,1350,0])
cell=''.join(f'<div style="width:540px;height:675px;overflow:hidden;border-radius:18px"><div style="transform:scale(.5);transform-origin:0 0">{c}</div></div>' for c in cards)
open(f'{W}/all.html','w').write(f'<meta charset=utf8><style>{CSS} .g{{display:flex;flex-wrap:wrap;justify-content:center;gap:24px;padding:24px;width:2280px;background:#fbf6ec}}</style><div class="g">{cell}</div>')
j.append([f'{W}/all.html',f'{W}/all.png',2280,2121,0]); shoot(j)
for it in IDEAS: Image.open(f'{W}/{it[0]}-card.png').convert('RGB').save(f'{OUT}/{it[0]}.jpg',quality=90)
Image.open(f'{W}/all.png').convert('RGB').save(f'{OUT}/all-ideas.jpg',quality=88)
