# winterrules: golf humor video for the Winter Rules Society crewneck (Reach rec, Dec 26). 9.2 s, one continuous room that pans in a loop.
# Writes video.tpl.html; render like the others with nts/render_all.sh (IDS=winterrules). Sweatshirts are real Printify renders cut out.
import os,json,random
H=os.path.dirname(os.path.abspath(__file__)); D=9200; random.seed(7)
INK='#1c2f39'
snow=''.join(f'<i style="left:{random.randint(0,350)}px;width:{(s:=random.randint(7,15))}px;height:{s}px;animation:sn {random.choice([2300,3066,4600])}ms {-random.randint(0,4600)}ms linear infinite"></i>' for _ in range(34))
stripes=''.join(f'<path d="M{150+i*98-12} 40 L{150+i*98+30-12} 40 L{90+i*112+34} 330 L{90+i*112} 330Z" fill="{["#2E3A59","#F3ECDD"][i%2]}" opacity=".9"/>' for i in range(8))
fr=''.join(f'<path d="M{118-i*8} {44+i*28} l-26 6 M{962+i*8} {44+i*28} l26 6" stroke="#F3ECDD" stroke-width="7" stroke-linecap="round"/>' for i in range(11))
rug=f'<svg class="a" style="left:0;top:1245px" width="1080" height="380" viewBox="0 0 1080 380"><path d="M120 34 H960 L1044 340 H36Z" fill="#C98B3B"/><path d="M150 58 H930 L998 316 H82Z" fill="none" stroke="#F3ECDD" stroke-width="7"/><path d="M200 84 H880 L926 290 H154Z" fill="#B0752C"/><g fill="#E6B565">'+''.join(f'<path d="M{250+i*83} 187 l30 -40 30 40 -30 40z"/>' for i in range(7))+f'</g>{fr}</svg>'
# tipped mug, mouth toward the ball
tip='''<svg class="a" id="tip" style="left:600px;top:1232px;transform-origin:40% 90%" width="330" height="260" viewBox="0 0 330 260">
<ellipse cx="175" cy="238" rx="140" ry="16" fill="rgba(0,0,0,.28)"/>
<path d="M150 62 C150 -8 262 -8 256 72" fill="none" stroke="#e9e3d6" stroke-width="24"/>
<path d="M66 58 L262 70 Q300 74 300 108 V190 Q300 226 262 230 L66 242Z" fill="#F7F2E8"/><path d="M66 190 L300 176 V190 Q300 226 262 230 L66 242Z" fill="#d9d1c1"/>
<ellipse cx="66" cy="150" rx="38" ry="92" fill="#fffdf7"/><ellipse cx="68" cy="150" rx="28" ry="79" fill="#5b4a3d"/></svg>'''
upm='''<div class="a" style="left:790px;top:1206px;width:250px;height:270px"><div class="a st" style="left:70px"></div><div class="a st" style="left:120px;animation-delay:-600ms"></div>
<svg class="a" width="250" height="270" viewBox="0 0 250 270"><ellipse cx="105" cy="250" rx="100" ry="15" fill="rgba(0,0,0,.28)"/><path d="M184 110 C262 100 262 208 180 204" fill="none" stroke="#e9e3d6" stroke-width="22"/><path d="M20 70 V214 Q20 250 56 250 H154 Q190 250 190 214 V70Z" fill="#F7F2E8"/><path d="M150 70 V250 Q190 250 190 214 V70Z" fill="#d9d1c1"/><ellipse cx="105" cy="70" rx="85" ry="23" fill="#fffdf7"/><ellipse cx="105" cy="73" rx="73" ry="17" fill="#6b4327"/></svg></div>'''
ramp='<svg class="a" style="left:560px;top:1368px" width="190" height="90" viewBox="0 0 190 90"><path d="M0 84 L180 14 V84Z" fill="#7FA36B"/><path d="M0 84 L180 14" stroke="#a9c795" stroke-width="8"/></svg>'
def room(): return f'''<div class="a" style="left:60px;top:800px;width:0"></div>
<div class="a win"><div class="a snw">{snow}</div><b></b><u></u></div>
<div class="a lamp"></div><div class="a glow"></div>{rug}'''
head='''<div class="h" style="left:40px;right:40px;top:262px;font-size:124px">Winter golf.<br><span style="font-size:103px">The course is my<br><em class="wg">living room rug.</em></span></div>'''
def ballsvg(): return '<svg width="96" height="96" viewBox="-48 -48 96 96"><circle r="46" fill="#fff"/><g fill="#c9ced2">'+''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x,y in[(-18,-26),(4,-30),(24,-18),(-30,-6),(-8,-8),(14,-4),(32,6),(-24,16),(-2,14),(18,20),(2,33)])+'</g></svg>'
page=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,700&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css"><style>
body{{background:#33525f}} .a{{position:absolute}}
#w{{position:absolute;left:0;top:0;width:4320px;height:1920px;background:linear-gradient(#2c4753 0,#3d6170 1120px,#F3ECDD 1120px,#F3ECDD 1150px,#9b6b43 1150px,#6f4727 1920px)}}
#w>.p{{position:absolute;top:0;width:1080px;height:1920px}}
.fl{{position:absolute;left:0;width:4320px;height:4px;background:rgba(0,0,0,.16)}}
.h{{position:absolute;font-family:Fraunces;font-weight:800;color:#fff;text-align:center;line-height:1.06;text-shadow:0 4px 18px rgba(0,0,0,.35)}} em{{color:#FFD27A}}
.wg{{display:inline-block;animation:wig 575ms ease-in-out infinite alternate}}
@keyframes wig{{from{{transform:rotate(-1.6deg)}}to{{transform:rotate(1.4deg) scale(1.03)}}}}
.win{{left:610px;top:770px;width:380px;height:300px;border:16px solid #F3ECDD;background:linear-gradient(#16263f,#4b6b8c);box-shadow:0 14px 26px rgba(0,0,0,.3);overflow:hidden}}
.win b{{position:absolute;left:168px;top:0;width:12px;height:300px;background:#F3ECDD}} .win u{{position:absolute;top:128px;left:0;height:12px;width:380px;background:#F3ECDD}}
.snw i{{position:absolute;top:-20px;border-radius:50%;background:#fff}} @keyframes sn{{from{{transform:translate(0,0)}}to{{transform:translate(26px,320px)}}}}
.lamp{{left:180px;top:800px;width:180px;height:120px;background:#FFD27A;clip-path:polygon(24% 0,76% 0,100% 100%,0 100%);box-shadow:none}}
.lamp+.glow{{left:20px;top:760px;width:500px;height:400px;background:radial-gradient(ellipse at 50% 38%,rgba(255,210,122,.42),transparent 50%)}}
.pole{{left:264px;top:918px;width:12px;height:300px;background:#22343d}} .foot{{left:205px;top:1208px;width:130px;height:20px;border-radius:50%;background:#22343d}}
.ph img{{width:100%;display:block;filter:drop-shadow(0 26px 26px rgba(0,0,0,.42))}}
.st{{top:-70px;width:26px;height:120px;border-radius:20px;background:linear-gradient(transparent,rgba(255,255,255,.55),transparent);filter:blur(7px);animation:stm 1150ms linear infinite}}
@keyframes stm{{from{{transform:translateY(60px) skewX(-8deg);opacity:0}}50%{{opacity:1}}to{{transform:translateY(-50px) skewX(10deg);opacity:0}}}}
.hud{{z-index:3;left:165px;top:248px;width:750px;height:78px;border-radius:14px;background:#F3ECDD;color:{INK};font:800 46px/78px Figtree;text-align:center;box-shadow:0 10px 20px rgba(0,0,0,.28)}}
.hud span{{display:inline-block;position:relative;width:60px;height:78px;vertical-align:top}} .hud span b{{position:absolute;left:0;right:0;opacity:0;color:#9a5b12}}
@keyframes blk{{0%{{opacity:1;transform:scale(1.5)}}40%,99%{{opacity:1;transform:scale(1)}}100%{{opacity:0}}}}
#ball{{left:-48px;top:-48px;width:96px;height:96px}} .bsh{{left:-44px;top:-10px;width:88px;height:20px;border-radius:50%;background:rgba(0,0,0,.3)}}
.dr{{width:20px;height:26px;border-radius:50%;background:#6b4327;opacity:0}}
</style></head><body data-duration="{D}">
<div id="w">{''.join(f'<div class="fl" style="top:{y}px"></div>' for y in(1200,1270,1365,1490,1650,1830))}
<div class="p" style="left:0"><div class="a pole"></div><div class="a foot"></div>{room()}{head}{tip}</div>
<div class="p" style="left:1080px">
 <div class="a hud">Hole 1 · Par 2 · Stroke <span>{''.join(f'<b style="animation:blk {520 if i<7 else 4000}ms {1900+i*520}ms forwards">{i+2}</b>' for i in range(8))}</span></div>
 <div class="a ph" id="big" style="left:110px;top:362px;width:860px;transform-origin:50% 42%"><img src="../assets/wr-sand-cut.png"></div>{ramp}</div>
<div class="p" style="left:2160px">
 <div class="h" style="left:20px;right:20px;top:250px;font-size:98px">Winter Rules <em>Society</em></div>
 <div class="a ph" style="left:440px;top:400px;width:610px;animation:drift 2300ms infinite ease-in-out reverse"><img src="../assets/wr-ash-cut.png"></div>
 <div class="a ph" style="left:25px;top:500px;width:690px;animation:drift 1840ms infinite ease-in-out"><img src="../assets/wr-sand-cut.png"></div>
 <div class="a" style="left:0;right:0;top:1200px;text-align:center;font:800 52px Figtree;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.5)">crewneck · front print · from $28.99</div>
 <div class="a" style="left:0;right:0;top:1296px;text-align:center"><span class="cta" style="background:#FFD27A;color:{INK};font-size:49px">Find MilestoneAndMeaning on Etsy</span></div></div>
<div class="p" style="left:3240px"><div class="a pole"></div><div class="a foot"></div>{room()}{head}{tip.replace('id="tip"','')}
 <div class="a" style="left:150px;top:1392px"><div class="a bsh" style="top:38px"></div><div class="a" style="left:-48px;top:-48px">{ballsvg()}</div></div></div>
<div class="a" id="shw" style="left:0;top:1440px"><div class="a bsh"></div></div>
<div class="a" id="bx" style="left:0;top:1392px"><div class="a" id="by"><div class="a" id="ball">{ballsvg()}</div></div></div>
<div class="p" style="left:1080px">{upm}{''.join(f'<div class="a dr" data-x="{x}" data-y="{y}" style="left:885px;top:1262px"></div>' for x,y in[(-120,-150),(-70,-210),(-20,-240),(35,-220),(85,-180),(130,-120)])}</div>
</div>
<div class="chip" style="background:#FFD27A;color:{INK};z-index:6">golf gift for dad</div>
<div id="caps"></div>
<script>
const D={D},$=s=>document.querySelector(s);
const an=(e,k)=>e.animate(k.map(([t,o,ez])=>({{offset:t/D,easing:ez||'linear',...o}})),{{duration:D,fill:'both'}});
const tx=v=>({{transform:`translateX(${{v}}px)`}}),ty=v=>({{transform:`translateY(${{v}}px)`}}),io='cubic-bezier(.55,0,.25,1)';
an($('#w'),[[0,tx(0)],[1500,tx(-25),io],[2150,tx(-1080)],[6350,tx(-1080),io],[6850,tx(-2160)],[8760,tx(-2160),io],[9200,tx(-3240)]]);
// ball: rolls to the mug, clips the lip, hops it, rolls on, up the ramp, into the coffee
const X=[[0,150],[1150,610],[1650,960],[2150,1250],[3400,1480],[5200,1655],[5500,1800],[5950,1975],[9200,1975]];
an($('#bx'),X.map(([t,v])=>[t,tx(v)]));
an($('#shw'),X.map(([t,v])=>[t,{{...tx(v),opacity:t>5600?0:1}}]));
an($('#by'),[[0,ty(0)],[1150,ty(0),'cubic-bezier(.2,.7,.5,1)'],[1400,ty(-215),'cubic-bezier(.5,0,.8,.4)'],[1700,ty(0),'ease-out'],[1850,ty(-50),'ease-in'],[2000,ty(0)],[5200,ty(0)],[5480,ty(-62),'cubic-bezier(.2,.6,.5,1)'],[5720,ty(-330),'cubic-bezier(.5,0,.8,.5)'],[5950,ty(-105)],[6050,ty(20)],[9200,ty(20)]]);
an($('#ball'),X.map(([t,v])=>[t,{{transform:`rotate(${{(v-150)*1.2}}deg)`}}]));
an($('#tip'),[[0,{{transform:'none'}}],[1150,{{transform:'none'}}],[1230,{{transform:'rotate(9deg)'}}],[1330,{{transform:'rotate(-5deg)'}}],[1440,{{transform:'none'}}],[9200,{{transform:'none'}}]]);
const z=(s,y,r)=>({{transform:`scale(${{s}}) translateY(${{y}}px) rotate(${{r}}deg)`}});
an($('#big'),[[0,z(1,0,-1)],[2150,z(1,0,1.5),'ease-in-out'],[3900,z(1.5,10,-.6),'ease-in-out'],[4700,z(1.54,10,.6),'ease-in-out'],[5500,z(1,0,-.6),'ease-in-out'],[6350,z(1.03,0,1)],[9200,z(1,0,0)]]);
document.querySelectorAll('.dr').forEach(e=>{{const x=+e.dataset.x,y=+e.dataset.y;an(e,[[0,{{opacity:0}}],[5940,{{opacity:0,transform:'none'}}],[5960,{{opacity:1,transform:'none'}},'ease-out'],[6200,{{opacity:1,transform:`translate(${{x}}px,${{y}}px)`}},'ease-in'],[6500,{{opacity:0,transform:`translate(${{x*1.5}}px,120px)`}}],[9200,{{opacity:0}}]])}});
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${{z-a}}ms ${{a}}ms both"><span>${{t}}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
