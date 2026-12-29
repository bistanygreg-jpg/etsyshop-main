"""Rebuild the wedding couple example to the maker's 5.5 ft template: tube 70 x 6.3 in (11:1),
print on the tube only, arms and arm streamers in ONE solid colour, white streamers on the head."""
import numpy as np, subprocess, sys, json
from PIL import Image, ImageFilter
SRC,OUT=sys.argv[1],sys.argv[2]; T='/tmp/tube'
src=np.asarray(Image.open(SRC).convert('RGB')).astype(float)
W,H=290,3190                                   # 11 : 1
B=[(132,296,444),(200,284,440),(250,275,430),(300,262,422),(350,250,410),(400,245,402),(450,246,401),(500,249,399),(550,253,403),(600,256,408),(650,259,415),(750,266,421),(850,272,427),(950,276,431),(1050,279,434),(1190,281,438)]
G=[(128,617,754),(200,621,766),(250,630,778),(300,645,792),(350,655,803),(400,662,815),(450,668,821),(500,672,819),(550,674,813),(600,672,810),(650,668,806),(750,657,799),(850,648,789),(950,640,779),(1050,632,771),(1196,626,766)]
# vertical map: (source y, output y). A source that runs backwards mirrors the plain lace so flowers keep their shape.
VB=[(132,170),(330,560),(520,930),(815,1570),(1185,2360),(828,3125),(798,3190)]
VG=[(128,165),(330,560),(560,1080),(700,1500),(1095,2930),(1186,3165),(1194,3190)]
def tube(edge,vm,top):
    ys=np.interp(np.arange(H),[b for a,b in vm],[a for a,b in vm]); e=np.array(edge,float)
    L=np.interp(ys,e[:,0],e[:,1])+3; R=np.interp(ys,e[:,0],e[:,2])-4
    u=(np.arange(W)+.5)/W; X=L[:,None]+(R-L)[:,None]*u[None]; Y=np.repeat(ys[:,None],W,1)
    x0=np.floor(X).astype(int); y0=np.floor(Y).astype(int); fx=(X-x0)[...,None]; fy=(Y-y0)[...,None]
    im=src[y0,x0]*(1-fx)*(1-fy)+src[y0,x0+1]*fx*(1-fy)+src[y0+1,x0]*(1-fx)*fy+src[y0+1,x0+1]*fx*fy
    hd=vm[0][1]; im[:hd]=246                    # plain white band above the printed head
    k=np.clip((np.arange(H)-hd+3)/6,0,1)[:,None,None]; im=im*k+246*(1-k)
    sh=1-.42*np.abs(2*u-1)**2.6; sh+=.10*np.exp(-((u-.33)/.10)**2)
    r=np.random.RandomState(4); wr=np.interp(np.arange(H),np.linspace(0,H,46),r.uniform(-.045,.045,46))
    im=np.clip(im*sh[None,:,None]*(1+wr[:,None,None]),0,255).astype('uint8')
    a=np.full((H,W),255,'uint8')
    for y in range(26):                          # rounded shoulders at the top
        d=int(26-np.sqrt(26**2-(26-y)**2)); a[y,:d]=0; a[y,W-d:]=0 if d else 255
    return np.dstack([im,a])
PAD=200
def bend(t,s,amp=95):
    out=np.zeros((H,W+2*PAD,4),'uint8')
    dx=lambda y:s*amp*np.sin((1-y/H)*np.pi*1.45)*(1-y/H)**.5
    for y in range(H): d=PAD+int(dx(y)); out[y,d:d+W]=t[y]
    im=Image.fromarray(out); return im,dx
K=1/2
def arm(x,y,s,up,c,hl,ed):
    import math; L=640; a=math.radians(up); ex,ey=x+s*L*math.cos(a),y-L*math.sin(a); mx,my=x+s*L*.55*math.cos(a-.28),y-L*.5*math.sin(a-.28)
    o=''
    for i,t in enumerate((-.62,-.32,-.05,.24,.52)):
        l=[120,150,165,150,125][i]; b=a+t; x1,y1=ex+s*l*math.cos(b),ey-l*math.sin(b); qx,qy=ex+s*l*.6*math.cos(b+t*.8),ey-l*.6*math.sin(b+t*.8)
        for w,col in((25,ed),(20,c)): o+=f'<path d="M{ex:.0f} {ey:.0f} Q{qx:.0f} {qy:.0f} {x1:.0f} {y1:.0f}" stroke="{col}" stroke-width="{w}" fill="none"/>'
    d=f'M{x} {y} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}'
    return o+f'<path d="{d}" stroke="{ed}" stroke-width="108" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{c}" stroke-width="102" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{hl}" stroke-width="30" fill="none" stroke-linecap="round" transform="translate({-s*6},-20)" opacity=".55" filter="url(#b)"/>'
def head(x,y):
    o=''
    for i,(a,dx,h) in enumerate([(-100,-120,190),(-62,-40,265),(-22,-70,300),(18,50,310),(58,10,260),(98,115,200)]):
        o+=f'<path d="M{x+a-17} {y+20} Q{x+a+dx*.1-17:.0f} {y-h*.6:.0f} {x+a+dx-14} {y-h} L{x+a+dx+16} {y-h+8} Q{x+a+dx*.1+20:.0f} {y-h*.5:.0f} {x+a+17} {y+20}Z" fill="{"#fbfaf8" if i%2 else "#e9e6e1"}" stroke="#cfcac2" stroke-width="4"/>'
    return o
def blower(x,y): # x centre, y top. Plain black, no brand mark
    return f'<g transform="translate({x},{y})"><ellipse cx="0" cy="262" rx="240" ry="26" fill="#000" opacity=".28" filter="url(#b)"/><path d="M-178 70 L178 70 Q196 170 158 258 L-158 258 Q-196 170 -178 70Z" fill="#26272b"/><path d="M-178 70 L178 70 Q196 170 158 258 L-158 258 Q-196 170 -178 70Z" fill="url(#m)"/><rect x="-164" y="16" width="328" height="60" rx="8" fill="#3a3b40"/><rect x="-182" y="-6" width="364" height="28" rx="12" fill="#47484e"/></g>'
figs=[('b',tube(B,VB,0),1,'#fbfaf6','#ffffff','#cfcac2',(56,40)),('g',tube(G,VG,0),-1,'#1e1d21','#8a8892','#0c0b0d',(40,56))]
CW,CH=3200,4000; TOP=440; cx=[990,2210]; beh=''; mid=''; 
for i,(n,t,s,c,hl,ed,ang) in enumerate(figs):
    im,dx=bend(t,s); im.save(f'{T}/acc-{n}.png'); x=cx[i]; ya=640 if i==0 else 650
    sx=x+dx(ya); beh+=arm(sx-W*.36,TOP+ya,-1,ang[0],c,hl,ed)+arm(sx+W*.36,TOP+ya,1,ang[1],c,hl,ed)
    beh+=head(x+dx(0),TOP); mid+=f'<image href="acc-{n}.png" x="{x-W/2-PAD}" y="{TOP}" width="{W+2*PAD}" height="{H}"/>'+blower(x+dx(H),TOP+H-14)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="VB" width="PW" height="PH"><defs><filter id="b"><feGaussianBlur stdDeviation="12"/></filter>
<linearGradient id="bg" x2="0" y2="1"><stop offset="0" stop-color="#e9dfd3"/><stop offset=".80" stop-color="#dccfc0"/><stop offset=".86" stop-color="#cdbeac"/><stop offset="1" stop-color="#d8cab9"/></linearGradient>
<pattern id="m" width="26" height="34" patternUnits="userSpaceOnUse"><path d="M13 5 L22 17 L13 29 L4 17Z" fill="#0b0b0d"/></pattern></defs><rect width="{CW}" height="{CH}" fill="url(#bg)"/>{beh}{mid}</svg>'''
jobs=[]
for name,vb,pw,ph in(('full',f'0 0 {CW} {CH}',1600,2000),('close','370 100 2460 2460',1600,1600)):
    open(f'{T}/acc-{name}.html','w').write('<style>*{margin:0}svg{display:block}</style>'+svg.replace('VB',vb,1).replace('PW',str(pw)).replace('PH',str(ph))); jobs.append([f'{T}/acc-{name}.html',f'{OUT}-{name}.jpg',pw,ph])
subprocess.run(['node','-e','const {chromium}=require("playwright");(async()=>{const b=await chromium.launch();for(const [h,o,w,g] of JSON.parse(process.argv[1])){const p=await b.newPage({viewport:{width:w,height:g}});await p.goto("file://"+h);await p.screenshot({path:o,quality:93,type:"jpeg"})}await b.close()})()',json.dumps(jobs)],check=True)
