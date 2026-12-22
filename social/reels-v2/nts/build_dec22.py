# Dec 22 build-ahead: nye-early (Sat Dec 26) from the nyefill template (6 pages, full price),
# and hundredday (teacher tee, on hold until the Etsy listing is live). Render with nts/render_all.sh.
import json,os,re
H=os.path.dirname(os.path.abspath(__file__))+'/..'
T=open(H+'/nyefill/video.tpl.html').read()
def rep(s,a,b):
    assert a in s,a; return s.replace(a,b,1)
def vo(d,lines): json.dump({"length":12.0,"exaggeration":0.8,"cfg":0.35,"lines":lines},open(f"{H}/{d}/vo.json",'w'))

s=T
s=rep(s,'>new years eve kids</div>','>new years eve with kids</div>')
s=rep(s,'12 pages print.','6 pages print.')
s=rep(s,'Hats, crowns, <i style="font-style:italic;color:#FFD27A">countdown.</i>','Bingo. <i style="font-style:italic;color:#FFD27A">A certificate.</i>')
s=rep(s,'nye-hats.jpg','nye-bingo.jpg')
s=rep(s,'left:320px;top:300px;width:440px;animation:up 450ms 8200ms both','left:190px;top:300px;width:700px;animation:up 450ms 8200ms both')
s=rep(s,'src="../assets/nye-bags.jpg"','src="../assets/nye-inside.jpg" style="border-radius:14px"')
s=rep(s,'<span class="strike">$5.99</span> <span style="color:#FFD27A">$4.79</span>','<span style="color:#FFD27A">$5.99</span>')
s=rep(s,'20% off printables · through Dec 23<br>12 fillable pages · instant download','6 fillable pages · instant download<br>nothing ships')
open(H+'/nye-early/video.tpl.html','w').write(s)
vo('nye-early',[[0.1,"New Year's Eve with kids? Midnight is at eight."],[3.1,"Type their names. Six pages print."],[5.8,"Bingo, and a stayed-up certificate."],[8.3,"Instant download. Find us on Etsy!"]])

head=T.split('<style>')[0]
tally=''.join(f'<svg viewBox="0 0 110 100" style="width:150px;animation:punch 300ms {350+i*105}ms both"><path d="M15 8V92M38 8V92M61 8V92M84 8V92M2 76L100 22" stroke="#FFD27A" stroke-width="9" stroke-linecap="round" fill="none"/></svg>' for i in range(20))
page=head+'''<style>
body{background:radial-gradient(circle at 50% 35%,#2f5a44 0%,#17301f 72%)}
.h{font-family:Fraunces;font-weight:800;color:#fff;text-align:center;line-height:1.04;text-shadow:0 4px 18px rgba(0,0,0,.35)}
.ph{position:absolute}.ph img{width:100%;display:block;filter:drop-shadow(0 30px 34px rgba(0,0,0,.45))}
.g{color:#FFD27A;font-style:italic}
@keyframes zoom{from{transform:scale(1)}to{transform:scale(1.16)}}
@keyframes rise{from{transform:translateY(700px) rotate(8deg);opacity:0}to{transform:translateY(0) rotate(0);opacity:1}}
</style></head>
<body data-duration="12000">
<div class="chip" style="opacity:0;animation:show 8100ms 0ms both;background:#FFD27A;color:#17301f">100th day of school shirt</div>
<div class="sc" style="animation:show 3000ms both">
 <div class="h" style="position:absolute;top:270px;left:40px;right:40px;font-size:112px;animation:punch 600ms both">Wait. Day 100<br><span class="g">is coming.</span></div>
 <div style="position:absolute;left:135px;top:640px;width:810px;display:grid;grid-template-columns:repeat(5,150px);gap:34px 15px">'''+tally+'''</div>
</div>
<div class="sc" style="animation:show 2600ms 3000ms both">
 <div class="h" style="position:absolute;top:260px;left:40px;right:40px;font-size:96px;animation:punch 500ms 3000ms both">100 tally marks.<br><span class="g">On the back.</span></div>
 <div class="ph" style="left:110px;top:520px;width:860px;animation:rise 600ms 3000ms both, drift 2400ms 3600ms ease-in-out infinite"><img src="../assets/hd-back-cut.png"></div>
</div>
<div class="sc" style="animation:show 2700ms 5500ms both">
 <div class="h" style="position:absolute;top:260px;left:40px;right:40px;font-size:96px;z-index:3;animation:punch 500ms 5500ms both">Counted<br><span class="g">every one.</span></div>
 <div class="ph" style="left:20px;top:600px;width:1040px;transform-origin:50% 30%;animation:zoom 2700ms 5500ms linear both"><img src="../assets/hd-back-cut.png"></div>
</div>
<div class="sc" style="animation:inLast 400ms 8100ms both">
 <div class="h" style="position:absolute;top:170px;left:40px;right:40px;font-size:88px;animation:up 400ms 8100ms both">Hundred Day Club tee</div>
 <div class="ph" style="left:20px;top:370px;width:600px;animation:up 450ms 8200ms both, drift 3200ms 8700ms ease-in-out infinite"><img src="../assets/hd-front-cut.png"></div>
 <div class="ph" style="left:470px;top:430px;width:600px;animation:up 450ms 8350ms both, drift 2700ms 8900ms ease-in-out infinite reverse"><img src="../assets/hd-back-cut.png"></div>
 <div style="position:absolute;top:1085px;left:0;right:0;text-align:center;font:800 52px Figtree;color:#fff;animation:up 400ms 8400ms both">Comfort Colors · front + back · $28.99</div>
 <div style="position:absolute;top:1170px;left:0;right:0;text-align:center;font:600 46px Figtree;color:#FFD27A;animation:up 400ms 8500ms both">made to order · order in January</div>
 <div style="position:absolute;top:1290px;left:0;right:0;text-align:center;animation:up 400ms 8700ms both"><span class="cta" style="background:#FFD27A;color:#17301f;font-size:52px">Find MilestoneAndMeaning on Etsy</span></div>
</div>
<div id="caps"></div>
<script>
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${z-a}ms ${a}ms both"><span>${t}</span></div>`).join('');
</script></body></html>
'''
open(H+'/hundredday/video.tpl.html','w').write(page)
vo('hundredday',[[0.1,"Wait, wait! Got your hundredth day of school shirt?"],[3.1,"A hundred tally marks, right on the back."],[5.7,"Because you counted every single one."],[8.3,"It's made to order. Find us on Etsy!"]])
