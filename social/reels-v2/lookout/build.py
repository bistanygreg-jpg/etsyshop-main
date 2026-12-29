# lookout: Big Brother acorn crest toddler tee (Reach rec, Dec 28). 9.2 s. A toddler's view through paper-tube binoculars scans the
# living room for the baby; the tee's front print answers (rebuilt Dec 29: front print only, plain back, $19.99); the bundle in the crib turns out to be a watermelon; binoculars come back up to loop.
# Writes video.tpl.html; render with nts/render_all.sh (IDS=lookout). Tees are real Printify renders cut out.
import os
H=os.path.dirname(os.path.abspath(__file__)); D=9200
FG='#204D39'; CR='#FBF6EC'; GO='#FFD27A'; INK='#2b2118'
melon='''<ellipse cx="0" cy="0" rx="190" ry="132" fill="#3f8f4a"/><g fill="none" stroke="#1f5a2c" stroke-width="20" stroke-linecap="round"><path d="M-184 0 Q-150 -14 -110 2 T-30 0 T60 2 T184 0"/><path d="M-168 -58 Q-90 -96 0 -84 T168 -58"/><path d="M-168 58 Q-90 96 0 84 T168 58"/><path d="M-110 -106 Q-40 -126 30 -124 T110 -106"/></g><ellipse cx="-70" cy="-70" rx="52" ry="18" fill="#fff" opacity=".25" transform="rotate(-18 -70 -70)"/>'''
hat='''<g transform="translate(-172 -36) rotate(-68)"><path d="M-104 34 Q-100 -92 0 -96 Q100 -92 104 34Z" fill="#E9A23B"/><path d="M-60 26 Q-56 -60 -22 -88M0 26 V-94M60 26 Q56 -60 22 -88" stroke="#c98425" stroke-width="7" fill="none"/><rect x="-116" y="18" width="232" height="44" rx="22" fill="#F6D58F"/><circle cx="0" cy="-104" r="30" fill="#FBF6EC"/></g>'''
bars=''.join(f'<rect x="{x}" y="640" width="26" height="470" rx="13" fill="#fff" stroke="#d9cdb6" stroke-width="4"/>' for x in range(2030,2800,104))
room=f'''<svg id="room" width="3000" height="1920" viewBox="0 0 3000 1920" style="position:absolute;left:0;top:0;transform-origin:0 0">
<rect width="3000" height="1920" fill="#BFD0B8"/><g fill="#B2C5AB">{''.join(f'<rect x="{x}" width="60" height="1200"/>' for x in range(0,3000,150))}</g>
<rect y="1190" width="3000" height="30" fill="#fff"/><rect y="1220" width="3000" height="700" fill="#D9A56C"/><g stroke="#c28d54" stroke-width="6">{''.join(f'<path d="M0 {y}H3000"/>' for y in range(1300,1920,90))}</g>
<ellipse cx="1500" cy="1330" rx="1300" ry="80" fill="#B9503F"/><ellipse cx="1500" cy="1330" rx="1210" ry="60" fill="none" stroke="#F6D58F" stroke-width="10" stroke-dasharray="40 24"/>
<g><rect x="1330" y="470" width="420" height="430" rx="14" fill="#fff"/><rect x="1354" y="494" width="372" height="382" fill="#8EC3DF"/><circle cx="1650" cy="580" r="46" fill="#FFE08A"/><path d="M1354 800 Q1450 720 1540 790 T1726 760 V876 H1354Z" fill="#6E9E63"/><path d="M1540 494 V876M1354 685 H1726" stroke="#fff" stroke-width="16"/></g>
<g><rect x="180" y="700" width="960" height="330" rx="70" fill="#C9674A"/><rect x="250" y="920" width="820" height="170" rx="40" fill="#DB7C5C"/><rect x="130" y="850" width="150" height="330" rx="60" fill="#B85A3F"/><rect x="1040" y="850" width="150" height="330" rx="60" fill="#B85A3F"/><rect x="190" y="1080" width="940" height="110" rx="24" fill="#B85A3F"/>
<g id="cushion"><rect x="360" y="790" width="190" height="180" rx="34" fill="#F6D58F" transform="rotate(-10 455 880)"/></g>
<g transform="translate(800 0)"><path d="M-150 860 H150 L120 1000 H-120Z" fill="#FBF6EC"/><path d="M-140 900H140M-132 940H132" stroke="#d9cdb6" stroke-width="8"/><path d="M-140 862 Q-120 770 -40 800 Q0 740 60 790 Q130 770 144 862Z" fill="#7a9ccb"/><path d="M-60 862 Q-30 800 40 826 Q80 830 80 862Z" fill="#F3B6A5"/></g></g>
<g id="blocks"><rect x="1300" y="1130" width="110" height="110" rx="12" fill="#E4572E"/><rect x="1420" y="1130" width="110" height="110" rx="12" fill="#3E8E7E"/><rect x="1362" y="1020" width="110" height="110" rx="12" fill="#FFD27A"/></g>
<g><rect x="1985" y="560" width="44" height="640" rx="20" fill="#fff" stroke="#d9cdb6" stroke-width="4"/><rect x="2790" y="560" width="44" height="640" rx="20" fill="#fff" stroke="#d9cdb6" stroke-width="4"/>
<rect x="2010" y="1000" width="800" height="120" fill="#EADFC8"/>
<g transform="translate(2420 890)"><g id="melon">{melon}{hat}</g><g id="blanket"><path d="M-120 -128 Q30 -176 150 -112 Q236 -40 216 70 Q196 146 60 146 H-96 Q-170 130 -166 60 Q-90 0 -120 -128Z" fill="#F4C9BC"/><g fill="#fff"><circle cx="-20" cy="-80" r="12"/><circle cx="80" cy="-60" r="12"/><circle cx="20" cy="10" r="12"/><circle cx="130" cy="30" r="12"/><circle cx="-70" cy="70" r="12"/><circle cx="60" cy="95" r="12"/></g><path d="M-120 -128 Q-90 0 -166 60" stroke="#dda292" stroke-width="10" fill="none"/></g></g>
{bars}<rect x="1985" y="610" width="850" height="40" rx="20" fill="#fff" stroke="#d9cdb6" stroke-width="4"/><rect x="1985" y="1096" width="850" height="50" rx="20" fill="#fff" stroke="#d9cdb6" stroke-width="4"/></g></svg>'''
def finger(x,y,r,f=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({f} 1)"><rect x="-80" y="-34" width="190" height="68" rx="34" fill="#C98A66" stroke="#9a6243" stroke-width="5"/><rect x="66" y="-20" width="34" height="40" rx="16" fill="#E8BFA4"/></g>'
binoc=f'''<svg id="binoc" width="1480" height="2400" viewBox="-200 -240 1480 2400" style="position:absolute;left:-200px;top:-240px">
<path fill-rule="evenodd" fill="#4a3120" d="M-200 -240H1280V2160H-200Z M-10 1010a290 290 0 1 0 580 0a290 290 0 1 0 -580 0Z M510 1010a290 290 0 1 0 580 0a290 290 0 1 0 -580 0Z"/>
<g fill="none"><circle cx="280" cy="1010" r="312" stroke="#B98A57" stroke-width="46"/><circle cx="800" cy="1010" r="312" stroke="#B98A57" stroke-width="46"/><circle cx="280" cy="1010" r="292" stroke="#7b5631" stroke-width="12"/><circle cx="800" cy="1010" r="292" stroke="#7b5631" stroke-width="12"/><g stroke="#d6ad7b" stroke-width="5" stroke-dasharray="60 34"><circle cx="280" cy="1010" r="326"/><circle cx="800" cy="1010" r="326"/></g></g>
<rect x="452" y="680" width="176" height="92" rx="8" fill="#E9DFB9" opacity=".95" transform="rotate(-4 540 726)"/><rect x="452" y="1248" width="176" height="92" rx="8" fill="#E9DFB9" opacity=".95" transform="rotate(3 540 1294)"/>
{finger(-10,1236,-24)}{finger(20,1300,-32)}{finger(70,1356,-42)}{finger(1090,1236,24,-1)}{finger(1060,1300,32,-1)}{finger(1010,1356,42,-1)}</svg>'''
page=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,700&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css"><style>
.a{{position:absolute}} em{{color:{GO}}}
.h{{position:absolute;left:40px;right:40px;font-family:Fraunces;font-weight:800;color:{CR};text-align:center;line-height:1.04}}
.wg{{display:inline-block;animation:wig 500ms ease-in-out infinite alternate}} @keyframes wig{{from{{transform:rotate(-1.6deg)}}to{{transform:rotate(1.6deg) scale(1.04)}}}}
#shop{{inset:0;background:radial-gradient(circle at 50% 46%,#4d8a6c,#204D39 80%)}}
.ph img{{width:100%;display:block;filter:drop-shadow(0 22px 20px rgba(60,40,10,.35))}}
.leaf{{animation:fall linear infinite}}
</style></head><body data-duration="{D}">
<div class="a" id="world" style="inset:0;overflow:hidden">{room}</div>
<div class="a" id="shop">
 {''.join(f'<svg class="a leaf" style="left:{x}px;top:0;animation-duration:2300ms;animation-delay:-{d}ms" width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M12 26 Q30 6 48 26Z" fill="#8a5a2b"/><path d="M15 28 H45 Q44 48 30 56 Q16 48 15 28Z" fill="#C9A24A"/><path d="M30 16 Q32 8 38 5" stroke="#8a5a2b" stroke-width="4" fill="none"/></svg>' for x,d,s in[(24,200,64),(96,1500,44),(950,900,50),(1000,2000,48),(30,1250,52)])}
 <div class="a ph" id="front" style="left:-10px;top:560px;width:1100px;transform-origin:50% 45%"><img src="../assets/oak-bigfront-white-cut.png"></div>
 <div class="a" id="pair" style="left:0;top:0;width:1080px;height:1920px">
  <div class="a ph" style="left:270px;top:345px;width:760px;animation:drift 2300ms infinite ease-in-out reverse"><img src="../assets/oak-bigfront-heather-cut.png"></div>
  <div class="a ph" style="left:10px;top:620px;width:760px;animation:drift 1840ms infinite ease-in-out"><img src="../assets/oak-bigfront-white-cut.png"></div></div>
</div>
<div class="a" id="bw" style="inset:0">{binoc}</div>
<div class="h" id="h1" style="top:262px;font-size:112px">He’s on<br><em class="wg" style="font-size:132px">lookout duty.</em></div>
<div class="h" id="h2" style="top:262px;font-size:100px">For someone<br><span class="wg" style="color:{GO};font-size:128px">small.</span></div>
<div class="h" id="h3" style="top:262px;font-size:92px">Baby sightings<br><em class="wg" style="font-size:150px">0</em></div>
<div class="h" id="h4" style="top:250px;font-size:84px">Big Brother toddler tee</div>
<div class="a" id="end" style="left:0;top:1315px;width:1080px;text-align:center"><div style="font:800 50px Figtree;color:{CR};margin-bottom:22px">2T to 5T · front print · $19.99</div><span class="cta" style="background:{GO};color:{INK};font-size:49px">Find MilestoneAndMeaning on Etsy</span></div>
<div class="chip" style="background:{GO};color:{INK}">big brother announcement</div>
<div id="caps"></div>
<script>
const D={D},$=s=>document.querySelector(s);
const an=(e,k)=>e.animate(k.map(([t,o,ez])=>({{offset:t/D,easing:ez||'linear',...o}})),{{duration:D,fill:'both'}});
const op=v=>({{opacity:v}}),io='ease-in-out';
const fade=(s,a,b)=>an($(s),[[0,op(0)],[a,op(0)],[a+90,op(1)],[b-90,op(1)],[b,op(0)],[D,op(0)]]);
// camera on the room: world x, y, zoom -> centred between the tubes
const cam=(x,y,z)=>({{transform:`translate(${{540-x*z}}px,${{1010-y*z}}px) scale(${{z}})`}});
an($('#room'),[[0,cam(700,900,.95),io],[700,cam(1000,960,.95),io],[1500,cam(1480,860,.95),io],[1950,cam(1700,900,.95)],[4100,cam(1740,900,.95),io],[4700,cam(2110,885,1.0),io],[5300,cam(2130,885,1.1),io],[5650,cam(2138,890,1.16),io],[6400,cam(2134,885,1.12)],[8300,cam(560,880,.95),io],[9200,cam(700,900,.95)]]);
// binoculars: up, lowered at 1.7 s, up at 3.95 s, lowered at 6.35 s, up for the loop
const b=(y,r,x=0)=>({{transform:`translate(${{x}}px,${{y}}px) rotate(${{r}}deg)`}});
an($('#bw'),[[0,b(0,0),io],[450,b(-14,-1.2,10),io],[950,b(12,1.1,-10),io],[1450,b(-8,-.8,8),io],[1700,b(0,0),'ease-in'],[2050,b(2500,8)],[3850,b(2500,-6),'ease-out'],[4200,b(-20,0),io],[4700,b(10,1,-8),io],[5300,b(-10,-1,8),io],[5800,b(12,.8,-8),io],[6350,b(0,0),'ease-in'],[6700,b(2500,8)],[8350,b(2500,-6),'ease-out'],[8720,b(-20,0),io],[9200,b(0,0)]]);
// tee stage sits over the room only while the binoculars are down
an($('#shop'),[[0,op(0)],[1720,op(0)],[1820,op(1)],[4110,op(1)],[4180,op(0)],[6370,op(0)],[6470,op(1)],[8620,op(1)],[8690,op(0)],[9200,op(0)]]);
const z=(s,y,r)=>({{transform:`translateY(${{y}}px) scale(${{s}}) rotate(${{r}}deg)`}});
an($('#front'),[[0,z(.9,60,-1)],[1720,z(.86,90,-2),'ease-out'],[2200,z(.98,0,.8),io],[2850,z(1.06,0,-.5),io],[3300,z(1.75,60,-.8),io],[4180,z(1.95,70,.9)],[9200,z(1,0,0)]]);
an($('#front').firstChild,[[0,op(1)],[4300,op(1)],[4301,op(0)],[9200,op(0)]]);
an($('#pair'),[[0,op(0)],[4300,op(0)],[4301,op(1)],[9200,op(1)]]);
// the bundle wriggles, then the blanket slides off the watermelon
an($('#blanket'),[[0,b(0,0)],[4700,b(0,0),io],[4850,b(0,3),io],[5000,b(0,-3),io],[5150,b(0,0),'ease-in'],[5550,b(210,34,150)],[9200,b(210,34,150)]]);
an($('#melon'),[[0,b(0,0)],[5350,b(0,0),io],[5550,b(-26,-7),io],[5750,b(0,7),io],[5950,b(0,-5),io],[6150,b(0,4),io],[6400,b(0,0)],[9200,b(0,0)]]);
an($('#h1'),[[0,op(1)],[1700,op(1)],[1790,op(0)],[8700,op(0)],[8790,op(1)],[9200,op(1)]]);
fade('#h2',1900,3000);fade('#h3',4200,6400);fade('#h4',6560,8400);fade('#end',6560,8400);
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${{z-a}}ms ${{a}}ms both"><span>${{t}}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
