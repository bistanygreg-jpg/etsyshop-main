# Golf wedding guest book print. python3 build.py [names date]  -> guestbook.html (1800x2700 SVG, content inside the 3:4 centre
# so one artwork serves 18x24 and 24x36). With names given, draws sample text; without, leaves it out for Printify text layers.
import math,random,sys
from shapely.geometry import Point
from shapely.ops import unary_union
random.seed(18)
W,H=1800,2700
INK='#204D39';GOLD='#B08D3E';PAPER='#FBF6EC';ROUGH='#C3CFAE';FAIR='#E3E8D0';GREEN='#A5BB88';SAND='#F4E6C6';WATER='#C5D6D5'
def bez(p,n=90):
    out=[]
    for a,b,c,d in p:
        for i in range(n):
            t=i/n;u=1-t
            out.append(tuple(u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t**3*d[k] for k in(0,1)))
    return out
# tee bottom left, sweeping right, back left, up to the green top right
C=bez([((470,1830),(560,1560),(1290,1640),(1270,1340)),((1270,1340),(1250,1080),(560,1190),(600,880)),((600,880),(630,660),(900,650),(1200,650))])
C=[(x,y+18) for x,y in C];N=len(C)
def width(i,base,amp): 
    t=i/N; return base+amp*math.sin(t*9.5)+ (-90*max(0,1-t*9)) 
def shape(base,amp,close):  # union of circles along the hole, with the inside corners rounded off
    u=unary_union([Point(x,y).buffer(max(60,width(i,base,amp)),64) for i,(x,y) in enumerate(C) if i%3==0])
    return u.buffer(close,64).buffer(-close,64)
def dpath(g): return 'M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in g.simplify(.4).exterior.coords)+'Z'
def organic(cx,cy,rx,ry,seed,rot=0,k=9,j=.13):
    r=random.Random(seed);P=[]
    for i in range(k):
        a=2*math.pi*i/k;m=1+r.uniform(-j,j);P.append((cx+rx*m*math.cos(a),cy+ry*m*math.sin(a)))
    d=f'M{(P[-1][0]+P[0][0])/2:.0f},{(P[-1][1]+P[0][1])/2:.0f}'
    for i in range(k):
        a,b=P[i],P[(i+1)%k]; d+=f'Q{a[0]:.0f},{a[1]:.0f} {(a[0]+b[0])/2:.0f},{(a[1]+b[1])/2:.0f}'
    return d+'Z',f'rotate({rot} {cx} {cy})'
def org(cx,cy,rx,ry,seed,fill,rot=0,stroke=INK,sw=4,**k):
    d,t=organic(cx,cy,rx,ry,seed,rot,**k); return f'<path d="{d}" transform="{t}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def tree(x,y,r,s):
    rr=random.Random(s);n=11;P=''
    pts=[(x+r*math.cos(2*math.pi*i/n+s),y+r*math.sin(2*math.pi*i/n+s)) for i in range(n)]
    d=f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'+''.join(f'A{r*.33:.1f},{r*.33:.1f} 0 0 1 {pts[(i+1)%n][0]:.1f},{pts[(i+1)%n][1]:.1f}' for i in range(n))+'Z'
    f=rr.choice(['#2F6148','#3C7055','#527F5F','#204D39'])
    P=f'<path d="{d}" transform="translate(7 10)" fill="#16382A" opacity=".22"/><path d="{d}" fill="{f}"/>'
    for i in range(6):
        a=rr.uniform(3.3,5.2);q=rr.uniform(.2,.75)*r
        P+=f'<path d="M{x+q*math.cos(a)-r*.13:.1f},{y+q*math.sin(a):.1f}q{r*.13:.1f},{-r*.16:.1f} {r*.26:.1f},0" fill="none" stroke="#DCE5C4" stroke-width="{max(2.2,r*.05):.1f}" stroke-linecap="round" opacity=".38"/>'
    return P
R=280;F=205
ROUGHG=shape(R,14,70);FAIRG=shape(F,16,55)
trees=[]
def ok(x,y,r): return all(math.hypot(x-a,y-b)>(r+c)*.8 for a,b,c in trees)
tries=0
while len(trees)<185 and tries<60000:
    tries+=1;x=random.uniform(170,1630);y=random.uniform(500,2010);r=random.choice([24,30,36,44,52])
    dd=ROUGHG.exterior.distance(Point(x,y))*(-1 if ROUGHG.contains(Point(x,y)) else 1)
    if -8<dd<150 and ok(x,y,r) and not(y>1930 and 500<x<1300): trees.append((x,y,r))
trees.sort(key=lambda t:t[1])
gx,gy=1235,673
S=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
f'<defs><clipPath id="f"><path d="{dpath(FAIRG)}"/></clipPath></defs>',
f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
f'<rect x="85" y="235" width="1630" height="2230" fill="none" stroke="{INK}" stroke-width="5"/><rect x="101" y="251" width="1598" height="2198" fill="none" stroke="{GOLD}" stroke-width="2.5"/>',
f'<path d="{dpath(ROUGHG)}" fill="{ROUGH}" stroke="{INK}" stroke-width="6"/><path d="{dpath(FAIRG)}" fill="{FAIR}" stroke="#8FA57A" stroke-width="4"/>']
S.append('<g clip-path="url(#f)" stroke="#D6DEBF" stroke-width="46" opacity=".55">'+''.join(f'<path d="M{x},400L{x-900},2200"/>' for x in range(300,2900,92))+'</g>')
S.append(org(gx,gy,150,112,4,GREEN,-8,sw=4,j=.07)); S.append(org(gx,gy,122,88,4,'#B4C899',-8,stroke='none',sw=0,j=.07))
for a in [(1010,560,52,30,2,-20),(1300,835,46,27,3,25),(1085,790,46,27,7,-10),(820,1255,64,34,5,-12),(1395,1500,38,66,8,8),(470,760,34,58,9,14)]: S.append(org(a[0],a[1],a[2],a[3],a[4],SAND,a[5],sw=3.5))
S+= [tree(x,y,r,int(x*7+y)) for x,y,r in trees]
# tee box, flag, cup, two balls
S.append(f'<g transform="rotate(20 455 1890)"><rect x="385" y="1850" width="140" height="80" rx="14" fill="{GREEN}" stroke="{INK}" stroke-width="4"/><circle cx="430" cy="1872" r="8" fill="{GOLD}"/><circle cx="480" cy="1872" r="8" fill="{GOLD}"/></g>')
S.append(f'<ellipse cx="{gx}" cy="{gy+6}" rx="15" ry="9" fill="{INK}"/><path d="M{gx},{gy+6}V{gy-190}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M{gx+3},{gy-190}q55,-6 118,34q-62,16 -118,46z" fill="{GOLD}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
for bx in(gx+42,gx+67): S.append(f'<circle cx="{bx}" cy="{gy+30}" r="13" fill="#fff" stroke="{INK}" stroke-width="3.5"/>')
T=lambda y,s,t,ls,f=INK,fam="Barlow Condensed",w=600,st='normal':S.append(f'<text x="{W/2+ls/2}" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="{w}" font-style="{st}" font-size="{s}" letter-spacing="{ls}" fill="{f}">{t}</text>')
T(336,52,'SIGN ANYWHERE IN BOUNDS',15)
T(2090,40,'HOLE No. 1 &#160;&#183;&#160; PAR FOR TWO',11,GOLD)
if len(sys.argv)>2:
    T(2255,150,sys.argv[1],0,INK,'Fraunces',500,'italic'); T(2365,50,sys.argv[2],6,INK,'Jost',500)
S.append('</svg>')
open('guestbook.html','w').write('<meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600&family=Fraunces:ital,wght@1,500&family=Jost:wght@500&display=swap" rel="stylesheet"><style>body{margin:0}svg{display:block}</style>'+''.join(S))
