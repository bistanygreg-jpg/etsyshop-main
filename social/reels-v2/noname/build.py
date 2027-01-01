# noname: Big Sister toddler sweatshirt with a name (listing 4653312975, $29.99, front print only). Reel, Jan 1. 10.2 s.
# A baby-name list on the fridge: every name gets crossed out, hers is already on the sweatshirt, and her crayon vote is "Evelyn 2".
# Writes video.tpl.html; render with nts/render_all.sh (IDS=noname). Sweatshirts are the listing's own Printify front renders,
# cut out ("Evelyn" is the listing's example name). Everything else is drawn; no AI scene, no people.
import os
H=os.path.dirname(os.path.abspath(__file__)); D=10200
FG='#204D39'; CR='#FBF6EC'; GO='#FFD27A'; INK='#2b2118'; PK='#D8477E'
NAMES=[('Hazel',250,300),('Theo',375,270),('June',500,270),('Hazel, again?',625,590)]
def squig(y,w):
    n=7; st=w/n; return f'M-340 {y-24}'+''.join(f' L{-340+st*(i+.5):.0f} {y-24+(20 if i%2 else -24)} L{-340+st*(i+1):.0f} {y-24+(-10 if i%2 else 12)}' for i in range(n))
names=''.join(f'<text x="-335" y="{y}" font-family="Caveat" font-weight="700" font-size="118" fill="{INK}">{t}</text><path id="x{i}" pathLength="100" d="{squig(y,w)}" stroke="#4a5568" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="100 200"/>' for i,(t,y,w) in enumerate(NAMES))
rules=''.join(f'<path d="M-400 {y+18}H400" stroke="#b9d3e0" stroke-width="4"/>' for _,y,_ in NAMES)+'<path d="M-400 830H400" stroke="#b9d3e0" stroke-width="4"/>'
petal='<path d="M0 0C-44 -26 -42 -74 -14 -78L0 -64L14 -78C42 -74 44 -26 0 0Z"/>'
flower=f'<g fill="#F3A6C4" stroke="{PK}" stroke-width="5">'+''.join(f'<g transform="rotate({r})">{petal}</g>' for r in(0,90,180,270))+f'</g><circle r="15" fill="{GO}"/>'
acorn=f'<path d="M0 -46V-66" stroke="#6f4620" stroke-width="10" stroke-linecap="round"/><path d="M-40 -4Q-38 50 0 72Q38 50 40 -4Z" fill="#E0B25A"/><path d="M-50 2Q-52 -46 0 -48Q52 -46 50 2Q0 16 -50 2Z" fill="#8a5a2b"/>'
def stick(body,tip,lead): # tip at 0,0, leaning right
    return f'<g transform="rotate(32)"><path d="M0 0L-26 -70H26Z" fill="{lead}"/><path d="M-26 -70L-11 -32H11L26 -70Z" fill="{tip}"/><rect x="-26" y="-330" width="52" height="262" fill="{body}"/><rect x="-8" y="-330" width="16" height="262" fill="#fff" opacity=".28"/><rect x="-26" y="-372" width="52" height="46" rx="12" fill="{"#E58F9F" if lead==INK else body}"/></g>'
mags=''.join(f'<g transform="translate({x} {y})"><g class="jig" style="animation-delay:-{d}ms"><text text-anchor="middle" y="48" font-family="Figtree" font-weight="800" font-size="140" fill="{c}" stroke="#fff" stroke-width="10" paint-order="stroke" stroke-linejoin="round">{t}</text></g></g>' for t,x,y,c,d in[('N',200,1490,'#D9574A',0),('A',345,1470,'#2f7fb5',300),('M',510,1496,'#E0A030',700),('E',665,1472,'#3f9b63',450),('?',800,1490,PK,900)])
scene=f'''<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CFE8DF"/><stop offset="1" stop-color="#A9D0C4"/></linearGradient><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#1d3b30" flood-opacity=".32"/></filter></defs>
<rect width="1080" height="1920" fill="url(#g)"/><path id="shine" d="M-200 0H-60L-460 1920H-600Z" fill="#fff" opacity=".28"/><path d="M0 1735H1080" stroke="#7fae9f" stroke-width="12"/><rect x="990" y="620" width="46" height="700" rx="23" fill="#f4f7f5" stroke="#8db5a8" stroke-width="6"/>
{mags}
<g transform="translate(500 510)"><g id="paper"><g filter="url(#sh)"><path d="M-420 0H420V870L360 890L300 872L240 890L180 872L120 890L60 872L0 890L-60 872L-120 890L-180 872L-240 890L-300 872L-360 890L-420 870Z" fill="#FFFDF6"/></g>
<text text-anchor="middle" x="0" y="118" font-family="Fraunces" font-weight="800" font-size="76" fill="{FG}">Baby names</text>{rules}{names}
<g id="vote"><text x="-330" y="800" font-family="Gochi Hand" font-size="190" fill="{PK}">Evelyn 2</text></g>
<g transform="translate(-350 10)"><g class="jig">{flower}</g></g><g transform="translate(350 4)"><g class="jig" style="animation-delay:-350ms">{acorn}</g></g>
<g id="pen">{stick('#F2B33D','#F0D9B0',INK)}</g><g id="cray">{stick(PK,'#B8336A',PK)}</g></g></g></svg>'''
bits=''.join(f'<svg class="a leaf" style="left:{x}px;top:0;animation-duration:2550ms;animation-delay:-{d}ms" width="{s}" height="{s}" viewBox="-85 -85 170 170">{flower}</svg>' for x,d,s in[(14,200,74),(90,1500,50),(950,900,56),(1000,2100,60),(30,1250,54)])
page=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,700&family=Figtree:wght@600;800&family=Caveat:wght@700&family=Gochi+Hand&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css"><style>
.a{{position:absolute}}
.h{{position:absolute;left:30px;right:30px;font-family:Fraunces;font-weight:800;color:{FG};text-align:center;line-height:1.06}}
.lt{{color:{CR}}} .h em{{color:#8D1B1B}} .lt.h em{{color:{GO}}}
.wg{{display:inline-block;animation:wig 510ms ease-in-out infinite alternate}} @keyframes wig{{from{{transform:rotate(-1.4deg)}}to{{transform:rotate(1.4deg) scale(1.04)}}}}
.jig{{animation:jig 510ms ease-in-out infinite alternate}} @keyframes jig{{from{{transform:rotate(-7deg)}}to{{transform:rotate(7deg)}}}}
#shop{{inset:0;background:radial-gradient(circle at 50% 46%,#4d8a6c,#204D39 80%)}}
.ph img{{width:100%;display:block;filter:drop-shadow(0 22px 20px rgba(10,30,20,.4))}} .leaf{{animation:fall linear infinite}}
</style></head><body data-duration="{D}">
{scene}
<div class="a" id="shop">{bits}
 <div class="a ph" id="front" style="left:40px;top:540px;width:1000px;transform-origin:49% 61%"><img src="../assets/bsn-natural-cut.png"></div>
 <div class="a" id="trio" style="inset:0">
  <div class="a ph" style="left:10px;top:400px;width:540px;animation:drift 2550ms infinite ease-in-out"><img src="../assets/bsn-pink-cut.png"></div>
  <div class="a ph" style="left:530px;top:400px;width:540px;animation:drift 2040ms infinite ease-in-out reverse"><img src="../assets/bsn-heather-cut.png"></div>
  <div class="a ph" style="left:225px;top:725px;width:630px;animation:drift 1700ms infinite ease-in-out"><img src="../assets/bsn-natural-cut.png"></div></div>
 <div class="h lt" id="h2" style="top:262px;font-size:96px">Hers is already<br><em class="wg">on the sweatshirt.</em></div>
 <div class="h lt" id="h4" style="top:244px;font-size:74px">Big Sister, with her name</div>
 <div class="a" id="end" style="left:0;top:1365px;width:1080px;text-align:center"><div style="font:800 50px Figtree;color:{CR};margin-bottom:22px">2T to 7T · front print · $29.99</div><span class="cta" style="background:{GO};color:{INK};font-size:49px">Find MilestoneAndMeaning on Etsy</span></div>
</div>
<div class="h" id="h1" style="top:244px;font-size:98px">The baby still<br><em class="wg">has no name.</em></div>
<div class="h" id="h3" style="top:244px;font-size:98px">Big sister<br><em class="wg">has a suggestion.</em></div>
<div class="chip" style="background:{GO};color:{INK}">big sister announcement</div>
<div id="caps"></div>
<script>
const D={D},$=s=>document.querySelector(s);
const an=(e,k)=>e.animate(k.map(([t,o,ez])=>({{offset:t/D,easing:ez||'linear',...o}})),{{duration:D,fill:'both'}});
const op=v=>({{opacity:v}}),io='ease-in-out',tf=s=>({{transform:s}});
const vis=(s,a,b)=>an($(s),[[0,op(0)],[a,op(0)],[a+90,op(1)],[b-90,op(1)],[b,op(0)],[D,op(0)]]);
// four names crossed out, one each ~0.7 s; the list resets behind the sweatshirts at 8.9 s and the first strike starts again for the loop
const S=[[0,520,250,300],[760,1240,375,270],[1480,1960,500,270],[2200,2900,625,590]],off=v=>({{strokeDashoffset:v}}),at=(x,y,r=0)=>tf(`translate(${{x}}px,${{y}}px) rotate(${{r}}deg)`);
S.forEach(([a,b],i)=>an($('#x'+i),i?[[0,off(101)],[a,off(101)],[b,off(0)],[8900,off(0)],[8901,off(101)],[D,off(101)]]:[[0,off(75)],[b,off(0)],[8900,off(0)],[8901,off(101)],[9900,off(101)],[D,off(75)]]));
const pk=[];S.forEach(([a,b,y,w],i)=>{{const n=8,f=i?0:.25;for(let j=0;j<=n;j++){{const q=f+(1-f)*j/n;pk.push([a+(b-a)*j/n,at(-340+w*q,y-24+(j%2?18:-22),j%2?4:-4)])}}}});
an($('#pen'),[...pk,[3150,at(330,760,10)],[5900,at(330,760,10)],[6000,at(330,760,10),'ease-in'],[6350,at(800,500,40)],[8900,at(800,500,40)],[9600,at(-250,330,0),io],[9900,at(-340,226,-4)],[D,at(-265,226,-4)]]);
// her vote, in crayon
const cl=v=>({{clipPath:`inset(-40px ${{v}}% -60px -10px)`}});
an($('#vote'),[[0,cl(101)],[6450,cl(101)],[7500,cl(-2)],[8900,cl(-2)],[8901,cl(101)],[D,cl(101)]]);
const ck=[];for(let j=0;j<=14;j++)ck.push([6450+75*j,at(-330+46*j,j%2?690:800,j%2?6:-6)]);
an($('#cray'),[[0,at(700,1500)],[6050,at(700,1500),'ease-out'],...ck,[7750,at(430,760,14),io],[8300,at(400,800,4)],[8900,at(700,1500)],[D,at(700,1500)]]);
const ro=(d,y=0)=>tf(`translateY(${{y}}px) rotate(${{d}}deg)`);
an($('#paper'),[...Array(21)].map((_,i)=>[i*510,ro(i%2?1.1:-1.1,i%2?5:0),io]));
an($('#shine'),[[0,tf('translateX(0)')],[D,tf('translateX(1900px)')]]);
const c=(r,x,v)=>({{clipPath:`circle(${{r}}px at ${{x}}px ${{v}}px)`}});
an($('#shop'),[[0,c(0,690,1130)],[3120,c(0,690,1130),'ease-in'],[3480,c(1600,690,1130)],[5720,c(1600,500,1250),'ease-out'],[6080,c(0,500,1250)],[7950,c(0,500,1250),'ease-in'],[8280,c(1600,500,1250)],[9640,c(1600,500,800),'ease-out'],[9980,c(0,500,800)],[D,c(0,500,800)]]);
const z=(s,v,r)=>tf(`translateY(${{v}}px) scale(${{s}}) rotate(${{r}}deg)`);
an($('#front'),[[0,z(.8,200,-3)],[3120,z(.75,220,-4),'ease-out'],[3600,z(.99,0,1),io],[4050,z(1.03,0,-.8),io],[4500,z(1.95,-160,-.8),io],[5100,z(2.04,-154,.9),io],[6080,z(1.98,-160,-.9)],[D,z(1,0,0)]]);
const cut=(s,a,b)=>an($(s),[[0,op(a)],[7000,op(a)],[7001,op(b)],[D,op(b)]]);cut('#front',1,0);cut('#trio',0,1);
an($('#h1'),[[0,op(1)],[3200,op(1)],[3300,op(0)],[9800,op(0)],[9900,op(1)],[D,op(1)]]);
vis('#h2',3350,4300);vis('#h3',5950,8050);vis('#h4',8150,9800);vis('#end',8150,9800);
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${{z-a}}ms ${{a}}ms both"><span>${{t}}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
