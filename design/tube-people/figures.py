"""Cartoon custom-face tube people: draws each character as SVG (original art, no real people)."""
K='#241a18'  # ink
def P(d,f='none',s=K,w=3.5,x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def R(x,y,w,h,f,s='none',sw=0,r=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def C(x,y,r,f,s=K,w=2.5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def E(x,y,a,b,f,s='none',w=0,x_=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="{w}" {x_}/>'
def T(x,y,t,size,f,s='none',w=0): return f'<text x="{x}" y="{y}" font-family="Poppins,Inter Display,sans-serif" font-weight="800" font-size="{size}" text-anchor="middle" fill="{f}" stroke="{s}" stroke-width="{w}" paint-order="stroke">{t}</text>'
def dark(h,k=.75):
    h=h.lstrip('#'); return '#'+''.join('%02x'%int(int(h[i:i+2],16)*k) for i in(0,2,4))

# ---------- faces ----------
def face(skin,eye='#5b3a21',brow='#3b2417',lip='#b8433f',lash=False,old=False,beard=None,stubble=None,glasses=None,shades=None,kid=False):
    sh=dark(skin,.86); o=''
    o+=P('M-19 250 L-19 300 Q0 330 19 300 L19 250Z',sh)
    o+=P('M-47 190 C-48 150 -28 138 0 138 C28 138 48 150 47 190 C47 232 24 270 0 270 C-24 270 -47 232 -47 190Z',skin)
    if stubble: o+=f'<path d="M-46 200 C-45 236 -24 269 0 269 C24 269 45 236 46 200 C38 226 24 226 0 224 C-24 226 -38 226 -46 200Z" fill="{stubble}" opacity=".45"/>'
    if beard: o+=P('M-47 192 C-47 240 -26 280 0 280 C26 280 47 240 47 192 C42 218 26 221 0 219 C-26 221 -42 218 -47 192Z',beard,w=3)
    o+=E(-28,219,10,6.5,'#e8605a',x_='opacity=".35"')+E(28,219,10,6.5,'#e8605a',x_='opacity=".35"')
    r=1.15 if kid else 1
    for s in(-1,1):
        o+=E(s*20,194,11.5*r,8.5*r,'#fff',K,2)+C(s*19,195,6*r,eye,K,1.2)+C(s*19,195,2.9*r,'#111','none',0)+C(s*19+2.2,192.5,1.9,'#fff','none',0)
        o+=P(f'M{s*8} 190 Q{s*20} {181 if not kid else 179} {s*32} 191',w=3.4)
        if lash: o+=P(f'M{s*31} 190 L{s*37} 185 M{s*28} 186.5 L{s*33} 181',w=2.6)
        o+=P(f'M{s*9} 177 Q{s*21} 168 {s*34} 177',s=brow,w=4 if lash or kid else 6)
        if old: o+=P(f'M{s*36} 200 L{s*42} 204 M{s*36} 196 L{s*43} 196 M{s*15} 219 Q{s*25} 226 {s*28} 236',s=dark(skin,.68),w=2)
    if old: o+=P('M-16 158 Q0 154 16 158',s=dark(skin,.68),w=2)
    o+=P('M-3 199 Q-8 213 -6 215 Q0 220 7 214',s=dark(skin,.6),w=2.8)
    o+=P('M-23 229 Q0 236 23 229 Q17 254 0 254 Q-17 254 -23 229Z',lip if lash else '#8d2f2c',w=2.8)+P('M-18 232.5 Q0 238 18 232.5 Q13 243 0 243.5 Q-13 243 -18 232.5Z','#fff','none',0)
    if glasses:
        for s in(-1,1): o+=f'<circle cx="{s*20}" cy="195" r="15.5" fill="#fff" fill-opacity=".15" stroke="{glasses}" stroke-width="4"/>'
        o+=P('M-5 193 Q0 189 5 193',s=glasses,w=4)
    if shades:
        o+=P('M-42 181 L42 181 L39 199 Q35 211 21 211 Q7 211 4 196 L-4 196 Q-7 211 -21 211 Q-35 211 -39 199Z',shades,w=3)+P('M-33 187 L-22 203 M10 187 L21 203',s='#fff',w=3,x='opacity=".6"')
    return o

# ---------- hair: (behind, front) ----------
def hair(style,c):
    d=dark(c,.72)
    def strands(xs): return ''.join(P(f'M{a} {b} Q{e} {f} {g} {h}',s=d,w=2.2) for a,b,e,f,g,h in xs)
    cap='M-60 200 C-68 128 -34 108 2 108 C40 108 68 130 60 200 C54 182 50 170 42 164 '
    if style=='short': return '',P('M-54 194 C-62 130 -34 108 4 110 C44 108 62 134 54 194 C48 180 48 170 42 160 C20 164 -8 160 -22 150 C-28 160 -46 164 -54 194Z',c)+strands([(-20,122,4,116,30,128),(-30,134,0,128,38,144)])
    if style=='side': return '',P('M-54 194 C-60 134 -40 106 2 107 C46 106 62 130 54 194 C50 178 47 170 44 162 C30 150 -4 152 -34 164 C-44 168 -50 178 -54 194Z',c)+strands([(-38,150,-6,130,40,144),(-30,132,0,118,34,128)])
    if style=='buzz': return '',P('M-50 186 C-54 136 -30 118 0 118 C30 118 54 136 50 186 C46 166 38 156 0 156 C-38 156 -46 166 -50 186Z',c)
    if style=='bald': return P('M-56 176 C-62 200 -58 224 -46 232 L-40 180Z',c)+P('M56 176 C62 200 58 224 46 232 L40 180Z',c),P('M-20 150 Q-6 143 8 147',s='#fff',w=4,x='opacity=".5"')
    if style=='curly':
        pts=[(-50,196,15),(-54,172,16),(-46,148,18),(-26,130,19),(0,123,20),(26,130,19),(46,148,18),(54,172,16),(50,196,15)]
        return ''.join(C(x,y,r,c,K,3.5) for x,y,r in pts),''.join(C(x,y,r-1.5,c,'none',0) for x,y,r in pts if y<160)+''.join(C(x,y,11,c,d,2) for x,y in[(-28,140),(-10,134),(10,134),(28,140)])
    if style=='afro':
        pts=[(-50,240,17),(-57,214,18),(-58,184,20),(-50,152,22),(-28,128,24),(0,118,25),(28,128,24),(50,152,22),(58,184,20),(57,214,18),(50,240,17)]
        return ''.join(C(x,y,r,c,K,3.5) for x,y,r in pts)+''.join(C(x,y,r-2,c,'none',0) for x,y,r in pts),''.join(C(x,y,12,c,d,2) for x,y in[(-34,148),(-17,140),(0,137),(17,140),(34,148)])
    if style=='bob': return P('M-60 180 C-66 220 -64 250 -58 272 L-26 272 L-26 180Z M60 180 C66 220 64 250 58 272 L26 272 L26 180Z',c),P(cap+'C24 160 6 150 -4 140 C-14 156 -34 160 -44 176 C-50 186 -54 200 -50 236 C-60 230 -62 214 -60 200Z M42 164 C52 182 54 206 50 236 C62 226 62 212 60 200 Z',c)+strands([(-4,140,-10,124,-4,112),(-14,142,-44,150,-52,196),(8,142,44,150,54,190)])
    if style=='bun': return C(0,96,26,c)+P('M-14 88 Q0 78 14 88 M-18 100 Q0 90 18 100',s=d,w=2.2),P('M-52 192 C-60 132 -34 110 0 110 C34 110 60 132 52 192 C46 170 30 154 0 146 C-30 154 -46 170 -52 192Z',c)+strands([(-30,146,-12,126,-4,114),(30,146,12,126,4,114)])
    if style=='pony': return P('M44 130 C76 150 66 250 58 330 C50 350 38 340 40 322 C50 250 40 190 30 150Z',c),P('M-52 192 C-60 132 -34 108 0 108 C34 108 60 132 52 192 C46 170 30 152 6 148 C-24 154 -46 170 -52 192Z',c)+strands([(-30,146,0,124,34,132)])
    if style=='pig': return ''.join(P(f'M{s*46} 176 C{s*66} 190 {s*66} 250 {s*54} 290 C{s*46} 282 {s*40} 240 {s*38} 190Z',c)+C(s*50,192,7,'#e2517c') for s in(-1,1)),P('M-52 190 C-60 132 -34 108 0 108 C34 108 60 132 52 190 C44 168 30 158 0 156 C-30 158 -44 168 -52 190Z',c)+strands([(0,154,0,130,0,110)])
    # long
    return P('M-58 176 C-66 250 -66 330 -58 396 C-46 410 -30 392 -28 360 L-24 180Z M58 176 C66 250 66 330 58 396 C46 410 30 392 28 360 L24 180Z',c)+strands([(-54,230,-56,320,-48,390),(-42,250,-46,320,-38,380),(54,230,56,320,48,390),(42,250,46,320,38,380)]),P(cap+'C24 160 6 150 -10 138 C-18 156 -38 166 -44 186 C-50 206 -48 236 -52 262 C-62 240 -62 220 -60 200Z M42 164 C52 186 48 226 52 262 C62 240 62 220 60 200Z',c)+strands([(-10,138,-14,124,-8,112),(-18,146,-48,156,-54,206),(6,144,44,150,54,200)])

# ---------- shared outfit parts ----------
def body(c): return R(-70,300,140,800,c)
def legs(c,y=650,shoe='#2b2320',gap=None):
    o=R(-70,y,140,460,c)+P(f'M0 {y+50} L0 1058',s=dark(c,.6),w=4)
    if gap: o+=P(f'M0 {y+90} L-9 1058 L9 1058Z',gap,dark(c,.6),2.5)
    return o+P('M-70 1050 L-4 1050 Q-4 1034 -30 1032 L-70 1032Z',shoe)+P('M70 1050 L4 1050 Q4 1034 30 1032 L70 1032Z',shoe)+R(-70,1048,140,60,shoe)
def belt(y,c='#2b2320',b='#d9a93c'): return R(-70,y,140,26,c,K,3)+R(-15,y-4,30,34,'none',b,6,3)
def buttons(ys,c): return ''.join(C(0,y,5,c,K,2) for y in ys)
def suit(j,shirt='#fff',tie=None,bow=None,flower=None,pants=None):
    o=body(j)+P('M-26 300 L0 450 L26 300Z',shirt)
    if tie: o+=P('M-9 318 L9 318 L6 334 L14 420 L0 440 L-14 420 L-6 334Z',tie)
    o+=P('M-28 298 L-46 350 L-32 362 L0 456 L-14 380Z',dark(j,.82))+P('M28 298 L46 350 L32 362 L0 456 L14 380Z',dark(j,.82))
    if bow: o+=P('M0 320 L-24 308 L-24 334Z M0 320 L24 308 L24 334Z',bow)+C(0,320,6,bow)
    o+=P('M0 456 L0 640',s=dark(j,.55),w=3)+C(8,490,5,'#222')+C(8,535,5,'#222')
    if flower: o+=''.join(C(42+a,384+b,7,flower,K,2) for a,b in[(-7,-4),(7,-4),(0,8)])+C(42,385,4,'#f2c14e',K,1.5)+P('M42 398 L40 414',s='#3f7d4e',w=4)
    return o+legs(pants or dark(j,.9),650,'#1b1615')
def gown(c='#fffdf8',trim='#d8cdb9',sash=None,bouquet=True):
    o=body(c)+P('M-70 300 L-44 300 Q-30 352 0 340 Q30 352 44 300 L70 300 L70 294 L-70 294Z','#fff',trim,3)
    for y in range(380,560,26): o+=P(f'M-66 {y} Q0 {y+20} 66 {y}',s=trim,w=2)
    o+=R(-70,560,140,24,sash or trim,K,3)
    for x in(-44,-18,14,42): o+=P(f'M{x} 590 Q{x*1.2} 820 {x*1.35} 1080',s=trim,w=3)
    for y in(930,985): o+=P(f'M-70 {y} q11 20 23 0 q11 20 23 0 q12 20 24 0 q11 20 23 0 q12 20 24 0 q11 20 23 0',s=trim,w=3)
    if bouquet: o+=''.join(P(f'M0 500 L{x} 560',s='#3f7d4e',w=5) for x in(-8,0,8))+''.join(C(x,y,13,f) for x,y,f in[(-26,482,'#e9798f'),(0,470,'#fff'),(26,482,'#e9798f'),(-14,502,'#f4b7a2'),(14,502,'#e9798f')])+''.join(C(x,y,4,'#f2c14e','none',0) for x,y in[(-26,482),(0,470),(26,482)])
    return o
def veil(): return P('M-60 150 C-68 300 -70 420 -64 560 L-44 540 C-50 400 -48 260 -44 160Z','#ffffff','#cfc5b4',3,'opacity=".92"')+P('M60 150 C68 300 70 420 64 560 L44 540 C50 400 48 260 44 160Z','#ffffff','#cfc5b4',3,'opacity=".92"')
def tiara(c='#e5b93f'): return P('M-42 142 L-36 116 L-20 130 L0 104 L20 130 L36 116 L42 142 Q0 128 -42 142Z',c)+C(0,120,4.5,'#e2517c')
def flowercrown(): return ''.join(C(x,y,9.5,f,K,2.5)+C(x,y,3,'#f2c14e','none',0) for x,y,f in[(-44,152,'#e9798f'),(-28,139,'#fff'),(-10,132,'#f4b7a2'),(10,132,'#e9798f'),(28,139,'#fff'),(44,152,'#f4b7a2')])
def cap(c,l=None,back=False): return P('M-52 160 C-56 112 -30 98 0 98 C30 98 56 112 52 160 Q0 142 -52 160Z',c)+P('M-54 160 Q0 138 54 160 Q60 172 50 174 Q0 156 -50 174 Q-60 172 -54 160Z',dark(c,.8))+C(0,98,5,c)+(T(0,140,l,26,'#fff') if l else '')
def tee(c,print_=''): return body(c)+P('M-30 298 Q0 334 30 298',s=dark(c,.6),w=6)+print_
def heart(x,y,k,c): return P(f'M{x} {y+16*k} C{x-30*k} {y-6*k} {x-14*k} {y-24*k} {x} {y-8*k} C{x+14*k} {y-24*k} {x+30*k} {y-6*k} {x} {y+16*k}Z',c,w=3)
def hawaii(c,fl,lf):
    o=body(c)
    for x,y,k in[(-40,350,1),(36,400,1),(-30,460,1.1),(40,520,1),(-38,580,1),(20,620,.9)]:
        o+=P(f'M{x} {y+6} q{26*k} 4 {30*k} 24 q-{24*k} 2 -{30*k} -24Z',lf,w=2)+''.join(E(x,y-10*k,6*k,11*k,fl,K,2,f'transform="rotate({a} {x} {y})"') for a in(0,72,144,216,288))+C(x,y,5*k,'#f2c14e',K,1.5)
    return o+P('M-24 298 L0 352 L24 298Z','#f0c4a0' if 0 else '#fff')+P('M-26 298 L-44 330 L-4 356Z',dark(c,.9))+P('M26 298 L44 330 L4 356Z',dark(c,.9))+P('M0 356 L0 650',s=dark(c,.6),w=3)
def shorts(c,skin,shoe,y=650):
    return R(-70,y,140,460,skin)+P(f'M-70 {y} L70 {y} L70 {y+150} L6 {y+150} L0 {y+60} L-6 {y+150} L-70 {y+150}Z',c)+P(f'M0 {y+150} L0 1040',s=dark(skin,.6),w=4)+P('M-70 1050 L-4 1050 Q-4 1034 -30 1030 L-70 1030Z',shoe)+P('M70 1050 L4 1050 Q4 1034 30 1030 L70 1030Z',shoe)+R(-70,1048,140,60,shoe)
def jersey(c,t,n): return body(c)+P('M-30 298 L0 340 L30 298',s=t,w=9)+R(-70,600,140,12,t)+R(-70,620,140,12,t)+T(0,490,n,98,t,K,7)
def split(a,b): # left half a, right half b
    return f'<g clip-path="url(#L)">{a}</g><g clip-path="url(#Rr)">{b}</g>'+P('M0 296 L0 1080',s='#fff',w=5)+P('M0 296 L0 1080',s='#c9a24a',w=2.5,x='stroke-dasharray="9 8"')

# ---------- whole figure ----------
def arm(side,c,up,cuff=None,hand=None):
    s=side; h=hand or c
    if up=='up': a,b,e,f,g,k=110,350,150,300,168,196
    elif up=='tall': a,b,e,f,g,k=112,346,120,250,108,176
    elif up=='wave': a,b,e,f,g,k=116,392,140,300,206,262
    elif up=='low': a,b,e,f,g,k=116,338,150,392,196,440
    else: a,b,e,f,g,k=112,352,166,350,206,312
    d=f'M{s*52} 352 Q{s*a} {b} {s*e} {f} T{s*g} {k}'
    import math
    d=f'M{s*50} 354 C{s*a} {b} {s*(e-10)} {f+34} {s*g} {k}'
    ang=math.atan2(k-(f+34),g-(e-10)); o=''
    for i,t in enumerate((-.75,-.38,0,.38,.75)):
        L=[50,60,64,58,48][i]; x1=g+L*math.cos(ang+t); y1=k+L*math.sin(ang+t); mx=g+L*.55*math.cos(ang+t*1.5); my=k+L*.55*math.sin(ang+t*1.5)
        for col,w in((K,14),(h,8)): o+=f'<path d="M{s*g} {k} Q{s*mx:.0f} {my:.0f} {s*x1:.0f} {y1:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="butt"/>'
    o+=f'<path d="{d}" fill="none" stroke="{K}" stroke-width="47"/><path d="{d}" fill="none" stroke="{c}" stroke-width="40"/><path d="{d}" fill="none" stroke="#fff" stroke-width="7" opacity=".28" transform="translate(0,-9)"/>'
    o+=C(s*g,k,22,cuff or c,K,3.5)
    return o
def ribbons(c):
    o=''
    for i,(x,dx,h) in enumerate([(-46,-34,62),(-28,-6,84),(-8,-22,96),(12,20,98),(30,4,80),(46,36,60)]):
        o+=P(f'M{x-8} 82 Q{x+dx*.2-8} {82-h*.6} {x+dx-7} {82-h} L{x+dx+7} {82-h+5} Q{x+dx*.2+9} {82-h*.55} {x+8} 82Z',c if i%2 else dark(c,.9),w=3)
    return o
def figure(f):
    top=f.get('top','#ffffff'); hb,hf=f['hair'] if isinstance(f['hair'],tuple) else hair(*f['hair'].split())
    tube='M-66 1090 L-66 104 Q-66 74 -36 74 L36 74 Q66 74 66 104 L66 1090Z'
    ac=f['arm']; ups=f.get('pose',('up','wave'))
    o='<defs><clipPath id="t"><path d="%s"/></clipPath><clipPath id="L"><rect x="-80" y="0" width="80" height="1200"/></clipPath><clipPath id="Rr"><rect x="0" y="0" width="80" height="1200"/></clipPath><linearGradient id="g"><stop offset="0" stop-color="#000" stop-opacity=".30"/><stop offset=".22" stop-color="#000" stop-opacity=".03"/><stop offset=".36" stop-color="#fff" stop-opacity=".20"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".30"/></linearGradient></defs>'%tube
    o+=arm(-1,ac if isinstance(ac,str) else ac[0],ups[0],f.get('cuff'),f.get('hand'))+arm(1,ac if isinstance(ac,str) else ac[1],ups[1],f.get('cuff'),f.get('hand'))
    o+=ribbons(top)+f'<g clip-path="url(#t)">{R(-70,60,140,1040,top)}{f["outfit"]}{f.get("behind","")}{hb}{f["face"]}{hf}{f.get("hat","")}{f.get("over","")}'
    o+=''.join(P(f'M{x} {y} q{q} 8 {2*q} 0',s='#000',w=2,x='opacity=".16"') for x,y,q in[(-66,470,18),(34,560,16),(-66,760,20),(30,870,18),(-60,940,16)])
    o+=R(-70,60,140,1040,'url(#g)')+'</g>'+P(tube,w=5)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-300 -40 600 1140" width="600" height="1140">{o}</svg>'
