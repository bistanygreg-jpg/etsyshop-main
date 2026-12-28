# snackcrew: funny-mom video for the Department of Snack Distribution crewneck (Reach rec, Dec 27). 9.0 s, one snack counter;
# a small hand keeps sliding empty containers across, the shutter opens on the sweatshirt and closes again to loop.
# Writes video.tpl.html; render like the others with nts/render_all.sh (IDS=snackcrew). Sweatshirts are real Printify renders cut out.
import os
H=os.path.dirname(os.path.abspath(__file__)); D=9000
INK='#2b2118'; CR='#F6EBD3'; GO='#FFD27A'
SH='<ellipse cx="{x}" cy="{y}" rx="{r}" ry="14" fill="rgba(0,0,0,.25)"/>'
bowl='<svg width="300" height="190" viewBox="0 0 300 190">'+SH.format(x=150,y=172,r=110)+'<path d="M12 52 Q22 168 104 172 H196 Q278 168 288 52Z" fill="#E4572E"/><path d="M34 100 Q150 128 266 100 L258 120 Q150 146 42 120Z" fill="#fff" opacity=".85"/><ellipse cx="150" cy="52" rx="138" ry="34" fill="#F27C57"/><ellipse cx="150" cy="56" rx="122" ry="26" fill="#A83A1B"/><g fill="#FFD27A"><circle cx="120" cy="64" r="5"/><circle cx="172" cy="68" r="4"/><circle cx="190" cy="59" r="3"/></g></svg>'
cup='<svg width="210" height="230" viewBox="0 0 210 230">'+SH.format(x=105,y=214,r=80)+'<path d="M26 40 L44 204 Q46 216 60 216 H150 Q164 216 166 204 L184 40Z" fill="#3E8E7E"/><path d="M33 104 L39 150 H171 L177 104Z" fill="#F6EBD3"/><ellipse cx="105" cy="40" rx="79" ry="22" fill="#5fb3a2"/><ellipse cx="105" cy="43" rx="67" ry="16" fill="#235a4f"/><g fill="#FFD27A"><circle cx="92" cy="47" r="4"/><circle cx="122" cy="49" r="3"/></g></svg>'
box='<svg width="290" height="230" viewBox="0 0 290 230">'+SH.format(x=145,y=214,r=132)+'<path d="M22 84 L34 14 H256 L268 84Z" fill="#7a9ccb"/><path d="M40 80 L48 26 H242 L250 80Z" fill="#56749e"/><rect x="14" y="84" width="262" height="130" rx="20" fill="#4F78B5"/><rect x="14" y="84" width="262" height="22" rx="10" fill="#33507d"/><rect x="118" y="112" width="54" height="26" rx="8" fill="#F6EBD3"/></svg>'
# small arm: striped sleeve, hand flat against the container
arm='<svg width="700" height="170" viewBox="0 0 700 170"><defs><pattern id="st" width="72" height="170" patternUnits="userSpaceOnUse"><rect width="72" height="170" fill="#FFD27A"/><rect width="34" height="170" fill="#F6EBD3"/></pattern></defs><path d="M0 40 H520 Q540 40 540 60 V126 Q540 146 520 146 H0Z" fill="url(#st)"/><rect x="520" y="34" width="36" height="118" rx="14" fill="#d9a53f"/><path d="M552 58 Q590 46 618 50 L668 40 Q690 38 690 54 Q690 66 672 70 L682 72 Q698 76 696 90 Q694 102 678 102 L682 106 Q692 114 686 124 Q680 132 664 130 L662 134 Q660 144 640 144 Q590 148 552 134Z" fill="#8A4F35" stroke="#5f3322" stroke-width="4"/><g stroke="#5f3322" stroke-width="4" fill="none" stroke-linecap="round"><path d="M630 72 H672M632 102 H678M630 130 H662"/></g></svg>'
def req(id,svg,y,w): return f'<div class="a" id="{id}" style="left:0;top:{y}px"><div class="a" style="left:-640px;top:{ {"r1":30,"r2":66,"r3":66}[id]}px">{arm}</div><div class="a" style="left:0;top:0;width:{w}px">{svg}</div></div>'
slats=''.join(f'<div style="height:62px;background:linear-gradient(#d8cbb0,#c4b493 82%,#8f8060 84%,#a6966f)"></div>' for _ in range(13))
page=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,700&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css"><style>
body{{background:#8d3a2b}} .a{{position:absolute}}
.wall{{inset:0;background:radial-gradient(circle at 50% 30%,#a5472f,#74291f 75%)}}
.h{{position:absolute;left:30px;right:30px;font-family:Fraunces;font-weight:800;color:#fff;text-align:center;line-height:1.04;text-shadow:0 4px 18px rgba(0,0,0,.4)}} em{{color:{GO}}}
.wg{{display:inline-block;animation:wig 500ms ease-in-out infinite alternate}}
@keyframes wig{{from{{transform:rotate(-1.8deg)}}to{{transform:rotate(1.6deg) scale(1.04)}}}}
#win{{left:80px;top:500px;width:920px;height:770px;border:20px solid #F3E6CB;border-bottom:none;border-radius:18px 18px 0 0;background:radial-gradient(circle at 50% 40%,#fbf1da,#e3cfa3);overflow:hidden;box-shadow:0 18px 36px rgba(0,0,0,.35)}}
#shut{{left:0;top:0;width:880px;height:806px;z-index:3;box-shadow:0 10px 18px rgba(0,0,0,.3)}}
.ph img{{width:100%;display:block;filter:drop-shadow(0 20px 20px rgba(60,40,10,.4))}}
#sign{{left:255px;top:180px;width:370px;height:330px;transform-origin:50% 0;animation:sw 1500ms ease-in-out infinite;z-index:4}}
@keyframes sw{{0%,100%{{transform:rotate(-7deg)}}50%{{transform:rotate(7deg)}}}}
.ctr{{left:0;top:1262px;width:1080px;height:240px;background:linear-gradient(#e6b67c,#cd9558)}} .ctr:before{{content:"";position:absolute;left:0;right:0;top:0;height:14px;background:#f5d2a0}}
.cab{{left:0;top:1502px;width:1080px;height:418px;background:linear-gradient(#5b2018 0,#8a3527 24px,#6d2a1f)}}
.cab i{{position:absolute;top:60px;width:470px;height:320px;border:6px solid rgba(0,0,0,.2);border-radius:14px}}
.hud{{left:210px;top:252px;width:660px;height:96px;border-radius:14px;background:{CR};color:{INK};font:800 52px/96px Figtree;text-align:center;box-shadow:0 10px 20px rgba(0,0,0,.28)}}
.hud span{{display:inline-block;position:relative;width:52px;height:96px;vertical-align:top}} .hud b{{position:absolute;left:0;right:0;opacity:0;color:#B23A1E}}
.den{{left:0;right:0;top:366px;text-align:center;font:italic 700 82px Fraunces;color:{GO};text-shadow:0 4px 14px rgba(0,0,0,.4)}}
.cr{{border-radius:40%;background:#FFD27A;opacity:0}}
</style></head><body data-duration="{D}">
<div class="a wall"></div>
<div class="a" id="win">
 <div class="a ph" id="big" style="left:60px;top:30px;width:760px;transform-origin:50% 40%"><img src="../assets/sn-green-cut.png"></div>
 <div class="a" id="pair" style="left:0;top:0;width:880px;height:750px">
  <div class="a ph" style="left:370px;top:20px;width:510px;animation:drift 2250ms infinite ease-in-out reverse"><img src="../assets/sn-maroon-cut.png"></div>
  <div class="a ph" style="left:0px;top:120px;width:590px;animation:drift 1800ms infinite ease-in-out"><img src="../assets/sn-green-cut.png"></div></div>
 <div class="a" id="shut">{slats}<div class="a" id="sign"><svg width="370" height="330" viewBox="0 0 370 330"><path d="M185 6 L60 120 M185 6 L310 120" stroke="#5b4a30" stroke-width="7"/><circle cx="185" cy="10" r="11" fill="#5b4a30"/><rect x="12" y="112" width="346" height="190" rx="18" fill="#8D1B1B"/><rect x="26" y="126" width="318" height="162" rx="10" fill="none" stroke="#F6EBD3" stroke-width="5"/><text x="185" y="232" text-anchor="middle" font-family="Figtree" font-weight="800" font-size="74" letter-spacing="3" fill="#F6EBD3">CLOSED</text></svg></div></div>
</div>
<div class="h" id="h1" style="top:250px;font-size:98px">The snack department<br><span style="font-size:134px">is <em class="wg">closed.</em></span></div>
<div class="a" id="h2" style="left:0;top:0;width:1080px;height:0"><div class="a hud">Snack request no. <span>{''.join(f'<b class="n" data-i="{i}">{i+1}</b>' for i in range(3))}</span></div><div class="a den"><span class="wg">Denied.</span></div></div>
<div class="h" id="h3" style="top:236px;font-size:98px">Department of<br><em>Snack Distribution</em></div>
<div class="a ctr"></div><div class="a cab"><i style="left:50px"></i><i style="left:560px"></i></div>
{req('r1',bowl,1262,300)}{req('r2',cup,1226,210)}{req('r3',box,1226,290)}
{''.join(f'<div class="a cr" data-x="{x}" data-y="{y}" style="left:{560+x//3}px;top:1300px;width:{s}px;height:{s}px"></div>' for x,y,s in[(-190,-170,20),(-130,-240,15),(-60,-290,22),(10,-260,14),(70,-300,18),(140,-230,21),(200,-160,15),(-20,-190,12)])}
<div class="a" id="end" style="left:0;top:1262px;width:1080px;height:240px"><div class="a" style="left:0;right:0;top:32px;text-align:center;font:800 52px Figtree;color:{INK}">crewneck · front print · from $28.99</div><div class="a" style="left:0;right:0;top:112px;text-align:center"><span class="cta" style="background:{CR};color:{INK};font-size:49px">Find MilestoneAndMeaning on Etsy</span></div></div>
<div class="chip" style="background:{GO};color:{INK};z-index:6">funny mom sweatshirt</div>
<div id="caps"></div>
<script>
const D={D},$=s=>document.querySelector(s);
const an=(e,k)=>e.animate(k.map(([t,o,ez])=>({{offset:t/D,easing:ez||'linear',...o}})),{{duration:D,fill:'both'}});
const tx=v=>({{transform:`translateX(${{v}}px)`}}),ty=v=>({{transform:`translateY(${{v}}px)`}}),op=v=>({{opacity:v}}),io='cubic-bezier(.55,0,.25,1)',out='cubic-bezier(.15,.7,.3,1)';
// shutter: shut, rattles, up at 1.75 s, down again for the loop
an($('#shut'),[[0,ty(0)],[1450,ty(0)],[1520,ty(-14)],[1600,ty(0)],[1700,ty(0),io],[2150,ty(-830)],[8250,ty(-830),'cubic-bezier(.5,0,.9,.6)'],[8620,ty(0)],[8700,ty(-16)],[8780,ty(0)],[9000,ty(0)]]);
an($('#h1'),[[0,op(1)],[1800,op(1)],[1900,op(0)],[8420,op(0)],[8520,op(1)],[9000,op(1)]]);
an($('#h2'),[[0,op(0)],[1900,op(0)],[2000,op(1)],[5750,op(1)],[5830,op(0)],[9000,op(0)]]);
an($('#h3'),[[0,op(0)],[5830,op(0)],[5930,op(1)],[8330,op(1)],[8420,op(0)],[9000,op(0)]]);
an($('#big'),[[0,op(1)],[5750,op(1)],[5830,op(0)],[9000,op(0)]]); an($('#pair'),[[0,op(0)],[5750,op(0)],[5830,op(1)],[9000,op(1)]]);
an($('#end'),[[0,op(0)],[5850,op(0)],[5990,op(1)],[8330,op(1)],[8430,op(0)],[9000,op(0)]]);
const z=(s,y,r)=>({{transform:`scale(${{s}}) translateY(${{y}}px) rotate(${{r}}deg)`}});
an($('#big'),[[0,z(1,0,-1)],[2150,z(1,0,-1.2),'ease-in-out'],[3500,z(1.32,6,1),'ease-in-out'],[4600,z(1.46,6,-1),'ease-in-out'],[5750,z(1.3,6,1)],[9000,z(1,0,0)]]);
// requests slide in, get nudged twice, and are pulled back
const nud=(t,x)=>[[t,tx(x)],[t+170,tx(x+34)],[t+340,tx(x)]];
an($('#r1'),[[0,tx(170),out],[900,tx(560)],...nud(1150,560),...nud(1700,560),[2450,tx(560),'ease-in'],[2850,tx(-420)],[8300,tx(-420),out],[9000,tx(170)]]);
an($('#r2'),[[0,tx(-420)],[2850,tx(-420),out],[3300,tx(610)],...nud(3400,610),[3950,tx(610),'ease-in'],[4300,tx(-420)],[9000,tx(-420)]]);
an($('#r3'),[[0,tx(-420)],[4300,tx(-420),out],[4720,tx(560)],...nud(4800,560),...nud(5150,560),[5500,tx(560),'ease-in'],[5850,tx(-420)],[9000,tx(-420)]]);
document.querySelectorAll('.n').forEach((e,i)=>{{const a=[1900,2950,4400][i],b=[2950,4400,5900][i];an(e,[[0,{{opacity:0}}],[a,{{opacity:0,transform:'scale(1.9)'}}],[a+40,{{opacity:1,transform:'scale(1.9)'}}],[a+240,{{opacity:1,transform:'scale(1)'}}],[b-40,{{opacity:1,transform:'scale(1)'}}],[b,{{opacity:0}}],[9000,{{opacity:0}}]])}});
document.querySelectorAll('.cr').forEach(e=>{{const x=+e.dataset.x,y=+e.dataset.y;an(e,[[0,{{opacity:0}}],[3390,{{opacity:0,transform:'none'}}],[3420,{{opacity:1,transform:'none'}},'ease-out'],[3720,{{opacity:1,transform:`translate(${{x}}px,${{y}}px) rotate(120deg)`}},'ease-in'],[4050,{{opacity:1,transform:`translate(${{x*1.5}}px,90px) rotate(260deg)`}}],[4400,{{opacity:0,transform:`translate(${{x*1.5}}px,90px) rotate(260deg)`}}],[9000,{{opacity:0}}]])}});
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${{z-a}}ms ${{a}}ms both"><span>${{t}}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
