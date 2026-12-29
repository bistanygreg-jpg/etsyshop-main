# partyover: pure humor test (Mack, Dec 29) for Wed Dec 30, 7 PM. No product, price or shop name in the picture.
# New Year's Eve with kids: asleep 8:41, party 8:42, over 8:43. One drawn scene, one prop (the party blower that turns into a snore).
# Everything is drawn SVG. Writes video.tpl.html; captions come from vo.wav.json.
import os
H=os.path.dirname(os.path.abspath(__file__)); D=10400
P,E,K=4200,6350,8600   # party starts, party ends, kid appears
def person(id,x,hair,shirt,long):
    back=f'<path d="M-112 -20 Q-128 -170 0 -176 Q128 -170 112 -20 L124 {150 if long else -10} Q90 {170 if long else 10} 70 {120 if long else 0} H-70 Q-90 {170 if long else 10} -124 {150 if long else -10}Z" fill="{hair}"/>'
    fringe='<path d="M-104 -40 Q-100 -150 10 -150 Q104 -146 104 -40 Q60 -60 40 -108 Q-20 -50 -104 -40Z" fill="%s"/>'%hair if long else '<path d="M-106 -36 Q-116 -160 0 -162 Q116 -160 106 -36 Q92 -92 40 -98 Q-40 -104 -72 -88 Q-96 -76 -106 -36Z" fill="%s"/>'%hair
    beard='' if long else f'<path d="M-98 6 Q-94 104 0 110 Q94 104 98 6 Q70 40 44 34 Q0 18 -44 34 Q-70 40 -98 6Z" fill="{hair}"/>'
    return f'''<g transform="translate({x} 1010)"><g id="{id}b"><path d="M-190 420 Q-196 130 -60 112 H60 Q196 130 190 420Z" fill="{shirt}"/><rect x="-36" y="70" width="72" height="70" rx="26" fill="#d99b78"/>
<g class="arms" id="{id}a"><path d="M-150 210 Q-250 90 -226 -70" stroke="{shirt}" stroke-width="66" stroke-linecap="round" fill="none"/><circle cx="-226" cy="-100" r="40" fill="#E8B08C"/><path d="M150 210 Q250 90 226 -70" stroke="{shirt}" stroke-width="66" stroke-linecap="round" fill="none"/><circle cx="226" cy="-100" r="40" fill="#E8B08C"/></g>
<g id="{id}h">{back}<ellipse cx="0" cy="-10" rx="100" ry="112" fill="#E8B08C"/>{beard}{fringe}
<g class="open"><ellipse cx="-38" cy="-12" rx="13" ry="17" fill="#2b2118"/><ellipse cx="38" cy="-12" rx="13" ry="17" fill="#2b2118"/><circle cx="-34" cy="-18" r="5" fill="#fff"/><circle cx="42" cy="-18" r="5" fill="#fff"/></g>
<g class="shut" fill="none" stroke="#2b2118" stroke-width="8" stroke-linecap="round"><path d="M-56 -12 Q-38 4 -20 -12M20 -12 Q38 4 56 -12"/></g>
<g class="wide"><circle cx="-38" cy="-14" r="27" fill="#fff"/><circle cx="38" cy="-14" r="27" fill="#fff"/><circle cx="-38" cy="-14" r="10" fill="#2b2118"/><circle cx="38" cy="-14" r="10" fill="#2b2118"/></g>
<ellipse cx="-66" cy="26" rx="20" ry="12" fill="#e08b70" opacity=".6"/><ellipse cx="66" cy="26" rx="20" ry="12" fill="#e08b70" opacity=".6"/>
{'<g class="smile"><path d="M-28 46 Q0 74 28 46" fill="none" stroke="#7a2f25" stroke-width="9" stroke-linecap="round"/></g><g class="snoreM"><ellipse cx="0" cy="56" rx="17" ry="21" fill="#7a2f25"/></g>' if not long else '<circle cx="0" cy="52" r="13" fill="#7a2f25"/><g class="blow" transform="translate(6 54) rotate(-12)"><rect x="0" y="-9" width="66" height="18" rx="8" fill="#FBF6EC"/><g class="tube"><rect x="60" y="-19" width="250" height="38" rx="10" fill="#E4572E"/><path d="M90 -19V19M140 -19V19M190 -19V19M240 -19V19M288 -19V19" stroke="#FFD27A" stroke-width="13"/></g><g class="curl"><circle cx="0" cy="0" r="34" fill="#E4572E"/><circle cx="0" cy="0" r="20" fill="none" stroke="#FFD27A" stroke-width="9"/></g></g>'}
</g></g></g>'''
import random; random.seed(4)
conf=''.join(f'<i class="cf" style="left:{random.randint(20,1050)}px;width:{random.choice([18,24,30])}px;height:{random.choice([14,22,34])}px;background:{random.choice(["#FFD27A","#E4572E","#7FC8A9","#8EC3DF","#F4C9BC"])}" data-x="{random.randint(-190,190)}" data-t="{random.randint(0,420)}" data-u="{random.randint(330,900)}"></i>' for _ in range(70))
stars=''.join(f'<circle class="st" cx="{random.randint(120,440)}" cy="{random.randint(595,815)}" r="{random.choice([4,5,7])}" fill="#FFF3C9" style="animation-delay:-{random.randint(0,900)}ms"/>' for _ in range(13))
bulbs=''.join(f'<circle class="bulb" cx="{60+i*96}" cy="{530+34*(1-((i-5)/5.5)**2):.0f}" r="17" fill="{["#FFD27A","#E4572E","#7FC8A9","#8EC3DF"][i%4]}" style="animation-delay:-{i%4*160}ms"/>' for i in range(11))
page=f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,700&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css"><style>
body{{background:#1d2f4a}} .a{{position:absolute}}
.h{{position:absolute;left:30px;right:30px;text-align:center;font-family:Fraunces;font-weight:800;color:#FBF6EC;line-height:1}}
.l{{font-size:84px}} .t{{font:800 184px/1 Figtree;color:#FFD27A;letter-spacing:-4px;margin-top:-6px}} .t b{{font-weight:800;animation:blink 700ms infinite}}
.st{{animation:tw 900ms ease-in-out infinite alternate}} @keyframes tw{{from{{opacity:.25}}to{{opacity:1}}}}
.bulb{{animation:tw 640ms ease-in-out infinite alternate}}
.cf{{position:absolute;top:0;opacity:0;border-radius:4px}}
#tv{{inset:0;background:radial-gradient(circle at 50% 108%,rgba(142,195,223,.62),rgba(142,195,223,0) 62%);animation:fl 520ms ease-in-out infinite alternate}} @keyframes fl{{0%{{opacity:.35}}40%{{opacity:.9}}70%{{opacity:.5}}100%{{opacity:1}}}}
.zz{{position:absolute;font:800 90px Fraunces;color:#BFD9F2}}
svg *{{transform-box:view-box}}
</style></head><body data-duration="{D}">
<svg class="a" id="room" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0;transform-origin:50% 60%">
<rect width="1080" height="1920" fill="#27405f"/><g fill="#2b4768">{''.join(f'<rect x="{x}" width="54" height="1500"/>' for x in range(0,1080,108))}</g>
<g><rect x="90" y="560" width="380" height="290" rx="12" fill="#e9e2d2"/><rect x="110" y="580" width="340" height="250" fill="#101d33"/>{stars}<circle cx="380" cy="645" r="34" fill="#FFF3C9"/><circle cx="394" cy="635" r="30" fill="#101d33"/><path d="M280 580V830M110 705H450" stroke="#e9e2d2" stroke-width="14"/></g>
<g><rect x="710" y="560" width="270" height="700" fill="#e9e2d2"/><rect x="732" y="582" width="226" height="680" fill="#FFE3A3"/><g id="door"><rect x="732" y="582" width="226" height="680" fill="#8d6a4a"/><rect x="760" y="616" width="170" height="250" rx="8" fill="#7c5b3e"/><circle cx="938" cy="930" r="13" fill="#FFD27A"/></g></g>
<path d="M0 506 Q540 624 1080 506" stroke="#152238" stroke-width="6" fill="none"/>{bulbs}
<rect y="1430" width="1080" height="490" fill="#7a5638"/><path d="M0 1540H1080M0 1660H1080M0 1780H1080" stroke="#694a30" stroke-width="6"/>
<g id="kid" ><g transform="translate(540 900)"><path d="M-90 330 Q-96 90 0 84 Q96 90 90 330Z" fill="#7FC8A9"/><g fill="#fff"><circle cx="-40" cy="170" r="10"/><circle cx="36" cy="150" r="10"/><circle cx="0" cy="210" r="10"/></g><path d="M-92 -20 L-120 -84 L-66 -78 L-50 -130 L-8 -92 L30 -136 L52 -84 L112 -96 L92 -20Z" fill="#6b3f1d"/><circle r="92" cy="4" fill="#E8B08C"/><path d="M-90 -14 Q-80 -92 0 -92 Q80 -92 90 -14 Q40 -56 0 -50 Q-44 -56 -90 -14Z" fill="#6b3f1d"/><circle cx="-32" cy="6" r="14" fill="#2b2118"/><circle cx="32" cy="6" r="14" fill="#2b2118"/><circle cx="-27" cy="0" r="5" fill="#fff"/><circle cx="37" cy="0" r="5" fill="#fff"/><g id="kmouth"><ellipse cx="0" cy="48" rx="20" ry="15" fill="#7a2f25"/></g></g></g>
<rect x="60" y="1060" width="960" height="430" rx="90" fill="#a8503c"/><path d="M540 1080V1300" stroke="#8d3f2e" stroke-width="8"/>
<g id="folks">{person('m',335,'#7a4322','#5f8f7a',True)}{person('d',745,'#33251c','#c98b3c',False)}</g>
<rect x="0" y="1180" width="150" height="400" rx="66" fill="#b85a44"/><rect x="930" y="1180" width="150" height="400" rx="66" fill="#b85a44"/>
<g id="blanket"><path d="M112 1330 Q300 1262 540 1300 Q780 1262 968 1330 L992 1650 Q760 1692 540 1662 Q320 1692 88 1650Z" fill="#F4C9BC"/><path d="M106 1420 Q320 1352 540 1390 Q770 1352 976 1420M100 1510 Q320 1442 540 1480 Q770 1442 984 1510M96 1600 Q320 1532 540 1570 Q770 1532 988 1600" stroke="#e3a594" stroke-width="16" fill="none"/></g>
<g id="bowl"><g transform="translate(540 1330)"><g fill="#FFF3C9"><circle cx="-62" cy="-18" r="28"/><circle cx="-20" cy="-36" r="30"/><circle cx="26" cy="-34" r="30"/><circle cx="64" cy="-16" r="27"/></g><path d="M-104 -6 H104 Q92 92 0 94 Q-92 92 -104 -6Z" fill="#8EC3DF"/><path d="M-98 22H98" stroke="#fff" stroke-width="9"/></g></g>
</svg>
<div class="a" id="tv"></div><div class="a" id="dim" style="inset:0;background:#0a1426"></div><div class="a" id="flash" style="inset:0;background:#FFD27A"></div>
{conf}
<div class="zz" id="z1" style="left:860px;top:850px">z</div><div class="zz" id="z2" style="left:900px;top:850px;font-size:120px">z</div><div class="zz" id="z3" style="left:850px;top:850px;font-size:72px">z</div>
<div class="h" id="h1" style="top:248px"><div class="l">Kids asleep</div><div class="t">8<b>:</b>41</div></div>
<div class="h" id="h2" style="top:248px"><div class="l">Party starts</div><div class="t">8<b>:</b>42</div></div>
<div class="h" id="h3" style="top:248px"><div class="l">Party ends</div><div class="t">8<b>:</b>43</div></div>
<div class="h" id="h4" style="top:248px"><div class="l">“Is it next year yet?”</div><div class="t">8<b>:</b>44</div></div>
<div class="chip" style="background:#E4572E;color:#fff">new year’s eve with kids</div>
<div id="caps"></div>
<script>
const D={D},P={P},E={E},K={K},$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const an=(e,k)=>e.animate(k.map(([t,o,ez])=>({{offset:Math.min(1,t/D),easing:ez||'linear',...o}})),{{duration:D,fill:'both'}});
const op=v=>({{opacity:v}}),io='ease-in-out',tr=s=>({{transform:s}});
const show=(e,r)=>{{const k=[[0,op(r[0][0]==0?1:0)]];for(const[a,b]of r){{if(a>0)k.push([a-1,op(0)],[a,op(1)]);if(b<D)k.push([b-1,op(1)],[b,op(0)]);}}k.push([D,op(r.at(-1)[1]>=D?1:0)]);an(e,k)}};
const org=(s,o)=>$$(s).forEach(e=>e.style.transformOrigin=o);
// clock cards punch in
const card=(s,a,b)=>{{show($(s),[[a,b]]);if(a>0)an($(s),[[0,tr('scale(1)')],[a,tr('scale(1.4)'),'ease-out'],[a+170,tr('scale(.95)')],[a+280,tr('scale(1)')],[D,tr('scale(1)')]])}};
card('#h1',0,P-80);card('#h2',P-80,E-60);card('#h3',E-60,K+100);card('#h4',K+100,D);
// camera
an($('#room'),[[0,tr('scale(1.02)'),io],[P-100,tr('scale(1.1)'),io],[P+150,tr('scale(1.0)'),io],[E,tr('scale(1.04)'),io],[K,tr('scale(1.13)'),io],[K+250,tr('scale(1.04)'),io],[D,tr('scale(1.02)')]]);
// door eases shut on frame 1, opens a crack of light behind the kid
org('#door','732px 900px');an($('#door'),[[0,tr('scaleX(.45)'),io],[900,tr('scaleX(1)')],[K-250,tr('scaleX(1)'),io],[K+150,tr('scaleX(.3)')],[D-300,tr('scaleX(.36)')],[D,tr('scaleX(.45)')]]);
// both drop onto the couch, whisper, party, sag into each other, jolt awake
const Y=(y,r=0,x=0)=>tr(`translate(${{x}}px,${{y}}px) rotate(${{r}}deg)`);
const body=(id,s)=>{{org('#'+id+'b','0px 400px');org('#'+id+'h','0px 90px');
 const k=[[0,Y(-70),'ease-in'],[230,Y(26),'ease-out'],[430,Y(-12),io],[620,Y(0),io]];
 for(let t=620,i=0;t<P-300;t+=430,i++)k.push([t+215,Y(-9,s*2),io],[Math.min(t+430,P-250),Y(0,-s),io]);
 k.push([P-60,Y(28),'ease-out']);for(let t=P,i=0;t<E-250;t+=260,i++)k.push([t+130,Y(-46,(i%2?1:-1)*4),io],[t+260,Y(4,0),io]);
 k.push([E+120,Y(30,s*6,s*20),io]);for(let t=E+120;t<K-500;t+=900)k.push([t+450,Y(16,s*6,s*20),io],[t+900,Y(34,s*7,s*20),io]);
 k.push([K+60,Y(30,s*7,s*20),'ease-out'],[K+190,Y(-60,0),io],[K+400,Y(6,0),io]);for(let t=K+400;t<D-500;t+=300)k.push([t+150,Y(-7,s),io],[t+300,Y(3,-s),io]);
 k.push([D,Y(-70)]);k.sort((a,b)=>a[0]-b[0]);an($('#'+id+'b'),k);
 const h=[[0,Y(0,s*4),io],[700,Y(0,s*13),io],[1500,Y(0,s*5),io],[2300,Y(0,s*13),io],[P-80,Y(0,0),io],[P+300,Y(0,-s*8),io],[P+800,Y(0,s*8),io],[P+1300,Y(0,-s*8),io],[E-250,Y(0,0),io],[E+200,Y(16,s*24),io],[E+1000,Y(8,s*21),io],[K,Y(18,s*25),'ease-out'],[K+190,Y(-6,-s*4),io],[K+800,Y(0,s*5),io],[D,Y(0,s*4)]];an($('#'+id+'h'),h)}};
body('m',1);body('d',-1);
$$('.arms').forEach(e=>show(e,[[P,E-120]]));
$$('.open').forEach(e=>show(e,[[0,E-60],[D-160,D]]));$$('.shut').forEach(e=>show(e,[[E-60,K+90]]));$$('.wide').forEach(e=>show(e,[[K+90,D-160]]));
show($('.smile'),[[0,E-60]]);show($('.snoreM'),[[E-60,D]]);
org('.snoreM','0px 56px');an($('.snoreM'),[[0,tr('scale(1)')],[E,tr('scale(.5)'),io],[E+450,tr('scale(1.3)'),io],[E+900,tr('scale(.5)'),io],[E+1350,tr('scale(1.3)'),io],[E+1800,tr('scale(.5)'),io],[K+100,tr('scale(1.2)')],[D,tr('scale(1)')]]);
// blower: little test toots, full blasts at the party, one long snore, a startled toot
const bl=[[0,.12],[260,.45],[520,.12],[1500,.12],[1700,.3],[1900,.12],[P-60,.1],[P+110,1],[P+430,.95],[P+560,.12],[P+720,1],[P+1040,.95],[P+1170,.12],[P+1330,1],[P+1750,.95],[E-150,.12],[E+200,.12],[E+900,.62],[E+1250,.14],[E+1950,.66],[K+60,.2],[K+190,1],[K+520,.95],[K+700,.12],[K+1300,.2],[D,.12]];
org('.tube','60px 0px');an($('.tube'),bl.map(([t,v])=>[t,tr(`scaleX(${{v}})`),io]));an($('.curl'),bl.map(([t,v])=>[t,tr(`translateX(${{60+250*v}}px) rotate(${{-v*720}}deg)`),io]));
an($('#bowl'),[[0,Y(-50),'ease-in'],[260,Y(8),io],[460,Y(0)],[P,Y(0),io],[P+200,Y(-34,5),io],[P+420,Y(0),io],[P+1000,Y(-26,-5),io],[P+1250,Y(0),io],[E,Y(0),io],[E+900,Y(8,2),io],[K,Y(4,-2)],[K+190,Y(-60,4),io],[K+420,Y(0)],[D-200,Y(0),io],[D,Y(-50)]]);$('#bowl').style.transformOrigin='540px 1360px';
$('#blanket').style.transformOrigin='540px 1650px';const bk=[[0,tr('scaleY(1.05)')],[250,tr('scaleY(.95)'),io],[500,tr('scaleY(1)'),io]];for(let t=500;t<D-500;t+=700)bk.push([t+350,tr('scaleY(1.035)'),io],[t+700,tr('scaleY(1)'),io]);bk.push([D,tr('scaleY(1.05)')]);an($('#blanket'),bk.filter(k=>k[0]<=D));
an($('#kid'),[[0,Y(360)],[K-20,Y(360),'ease-out'],[K+200,Y(-46),io],[K+360,Y(-20),io],[K+700,Y(-34,3),io],[K+1050,Y(-20,-3),io],[K+1400,Y(-32,2),io],[D-330,Y(-24),'ease-in'],[D-60,Y(360)],[D,Y(360)]]);$('#kid').style.transformOrigin='540px 1200px';
org('#kmouth','0px 48px');an($('#kmouth'),[...Array(30)].map((_,i)=>[i*D/29,tr(`scaleY(${{i%2?1.1:.35}})`),io]));
// light
an($('#dim'),[[0,op(.12)],[P-60,op(.2)],[P,op(0)],[E-200,op(0)],[E+150,op(.42)],[K,op(.42)],[K+180,op(.1)],[D,op(.12)]]);
an($('#flash'),[[0,op(0)],[P-20,op(0)],[P+40,op(.6)],[P+260,op(0)],[D,op(0)]]);
$$('.cf').forEach((e,i)=>{{const x=+e.dataset.x,t=P+ +e.dataset.t,u=+e.dataset.u;e.style.zIndex=0;an(e,[[0,{{opacity:0,transform:'translate(0,1250px)'}}],[t,{{opacity:0,transform:'translate(0,1250px)'}},'ease-out'],[t+30,{{opacity:1,transform:'translate(0,1200px)'}},'ease-out'],[t+520,{{opacity:1,transform:`translate(${{x}}px,${{u}}px) rotate(${{x*3}}deg)`}},'ease-in'],[t+2700+i*9,{{opacity:1,transform:`translate(${{x*1.3}}px,1760px) rotate(${{x*9}}deg)`}}],[t+2900+i*9,{{opacity:0,transform:`translate(${{x*1.3}}px,1790px) rotate(${{x*9}}deg)`}}],[D,{{opacity:0,transform:'translate(0,1250px)'}}]])}});
['#z1','#z2','#z3'].forEach((s,i)=>{{const a=E+250+i*430;an($(s),[[0,op(0)],[a,{{opacity:0,transform:'translate(0,0)'}}],[a+200,{{opacity:1,transform:'translate(20px,-50px) rotate(8deg)'}}],[a+1050,{{opacity:0,transform:'translate(70px,-250px) rotate(-10deg)'}}],[D,op(0)]])}});
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>[a,z,t.replace('eight forty-one','8:41').replace('eight forty-two','8:42').replace('Eight forty-three','8:43')]).map(([a,z,t])=>`<div class="cap" style="animation:show ${{z-a}}ms ${{a}}ms both"><span>${{t}}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
