# morningwalk v2 (Dec 24): tee on screen from 3 s, "Find MilestoneAndMeaning on Etsy" instead of link in bio, loops. 9.8 s. Writes video.tpl.html.
import os
H=os.path.dirname(os.path.abspath(__file__))
rays=''.join(f'<i style="transform:rotate({a}deg) translateY(-270px)"></i>' for a in range(0,360,30))
def s1(live):
    a=lambda x: f'animation:{x}' if live else ''
    return f'''<div class="sun" style="{a('rise 2800ms both') or 'top:900px'}"><div class="rays">{rays}</div></div>
 <div class="h" style="position:absolute;top:250px;left:40px;right:40px;font-size:118px;{a('settle 420ms both') or 'transform:scale(1.1)'}">Resolution:<br>walk every<br>morning.</div>
 <div class="todo" style="white-space:nowrap;overflow:hidden;border-right:8px solid #F2B84B;{a('type 1500ms 300ms steps(15) both') or 'width:0'}">☐ 6:00 AM walk</div>'''
feet=lambda ms:f'<div class="ft" style="left:210px;animation:step {ms}ms infinite alternate">👟</div><div class="ft" style="left:350px;animation:step {ms}ms infinite alternate-reverse">👟</div>'
page='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,600&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css">
<style>
body,.bg{background:radial-gradient(circle at 50% 30%,#2f6a7a 0%,#1d4a58 70%)}
.h{font-family:Fraunces;font-weight:800;color:#fff;text-align:center;line-height:1.04;text-shadow:0 4px 18px rgba(0,0,0,.3)}
.g{color:#F2B84B;font-style:italic}
.ph{position:absolute}.ph img{width:100%;display:block;filter:drop-shadow(0 26px 30px rgba(0,0,0,.4))}
.sun{position:absolute;left:340px;width:400px;height:400px;border-radius:50%;background:#F2B84B;box-shadow:0 0 120px #F2B84B88}
.rays{position:absolute;inset:0;animation:spin 7000ms linear infinite}
.rays i{position:absolute;left:190px;top:165px;width:20px;height:70px;border-radius:10px;background:#F2B84B}
.todo{position:absolute;left:180px;top:1330px;font:800 78px/1.25 Figtree;color:#fff;background:#14363f;border-radius:14px;padding:4px 0 4px 14px;width:720px}
.ft{position:absolute;top:640px;font-size:120px}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes rise{from{top:900px}to{top:740px}}
@keyframes settle{from{transform:scale(1.1)}to{transform:scale(1)}}
@keyframes type{from{width:0}to{width:720px}}
@keyframes win{0%{opacity:0}1%,99%{opacity:1}100%{opacity:0}}
@keyframes cut{0%,99%{opacity:1}100%{opacity:0}}
@keyframes walk{from{transform:translateX(-620px)}to{transform:translateX(330px)}}
@keyframes drag{from{transform:translateX(-120px)}to{transform:translateX(370px)}}
@keyframes hop{from{transform:translateY(0) rotate(-3deg)}to{transform:translateY(-34px) rotate(3deg)}}
@keyframes tug{from{transform:rotate(9deg) translateX(0)}to{transform:rotate(15deg) translateX(26px)}}
@keyframes step{from{transform:translateY(0) rotate(0) scaleX(-1)}to{transform:translateY(-46px) rotate(-18deg) scaleX(-1)}}
@keyframes loopin{from{transform:translateY(1920px)}to{transform:none}}
</style></head>
<body data-duration="9800">
<div class="sc" style="animation:cut 2930ms both">'''+s1(1)+'''</div>
<div class="sc" style="animation:win 2370ms 2880ms both">
 <div class="h" style="position:absolute;top:250px;left:20px;right:20px;font-size:140px;animation:punch 420ms 2880ms both">Day one.<br><span class="g" style="font-size:100px">Very confident.</span></div>
 <div class="ph" style="left:70px;top:620px;width:680px;height:780px;animation:walk 2300ms 2880ms cubic-bezier(.1,.7,.5,1) both"><div style="animation:hop 260ms infinite alternate"><img src="../assets/mw-back-cut.png"></div>'''+feet(260)+'''</div>
</div>
<div class="sc" style="animation:win 2500ms 5200ms both">
 <div class="h" style="position:absolute;top:250px;left:20px;right:20px;font-size:140px;animation:punch 420ms 5200ms both">Day four.<br><span class="g" style="font-size:88px">The dog is walking me.</span></div>
 <div class="ph" style="left:20px;top:620px;width:680px;height:780px;animation:drag 2600ms 5200ms linear both">
  <svg style="position:absolute;left:560px;top:180px;overflow:visible" width="900" height="200"><path d="M0 140 L900 60" stroke="#F2B84B" stroke-width="16" stroke-linecap="round"/><circle cx="0" cy="140" r="26" fill="none" stroke="#F2B84B" stroke-width="14"/></svg>
  <div style="transform-origin:50% 100%;animation:tug 180ms infinite alternate"><img src="../assets/mw-back-cut.png"></div>'''+feet(130)+'''</div>
</div>
<div class="sc" style="animation:win 2300ms 7680ms both">
 <div class="h" style="position:absolute;top:250px;left:20px;right:20px;font-size:98px;animation:punch 380ms 7680ms both">Morning Walk Club</div>
 <div class="ph" style="left:140px;top:380px;width:800px;animation:up 300ms 7680ms both, drift 1700ms 8200ms ease-in-out infinite"><img src="../assets/mw-back-cut.png"></div>
 <div style="position:absolute;top:1255px;left:0;right:0;text-align:center;font:800 50px Figtree;color:#fff;animation:up 350ms 7900ms both">Comfort Colors tee · from $28.99</div>
 <div style="position:absolute;top:1345px;left:0;right:0;text-align:center;animation:up 350ms 8000ms both"><span class="cta" style="background:#F2B84B;color:#14363f;font-size:49px">Find MilestoneAndMeaning on Etsy</span></div>
</div>
<div class="chip" style="background:#F2B84B;color:#1d4a58;z-index:6">new year resolution gift</div>
<div id="caps"></div>
<div class="bg" style="position:absolute;inset:0;z-index:9;transform:translateY(1920px);animation:loopin 380ms 9400ms cubic-bezier(.2,.8,.3,1) both"><div class="chip" style="background:#F2B84B;color:#1d4a58">new year resolution gift</div>'''+s1(0)+'''</div>
<script>
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${z-a}ms ${a}ms both"><span>${t}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
