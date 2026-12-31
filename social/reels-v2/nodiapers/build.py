# nodiapers: Big Cousin acorn toddler tee (listing 4652737279, $19.99, front print only). Reel, Dec 31. 10.2 s.
# Two drawn acorns on one twig, like the print: all the cuddles, none of the diapers... until one lands. Writes video.tpl.html;
# render with nts/render_all.sh (IDS=nodiapers). Tees are the listing's own Printify front renders, cut out; no AI scene, no people.
import os
H=os.path.dirname(os.path.abspath(__file__)); D=10200
FG='#204D39'; CR='#FBF6EC'; GO='#FFD27A'; INK='#2b2118'
def leaf(x,y,r,s,d,c='#6E9E63'):
    lob=''.join(f'<circle cx="{a}" cy="{b}" r="{q}"/>' for a,b,q in[(-26,40,24),(26,40,24),(-32,78,28),(32,78,28),(-24,118,24),(24,118,24),(0,146,24),(0,60,30),(0,100,34)])
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><g class="sway" style="animation-delay:-{d}ms"><g fill="{c}">{lob}</g><path d="M0 -6V150M0 60L-28 40M0 60L28 40M0 100L-32 78M0 100L32 78" stroke="#4c7a48" stroke-width="6" fill="none" stroke-linecap="round"/></g></g>'
def acorn(id,x,y,stem,s,face):
    k=stem/s
    return f'''<g transform="translate({x} {y})"><g id="{id}"><path d="M0 -10V{stem+14}" stroke="#7b5631" stroke-width="{16*s+4:.0f}" stroke-linecap="round"/>
<g transform="translate(0 {stem}) scale({s})"><path d="M-140 118 Q-140 300 0 392 Q140 300 140 118Z" fill="#E0B25A"/><path d="M84 130 Q92 262 20 344" stroke="#F3D491" stroke-width="16" fill="none" stroke-linecap="round"/>
<path d="M-168 134 Q-176 4 0 0 Q176 4 168 134 Q0 176 -168 134Z" fill="#8a5a2b"/><g stroke="#6f4620" stroke-width="7" fill="none"><path d="M-160 92Q0 134 160 92M-130 48Q0 84 130 48"/><path d="M-84 14Q-110 80 -92 150M0 4V160M84 14Q110 80 92 150"/></g>{face}</g></g></g>'''
bigface=f'''<g><circle cx="-54" cy="212" r="25" fill="#fff"/><circle cx="54" cy="212" r="25" fill="#fff"/><g id="pup"><circle cx="-54" cy="212" r="14" fill="{INK}"/><circle cx="54" cy="212" r="14" fill="{INK}"/></g><g fill="#E58F74" opacity=".75"><circle cx="-88" cy="252" r="17"/><circle cx="88" cy="252" r="17"/></g>
<path id="smile" d="M-36 256 Q0 304 36 256Z" fill="#8D1B1B"/><path id="flat" d="M-30 276 Q-10 264 6 274 T34 270" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/></g>'''
babyface=f'''<g stroke="{INK}" stroke-width="13" fill="none" stroke-linecap="round"><path d="M-82 212Q-58 238 -34 212M34 212Q58 238 82 212"/></g><g fill="#E58F74" opacity=".75"><circle cx="-92" cy="252" r="18"/><circle cx="92" cy="252" r="18"/></g><g id="paci"><ellipse cx="0" cy="272" rx="46" ry="30" fill="#8EC3DF"/><circle cx="0" cy="272" r="17" fill="#fff" stroke="#5f9dbd" stroke-width="8"/></g>'''
diaper='''<path d="M-104 -52 Q0 -30 104 -52 L112 6 Q58 16 40 66 Q0 92 -40 66 Q-58 16 -112 6Z" fill="#fff" stroke="#9fb4c4" stroke-width="7" stroke-linejoin="round"/><path d="M-96 -30 L-54 -22 L-56 0 L-100 -8ZM96 -30 L54 -22 L56 0 L100 -8Z" fill="#8EC3DF"/><path d="M-84 12Q-46 26 -30 60M84 12Q46 26 30 60" stroke="#c9d6df" stroke-width="6" fill="none"/>'''
heart='<path d="M0 34C-52 -4 -34 -44 0 -18C34 -44 52 -4 0 34Z" fill="#D9574A"/>'
tree=f'''<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE0E6"/><stop offset=".75" stop-color="#FBEFD2"/></linearGradient></defs>
<rect width="1080" height="1920" fill="url(#g)"/><circle cx="880" cy="940" r="96" fill="#FFE08A"/><g id="cloud" fill="#fff" opacity=".8"><ellipse cx="240" cy="1010" rx="120" ry="38"/><ellipse cx="300" cy="980" rx="70" ry="42"/><ellipse cx="1180" cy="1090" rx="120" ry="36"/><ellipse cx="1130" cy="1064" rx="66" ry="40"/></g>
<path d="M0 1460Q300 1330 640 1430T1080 1380V1920H0Z" fill="#9CC088"/><path d="M0 1600Q400 1480 1080 1590V1920H0Z" fill="#7FAE70"/>
<g id="twig"><path d="M-40 650 Q240 600 520 640 T1120 610" stroke="#7b5631" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M-40 640 Q240 590 520 630 T1120 600" stroke="#96703f" stroke-width="10" fill="none"/>
{leaf(90,640,18,1.15,100)}{leaf(180,628,-24,.95,700)}{leaf(930,625,-16,1.15,400)}{leaf(1030,615,22,.95,1100)}{leaf(590,640,8,.8,900,'#C98A3A')}
{acorn('baby',735,640,90,.60,babyface)}{acorn('big',370,632,120,1.12,bigface)}</g>
<g transform="translate(610 830)"><g id="ht1">{heart}</g></g><g transform="translate(660 800)"><g id="ht2">{heart}</g></g><g transform="translate(560 790)"><g id="ht3">{heart}</g></g>
<g id="d1">{diaper}</g><g id="d2">{diaper}</g><g id="d3">{diaper}</g></svg>'''
bits=''.join(f'<svg class="a leaf" style="left:{x}px;top:0;animation-duration:2550ms;animation-delay:-{d}ms" width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M12 26Q30 6 48 26Z" fill="#8a5a2b"/><path d="M15 28H45Q44 48 30 56Q16 48 15 28Z" fill="{GO}"/></svg>' for x,d,s in[(24,200,64),(96,1500,44),(950,900,50),(1000,2100,48),(30,1250,52)])
page=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,700&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css"><style>
.a{{position:absolute}}
.h{{position:absolute;left:30px;right:30px;font-family:Fraunces;font-weight:800;color:{FG};text-align:center;line-height:1.06}}
.lt{{color:{CR}}} .lt em{{color:{GO}}} .h em{{color:#8D1B1B}} .lt.h em{{color:{GO}}}
.wg{{display:inline-block;animation:wig 510ms ease-in-out infinite alternate}} @keyframes wig{{from{{transform:rotate(-1.4deg)}}to{{transform:rotate(1.4deg) scale(1.04)}}}}
.sway{{animation:sway 1275ms ease-in-out infinite alternate}} @keyframes sway{{from{{transform:rotate(-9deg)}}to{{transform:rotate(9deg)}}}}
#shop{{inset:0;background:radial-gradient(circle at 50% 46%,#4d8a6c,#204D39 80%)}}
.ph img{{width:100%;display:block;filter:drop-shadow(0 22px 20px rgba(10,30,20,.4))}} .leaf{{animation:fall linear infinite}}
</style></head><body data-duration="{D}">
{tree}
<div class="a" id="shop">{bits}
 <div class="a ph" id="front" style="left:-10px;top:500px;width:1100px;transform-origin:50% 47%"><img src="../assets/ca-natural-cut.png"></div>
 <div class="a" id="trio" style="inset:0">
  <div class="a ph" style="left:-15px;top:380px;width:590px;animation:drift 2550ms infinite ease-in-out"><img src="../assets/ca-pink-cut.png"></div>
  <div class="a ph" style="left:505px;top:380px;width:590px;animation:drift 2040ms infinite ease-in-out reverse"><img src="../assets/ca-heather-cut.png"></div>
  <div class="a ph" style="left:210px;top:740px;width:660px;animation:drift 1700ms infinite ease-in-out"><img src="../assets/ca-natural-cut.png"></div></div>
 <div class="h lt" id="h2" style="top:262px;font-size:96px">Best job<br><em class="wg">in the family.</em></div>
 <div class="h lt" id="h4" style="top:250px;font-size:84px">Big Cousin toddler tee</div>
 <div class="a" id="end" style="left:0;top:1335px;width:1080px;text-align:center"><div style="font:800 50px Figtree;color:{CR};margin-bottom:22px">2T to 5T · front print · $19.99</div><span class="cta" style="background:{GO};color:{INK};font-size:49px">Find MilestoneAndMeaning on Etsy</span></div>
</div>
<div class="h" id="h1" style="top:256px;font-size:92px">All the cuddles.<br><em class="wg" style="font-size:98px">None of the diapers.</em></div>
<div class="h" id="h3" style="top:256px;font-size:100px">Okay.<br><em class="wg" style="font-size:128px">One diaper.</em></div>
<div class="chip" style="background:{GO};color:{INK}">big cousin announcement</div>
<div id="caps"></div>
<script>
const D={D},$=s=>document.querySelector(s);
const an=(e,k)=>e.animate(k.map(([t,o,ez])=>({{offset:t/D,easing:ez||'linear',...o}})),{{duration:D,fill:'both'}});
const op=v=>({{opacity:v}}),io='ease-in-out',tf=s=>({{transform:s}}),ro=d=>tf(`rotate(${{d}}deg)`);
const vis=(s,a,b)=>an($(s),[[0,op(0)],[a,op(0)],[a+90,op(1)],[b-90,op(1)],[b,op(0)],[D,op(0)]]);
// acorns swing on their stems: + is left, - is right. Cuddle 0.5 to 1.5 s, dodge left at 2.2 s, diaper lands at 6.75 s
an($('#big'),[[0,ro(5),io],[620,ro(-13),io],[900,ro(-10),io],[1180,ro(-14),io],[1480,ro(-10),io],[1950,ro(10),io],[2350,ro(26),io],[2850,ro(-3),io],[3300,ro(5),io],[6000,ro(-3),io],[6450,ro(3),io],[6750,ro(0),'ease-out'],[6860,ro(-5),io],[7080,ro(5),io],[7300,ro(-3.5),io],[7550,ro(3),io],[7900,ro(-2),io],[9500,ro(-6),io],[10200,ro(5)]]);
an($('#baby'),[[0,ro(-6),io],[620,ro(9),io],[900,ro(12),io],[1180,ro(8),io],[1480,ro(12),io],[1950,ro(-9),io],[2350,ro(7),io],[2850,ro(-8),io],[3300,ro(6),io],[6000,ro(-5),io],[6400,ro(6),io],[6750,ro(-5),io],[7080,ro(9),io],[7400,ro(-9),io],[7900,ro(6),io],[9500,ro(8),io],[10200,ro(-6)]]);
const y=v=>tf(`translateY(${{v}}px)`);
an($('#twig'),[[0,y(0),io],[620,y(10),io],[1200,y(-6),io],[2300,y(8),io],[3300,y(0)],[6740,y(0),'ease-out'],[6850,y(26),io],[7050,y(-10),io],[7250,y(8),io],[7450,y(-4),io],[7900,y(3),io],[9500,y(-8),io],[10200,y(0)]]);
const pu=(x,v)=>tf(`translate(${{x}}px,${{v}}px)`);
an($('#pup'),[[0,pu(6,0)],[1500,pu(10,2)],[1750,pu(2,-10)],[2300,pu(9,-9)],[2600,pu(9,9)],[3200,pu(0,0)],[6000,pu(9,0)],[6300,pu(9,0)],[6450,pu(0,-10)],[7150,pu(0,-10)],[7300,pu(0,2)],[9300,pu(0,2)],[9600,pu(6,0)],[10200,pu(6,0)]]);
an($('#smile'),[[0,op(1)],[6740,op(1)],[6741,op(0)],[8800,op(0)],[8801,op(1)],[D,op(1)]]);
an($('#flat'),[[0,op(0)],[6740,op(0)],[6741,op(1)],[8800,op(1)],[8801,op(0)],[D,op(0)]]);
an($('#paci'),[...Array(35)].map((_,i)=>[i*300,tf(`scale(${{i%2?1.1:.96}})`),io]).filter(k=>k[0]<=D));
an($('#cloud'),[[0,tf('translateX(0)')],[D,tf('translateX(-180px)')]]);
const hp=(s,a,x)=>an($(s),[[0,tf('scale(0)')],[a,tf('scale(0)'),'ease-out'],[a+250,tf('translateY(-40px) scale(1.25)')],[a+900,tf(`translate(${{x}}px,-190px) scale(1) rotate(${{x/4}}deg)`),'ease-in'],[a+1150,tf(`translate(${{x}}px,-230px) scale(0)`)],[D,tf('scale(0)')]]);
hp('#ht1',480,20);hp('#ht2',760,70);hp('#ht3',1020,-50);
const dp=(x,v,r,s=1)=>tf(`translate(${{x}}px,${{v}}px) rotate(${{r}}deg) scale(${{s}})`);
an($('#d1'),[[0,dp(960,760,-20,.8)],[1150,dp(985,2050,110,.8)],[1151,dp(960,-150,-150,.8)],[9640,dp(960,-150,-150,.8)],[9641,dp(960,130,-90,.8)],[10200,dp(960,760,-20,.8)]]);
an($('#d2'),[[0,dp(490,-200,-40,1.15)],[1650,dp(490,-200,-40,1.15),'ease-in'],[2350,dp(500,860,10,1.15)],[2950,dp(515,2050,90,1.15)],[D,dp(515,2050,90,1.15)]]);
// lands on the big acorn's cap, stays there, then rides its bounce
an($('#d3'),[[0,dp(370,-200,-30,1.3)],[6150,dp(370,-200,-30,1.3),'ease-in'],[6750,dp(370,752,0,1.3),'ease-out'],[6860,dp(382,782,5,1.3),io],[7050,dp(358,742,-6,1.3),io],[7250,dp(378,760,4,1.3),io],[7450,dp(364,748,-3,1.3),io],[7900,dp(372,755,2,1.3)],[8800,dp(372,755,2,1.3)],[8801,dp(370,-200,0,1.3)],[D,dp(370,-200,0,1.3)]]);
// the tee stage opens and closes as a circle from the twig
const c=(r,x,v)=>({{clipPath:`circle(${{r}}px at ${{x}}px ${{v}}px)`}});
an($('#shop'),[[0,c(0,735,840)],[3000,c(0,735,840),'ease-in'],[3350,c(1500,735,840)],[5850,c(1500,370,900),'ease-out'],[6200,c(0,370,900)],[7750,c(0,370,900),'ease-in'],[8080,c(1500,370,900)],[9640,c(1500,560,880),'ease-out'],[9980,c(0,560,880)],[D,c(0,560,880)]]);
const z=(s,v,r)=>tf(`translateY(${{v}}px) scale(${{s}}) rotate(${{r}}deg)`);
an($('#front'),[[0,z(.8,200,-3)],[3000,z(.75,220,-4),'ease-out'],[3500,z(.99,0,1),io],[3950,z(1.03,0,-.8),io],[4400,z(2.05,40,-.8),io],[5150,z(2.16,46,.9),io],[6200,z(2.1,40,-.9)],[D,z(1,0,0)]]);
const cut=(s,a,b)=>an($(s),[[0,op(a)],[7000,op(a)],[7001,op(b)],[D,op(b)]]);cut('#front',1,0);cut('#trio',0,1);
an($('#h1'),[[0,op(1)],[3080,op(1)],[3180,op(0)],[9800,op(0)],[9900,op(1)],[D,op(1)]]);
vis('#h2',3250,4150);vis('#h3',6700,7850);vis('#h4',7950,9800);vis('#end',7950,9800);
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${{z-a}}ms ${{a}}ms both"><span>${{t}}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
