# loveletters: Love Letter Society + Keeper pair, payoff-first (Reach rec, Dec 24). 8.4 s. Writes video.tpl.html.
import os
H=os.path.dirname(os.path.abspath(__file__))
P=1400  # loop period: 8400/1400 is whole, so the last frame matches the first
env='<svg viewBox="0 0 200 136"><rect x="3" y="3" width="194" height="130" rx="8" fill="#FBF6EC" stroke="#B9862F" stroke-width="5"/><path d="M6 8 L100 82 L194 8" fill="none" stroke="#B9862F" stroke-width="5"/><path d="M100 104 C70 82 80 62 100 76 C120 62 130 82 100 104Z" fill="#8D1B1B"/></svg>'
envs=''.join(f'<div class="env" style="animation-delay:{-i*P//5}ms">{env}</div>' for i in range(5))
s1=f'''<div class="h hook"><span class="w1">One wrote.</span><br><span class="g w2">One kept.</span></div>
 <div class="boxback"></div>{envs}
 <div class="box"><b>every letter</b></div>'''
page='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,600&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css">
<style>
body,.bg{background:radial-gradient(circle at 50% 35%,#8a2333 0%,#4c0e1a 78%)}
.h{font-family:Fraunces;font-weight:800;color:#fff;text-align:center;line-height:1.06;text-shadow:0 4px 18px rgba(0,0,0,.35)}
.g{color:#FFD27A;font-style:italic}
.hook{position:absolute;top:255px;left:20px;right:20px;font-size:172px}
.hook span{display:inline-block}
.w1{animation:wig 700ms ease-in-out infinite alternate}.w2{animation:wig 700ms ease-in-out infinite alternate-reverse}
.env{position:absolute;left:0;top:0;width:210px;z-index:2;animation:fly 1400ms linear infinite;filter:drop-shadow(0 12px 14px rgba(0,0,0,.35))}
@keyframes fly{0%{transform:translate(-230px,930px) rotate(-30deg)}30%{transform:translate(70px,760px) rotate(-12deg)}55%{transform:translate(290px,745px) rotate(8deg)}78%{transform:translate(425px,880px) rotate(20deg)}100%{transform:translate(435px,1190px) rotate(8deg)}}
.boxback{position:absolute;left:245px;top:1090px;width:590px;height:80px;background:#7a5330;border-radius:10px 10px 0 0}
.box{position:absolute;left:220px;top:1140px;width:640px;height:300px;z-index:3;border-radius:8px 8px 14px 14px;background:linear-gradient(#d3a36d,#b27f49);box-shadow:0 30px 40px rgba(0,0,0,.45);border-top:26px solid #e0b680}
.box b{position:absolute;left:135px;right:135px;top:85px;height:96px;background:#FBF6EC;color:#8D1B1B;font:italic 600 58px/90px Fraunces;text-align:center;border-radius:8px}
.ph{position:absolute}.ph img{width:100%;display:block;filter:drop-shadow(0 28px 32px rgba(0,0,0,.45))}
@keyframes wig{from{transform:rotate(-1.6deg) scale(1)}to{transform:rotate(1.4deg) scale(1.04)}}
@keyframes win{0%{opacity:0}1%,99%{opacity:1}100%{opacity:0}}
@keyframes cut{0%,99%{opacity:1}100%{opacity:0}}
@keyframes riseL{from{transform:translate(-300px,1000px) rotate(-12deg)}to{transform:none}}
@keyframes riseR{from{transform:translate(300px,1000px) rotate(12deg)}to{transform:none}}
@keyframes zoom{from{transform:scale(1)}to{transform:scale(1.13)}}
@keyframes loopin{from{transform:translateY(1920px)}to{transform:none}}
</style></head>
<body data-duration="8400">
<div class="sc" style="animation:cut 2250ms both">'''+s1+'''</div>
<div class="sc" style="animation:win 1850ms 2200ms both">
 <div class="h" style="position:absolute;top:255px;left:20px;right:20px;font-size:172px;animation:punch 380ms 2200ms both">One wrote.</div>
 <div class="ph" style="left:50px;top:500px;width:980px;animation:riseL 420ms 2200ms cubic-bezier(.2,.9,.3,1.1) both"><div style="transform-origin:50% 25%;animation:zoom 1500ms 2550ms both"><img src="../assets/ll-society-cut.png"></div></div>
</div>
<div class="sc" style="animation:win 1850ms 4000ms both">
 <div class="h g" style="position:absolute;top:255px;left:20px;right:20px;font-size:172px;animation:punch 380ms 4000ms both">One kept.</div>
 <div class="ph" style="left:50px;top:500px;width:980px;animation:riseR 420ms 4000ms cubic-bezier(.2,.9,.3,1.1) both"><div style="transform-origin:50% 25%;animation:zoom 1500ms 4350ms both"><img src="../assets/ll-keeper-cut.png"></div></div>
</div>
<div class="sc" style="animation:inLast 260ms 5800ms both">
 <div class="h" style="position:absolute;top:255px;left:20px;right:20px;font-size:82px;animation:up 350ms 5800ms both">Love Letter Society<br><span class="g">+ Love Letter Keeper</span></div>
 <div class="ph" style="left:20px;top:490px;width:600px;animation:up 380ms 5850ms both, drift 1700ms 6250ms ease-in-out infinite"><img src="../assets/ll-society-cut.png"></div>
 <div class="ph" style="left:465px;top:590px;width:600px;animation:up 380ms 5950ms both, drift 1900ms 6350ms ease-in-out infinite reverse"><img src="../assets/ll-keeper-cut.png"></div>
 <div style="position:absolute;top:1245px;left:0;right:0;text-align:center;font:800 50px Figtree;color:#fff;animation:up 350ms 6000ms both">sold separately · from $28.99 each</div>
 <div style="position:absolute;top:1345px;left:0;right:0;text-align:center;animation:up 350ms 6100ms both"><span class="cta" style="background:#FFD27A;color:#4c0e1a;font-size:49px">Find MilestoneAndMeaning on Etsy</span></div>
</div>
<div class="chip" style="background:#FFD27A;color:#4c0e1a;z-index:6;">valentine shirts for couples</div>
<div id="caps"></div>
<div class="bg" style="position:absolute;inset:0;z-index:9;transform:translateY(1920px);animation:loopin 380ms 8000ms cubic-bezier(.2,.8,.3,1) both"><div class="chip" style="background:#FFD27A;color:#4c0e1a">valentine shirts for couples</div>'''+s1+'''</div>
<script>
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${z-a}ms ${a}ms both"><span>${t}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
