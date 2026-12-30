# soup19: relatable kitchen joke for the Soup Season Society tee. 9.6 s, one drawn kitchen, loops.
# Soup "for two" fills 19 bowls on every surface; the tee rises out of the pot. Tees are real Printify renders cut out; the rest is drawn SVG.
# Writes video.tpl.html; render with nts/render_all.sh (IDS=soup19).
import os,random
H=os.path.dirname(os.path.abspath(__file__)); D=9600; random.seed(5)
POP,CTA,BACK=3050,6500,8800   # tee rises, end card, everything goes back in the pot
C=['#F3ECDD','#F2B84B','#8FBFB0','#E79A7D']
spots=[(150,1452),(935,1452)]+[(x,1000) for x in(120,290,790,960)]+[(x,790) for x in(120,290,460,620,790,960)]+[(265,1452),(830,1452),(150,1376),(935,1376),(265,1376),(830,1376),(540,1000)]
assert len(spots)==19
def bowl(i,x,y):
    c=C[i%4]; sc=['#C8452F','#E0A030','#7FA04C'][i%3]
    return f'<g class="bw" data-i="{i}" data-x="{x}" data-y="{y}"><ellipse cx="0" cy="-58" rx="62" ry="15" fill="{c}"/><ellipse cx="0" cy="-57" rx="52" ry="10" fill="{sc}"/><path d="M-62 -58 Q-56 0 -24 0 H24 Q56 0 62 -58 Q0 -34 -62 -58Z" fill="{c}"/><path d="M-58 -40 Q0 -16 58 -40" fill="none" stroke="rgba(0,0,0,.16)" stroke-width="6"/></g>'
shelf=''.join(bowl(i,x,y) for i,(x,y) in enumerate(spots) if y<=1000)   # behind the tee
bowls=''.join(bowl(i,x,y) for i,(x,y) in enumerate(spots) if y>1000)
tiles=''.join(f'<path d="M0 {y}H1080" stroke="#2a626a" stroke-width="4"/>' for y in range(1060,1460,80))+''.join(f'<path d="M{x} 1060V1460" stroke="#2a626a" stroke-width="4"/>' for x in range(30,1080,120))
steam=''.join(f'<path class="stm" d="M{x} 1150 q-34 -50 0 -100 q34 -50 0 -100" stroke="#fff" stroke-width="20" stroke-linecap="round" fill="none" style="animation-delay:-{d}ms"/>' for x,d in[(400,0),(500,800),(600,400),(690,1100)])
def veg(k):
    return {'carrot':'<svg width="90" height="90" viewBox="-45 -45 90 90"><circle r="38" fill="#EE8434"/><circle r="26" fill="#F6A55C"/><path d="M0 -20V20M-18 -10L18 10M-18 10L18 -10" stroke="#EE8434" stroke-width="5"/></svg>','pea':'<svg width="50" height="50" viewBox="-25 -25 50 50"><circle r="22" fill="#8DBB4E"/><circle cx="-7" cy="-7" r="6" fill="#c0de8c"/></svg>','noodle':'<svg width="110" height="70" viewBox="0 0 110 70"><path d="M10 50 Q28 0 48 36 T100 20" fill="none" stroke="#F7E2A6" stroke-width="16" stroke-linecap="round"/></svg>'}[k]
vegs=''.join(f'<div class="a vg" data-i="{i}" data-x="{x}" data-y="{y}" style="left:0;top:0">{veg(k)}</div>' for i,(k,x,y) in enumerate([('carrot',40,470),('pea',960,420),('noodle',910,760),('carrot',930,1010),('pea',70,800),('noodle',30,1040),('pea',180,360),('carrot',850,330)]))
roll=''.join(f'<b>{n}</b>' for n in range(2,20))
page=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,700&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css"><style>
body{{background:#1F4E55}} .a{{position:absolute}}
.h{{position:absolute;left:0;right:0;text-align:center;font-family:Fraunces;font-weight:800;color:#FBF6EC;line-height:1.05;text-shadow:0 4px 16px rgba(0,0,0,.35)}} em{{color:#FFD27A}}
#n{{display:inline-block;height:150px;width:190px;overflow:hidden;vertical-align:bottom;color:#FFD27A;font:800 150px/150px Figtree;letter-spacing:-5px}} #n b{{display:block;height:150px;font-weight:800}}
svg *{{transform-box:view-box}}
.stm{{opacity:0;animation:sm 1600ms linear infinite}} @keyframes sm{{0%{{opacity:0;transform:translateY(70px)}}40%{{opacity:.42}}100%{{opacity:0;transform:translateY(-190px)}}}}
.fl{{animation:fk 300ms ease-in-out infinite alternate;transform-box:fill-box!important;transform-origin:50% 100%}} @keyframes fk{{from{{transform:scaleY(.7)}}to{{transform:scaleY(1.25)}}}}
.ph img{{width:100%;display:block;filter:drop-shadow(0 26px 26px rgba(0,0,0,.42))}}
</style></head><body data-duration="{D}">
<svg class="a kit" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0">
<rect y="1060" width="1080" height="400" fill="#245961"/>{tiles}
<g fill="#C89B62"><rect x="40" y="790" width="1000" height="24" rx="6"/><rect x="40" y="1000" width="1000" height="24" rx="6"/></g><g fill="#a57b47"><rect x="100" y="814" width="18" height="46"/><rect x="962" y="814" width="18" height="46"/><rect x="100" y="1024" width="18" height="46"/><rect x="962" y="1024" width="18" height="46"/></g>
<rect y="1452" width="1080" height="468" fill="#E8D8BC"/><rect y="1452" width="1080" height="26" fill="#C9B48F"/>
<rect x="250" y="1500" width="580" height="420" rx="20" fill="#2b2f33"/><rect x="300" y="1590" width="480" height="260" rx="16" fill="#41474c"/></svg>
<svg class="a kit" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0">
<g id="ladle"><path d="M640 1190 L760 850" stroke="#cfd6d8" stroke-width="22" stroke-linecap="round"/><circle cx="766" cy="838" r="22" fill="#cfd6d8"/></g>
{shelf}<g class="pot"><ellipse cx="540" cy="1190" rx="238" ry="42" fill="#8f2c1c"/><ellipse cx="540" cy="1196" rx="214" ry="32" fill="#E58A34"/><circle class="bub" cx="440" cy="1194" r="15" fill="#F6B25E"/><circle class="bub" cx="560" cy="1204" r="19" fill="#F6B25E"/><circle class="bub" cx="650" cy="1192" r="13" fill="#F6B25E"/></g></svg>
<div class="a ph" id="tee" style="left:80px;top:345px;width:920px;transform-origin:50% 100%"><img src="../assets/ss-ivory-back-cut.png"></div>
<svg class="a kit" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0">
<g class="pot"><path d="M302 1190 Q540 1274 778 1190 V1390 Q778 1452 716 1452 H364 Q302 1452 302 1390Z" fill="#C8452F"/><path d="M302 1190 Q540 1274 778 1190" fill="none" stroke="#E46A50" stroke-width="16"/><path d="M302 1260 H250 V1310 H302M778 1260 H830 V1310 H778" fill="none" stroke="#a5341f" stroke-width="26" stroke-linejoin="round"/><path d="M350 1270 V1385" stroke="#E98A74" stroke-width="18" stroke-linecap="round"/></g>
<g>{''.join(f'<path class="fl" style="animation-delay:-{i*97}ms" d="M{330+i*52} 1500 q-22 -26 0 -52 q22 26 0 52Z" fill="{["#5AB0F0","#FFB43A"][i%2]}"/>' for i in range(9))}</g>
{bowls}{steam}</svg>
{vegs}
<div class="a" id="hd" style="inset:0"><div class="h" style="top:262px;font-size:128px">Soup for two.</div><div class="h" style="top:420px;font-size:92px;line-height:150px">Bowls so far: <span id="n"><i id="r" style="display:block;font-style:normal">{roll}</i></span></div></div>
<div class="a" id="end" style="inset:0"><div class="h" style="top:252px;font-size:104px">Soup Season <em>Society</em></div>
 <div class="a ph" style="left:470px;top:470px;width:580px;animation:drift 2400ms infinite ease-in-out reverse"><img src="../assets/ss-bay-front-cut.png"></div>
 <div class="a ph" style="left:30px;top:520px;width:660px;animation:drift 1920ms infinite ease-in-out"><img src="../assets/ss-butter-back-cut.png"></div>
 <div class="a" style="left:0;right:0;top:1262px;text-align:center;font:800 52px Figtree;color:#fff">front + back print · from $28.99</div>
 <div class="a" style="left:0;right:0;top:1362px;text-align:center"><span class="cta" style="background:#FFD27A;color:#1c2f39;font-size:49px">Find MilestoneAndMeaning on Etsy</span></div></div>
<div class="chip" style="background:#FFD27A;color:#1c2f39;z-index:6">soup season shirt</div>
<div id="caps"></div>
<script>
const D={D},POP={POP},CTA={CTA},BACK={BACK},$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const an=(e,k)=>e.animate(k.map(([t,o,ez])=>({{offset:Math.min(1,t/D),easing:ez||'linear',...o}})),{{duration:D,fill:'both'}});
const tr=(s,o)=>o===undefined?{{transform:s}}:{{transform:s,opacity:o}},io='ease-in-out';
// kitchen: gentle push, slides down for the end card, comes back for the loop
$$('.kit').forEach(e=>{{e.style.transformOrigin='50% 75%';an(e,[[0,tr('translateY(0) scale(1)'),io],[POP,tr('translateY(0) scale(1.035)'),io],[CTA-100,tr('translateY(0) scale(1)'),'ease-in'],[CTA+300,tr('translateY(900px) scale(1)')],[BACK-250,tr('translateY(900px) scale(1)'),'ease-out'],[BACK+100,tr('translateY(0) scale(1)')],[D,tr('translateY(0) scale(1)')]])}});
// pot rattles, bulges before the pop
const pk=[];for(let t=0,i=0;t<D;t+=150,i++){{const b=t>POP-500&&t<POP+100;pk.push([t,tr(`rotate(${{(i%2?1:-1)*(b?2.2:.7)}}deg) scale(${{b&&i%2?1.03:1}},${{b&&i%2?.97:1}})`),io])}}pk.push([D,tr('rotate(-.7deg) scale(1,1)')]);
$$('.pot').forEach(e=>{{e.style.transformOrigin='540px 1452px';an(e,pk)}});
$('#ladle').style.transformOrigin='640px 1190px';an($('#ladle'),[...Array(17)].map((_,i)=>[i*D/16,tr(`translateX(${{i%2?-150:0}}px) rotate(${{i%2?-14:6}}deg)`),io]));
$$('.bub').forEach((e,i)=>{{e.style.transformOrigin=e.getAttribute('cx')+'px '+e.getAttribute('cy')+'px';an(e,[...Array(25)].map((_,j)=>[j*D/24,tr(`scale(${{(j+i)%2?1.25:.3}})`),io]))}});
// bowls: 2 are out at the start, 17 more fly out of the pot, all go back at the end
const at=i=>i<2?0:260+(i-2)*(POP-560)/16;
$$('.bw').forEach(e=>{{const i=+e.dataset.i;const x=+e.dataset.x,y=+e.dataset.y,P=tr('translate(540px,1230px) scale(.3)',0),mid=(a)=>tr(`translate(${{(540+x)/2}}px,${{Math.min(y,1150)-(a||190)}}px) rotate(${{x<540?-25:25}}deg) scale(.9)`,1),S=(dy=0,sx=1,sy=1)=>tr(`translate(${{x}}px,${{y+dy}}px) rotate(0deg) scale(${{sx}},${{sy}})`,1);
 const k=[],a=at(i);if(i<2)k.push([0,S()]);else k.push([0,P],[a,P],[a+30,tr('translate(540px,1180px) rotate(0deg) scale(.45)',1),'ease-out'],[a+190,mid(),'ease-in'],[a+350,S()]);
 const l=i<2?0:a+350;for(let t=l+60;t<BACK+60;t+=240)k.push([t,S(i%2?-5:0),io],[t+120,S(i%2?0:-5),io]);
 if(i<2)k.push([D,S()]);else{{const b=BACK+130+(18-i)*16;while(k.at(-1)[0]>=b)k.pop();k.push([b,S(),'ease-out'],[b+130,mid(60),'ease-in'],[b+290,tr('translate(540px,1180px) rotate(0deg) scale(.45)',1)],[b+310,P],[D,P])}}
 an(e,k)}});
// counter
const N=j=>tr(`translateY(${{-150*j}}px)`),nk=[[0,N(0)]];for(let i=2;i<19;i++){{const a=at(i)+230;nk.push([a,N(i-2),'ease-out'],[a+90,N(i-1)])}}nk.push([BACK+150,N(17),io],[D-60,N(0)],[D,N(0)]);an($('#r'),nk);
an($('#hd'),[[0,tr('scale(1)',1),io],[700,tr('scale(1.03)',1),io],[1400,tr('scale(1)',1),io],[2300,tr('scale(1.03)',1),io],[POP,tr('scale(1)',1)],[POP+160,tr('translateY(-60px) scale(.9)',0)],[BACK+60,tr('translateY(-60px) scale(.9)',0),'ease-out'],[BACK+260,tr('scale(1.04)',1)],[D,tr('scale(1)',1)]]);
// tee
const T=(y,s,r,o=1)=>tr(`translateY(${{y}}px) scale(${{s}}) rotate(${{r}}deg)`,o);
an($('#tee'),[[0,T(130,.3,0,0)],[POP-1,T(130,.3,0,0)],[POP,T(130,.3,0),'cubic-bezier(.2,.9,.4,1)'],[POP+420,T(-20,1.06,-2),io],[POP+650,T(0,1,1.4),io],[4350,T(120,1.24,-.8),io],[5250,T(40,1.27,.8),io],[6000,T(-10,1.2,-.6),io],[CTA-330,T(0,1,1),'ease-in'],[CTA-60,T(130,.3,0)],[CTA-50,T(130,.3,0,0)],[D,T(130,.3,0,0)]]);
an($('#end'),[[0,tr('translateY(-1500px)',0)],[CTA,tr('translateY(-1500px)',1),'cubic-bezier(.2,.9,.3,1)'],[CTA+420,tr('translateY(14px)',1),io],[CTA+560,tr('translateY(0)',1)],[BACK-200,tr('translateY(0)',1),'ease-in'],[BACK+130,tr('translateY(-1500px)',1)],[BACK+140,tr('translateY(-1500px)',0)],[D,tr('translateY(-1500px)',0)]]);
// vegetables pop out with the tee and float
$$('.vg').forEach((e,i)=>{{const x=+e.dataset.x,y=+e.dataset.y,Z=tr('translate(500px,1160px) scale(.2) rotate(0deg)',0),k=[[0,Z],[POP+40,Z],[POP+70,tr('translate(500px,1130px) scale(.4) rotate(0deg)',1),'ease-out'],[POP+560,tr(`translate(${{x}}px,${{y}}px) scale(1) rotate(200deg)`,1),io]];
 let t=POP+560,j=0;for(;t<CTA-500;t+=420,j++)k.push([t+420,tr(`translate(${{x}}px,${{y+(j%2?0:(i%2?34:-34))}}px) scale(1) rotate(${{200+(j+1)*40*(i%2?1:-1)}}deg)`,1),io]);k.push([CTA+150,tr(`translate(${{x}}px,1900px) scale(1) rotate(500deg)`,1)],[CTA+170,tr(`translate(${{x}}px,1900px)`,0)],[D,Z]);an(e,k)}});
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="z-index:9;animation:show ${{z-a}}ms ${{a}}ms both"><span>${{t.replace('nineteen','19')}}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
