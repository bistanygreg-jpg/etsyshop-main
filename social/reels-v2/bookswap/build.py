# bookswap: payoff-first test (Reach rec, Dec 23). 8 s. Writes video.tpl.html and vo.json; render with nts/render_all.sh (IDS=bookswap).
import json,os,random
H=os.path.dirname(os.path.abspath(__file__)); D=8000
random.seed(4)
cols=['#8D1B1B','#204D39','#C9A24A','#EBE2D1','#5B7C99','#B5654A','#6B4E71','#D9B08C']
def book(x,w,h,c,base): 
    band='#FFD27A' if c not in('#C9A24A','#EBE2D1','#D9B08C') else '#2E3A59'
    return f'<div class="bk" style="left:{x}px;width:{w}px;height:{h}px;bottom:{base}px;background-color:{c};animation:sway {900+random.randint(0,700)}ms {-random.randint(0,900)}ms ease-in-out infinite alternate"><i style="background:{band}"></i><i style="background:{band};top:auto;bottom:34px"></i></div>'
def row(gap,base):
    x=30;out='';k=random.randint(0,7)
    while x<1010:
        w=random.choice([62,74,86,98])
        if gap and x<gap[1] and x+w>gap[0]: x=gap[1]; continue
        if x+w>1050: break
        out+=book(x,w,random.randint(300,400),cols[k%8],base); x+=w+4; k+=1
    return out
shelf=f'''<div class="row" style="top:800px">{row((480,612),0)}
 <div class="hero"><div class="bk" style="left:0;width:118px;height:390px;bottom:0;background-color:#FFD27A"><i style="background:#2E3A59"></i><i style="background:#2E3A59;top:auto;bottom:34px"></i><b>BORROWED</b></div></div></div>
<div class="plank" style="top:1220px"></div>'''
months=['MARCH','MAY','JULY','SEPTEMBER','NOVEMBER']
tick=''.join(f'<span style="animation:tk 440ms {i*440}ms steps(1) forwards{"" if i<4 else ";animation-duration:900ms"}">still borrowed: {m}</span>' for i,m in enumerate(months))
def head(anim): return f'<div class="h" style="position:absolute;top:255px;left:30px;right:30px;font-size:134px;{anim}">Return policy:<br><span class="g" style="display:inline-block;font-size:182px;animation:wig 620ms ease-in-out infinite alternate">eventually.</span></div>'
page='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,600&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css">
<style>
body{background:radial-gradient(circle at 50% 35%,#3d4c74 0%,#1d2540 75%)}
.h{font-family:Fraunces;font-weight:800;color:#fff;text-align:center;line-height:1.02;text-shadow:0 4px 18px rgba(0,0,0,.35)}
.g{color:#FFD27A;font-style:italic}
.row{position:absolute;left:0;right:0;height:420px}
.bk{position:absolute;border-radius:8px 8px 3px 3px;background-image:linear-gradient(90deg,rgba(255,255,255,.22),rgba(0,0,0,.0) 30%,rgba(0,0,0,.28));transform-origin:50% 100%}
.bk i{position:absolute;left:0;right:0;top:34px;height:12px}
.bk b{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-90deg);font:800 44px Figtree;color:#2E3A59;letter-spacing:2px}
.hero{position:absolute;left:487px;bottom:0;width:118px;height:390px;z-index:4;animation:slide 3000ms both}
.plank{position:absolute;left:0;right:0;height:34px;background:linear-gradient(#a9764a,#74492a);box-shadow:0 18px 26px rgba(0,0,0,.4)}
.due{position:absolute;top:705px;left:0;right:0;height:80px;text-align:center;font:800 50px Figtree;color:#fff}
.due span{position:absolute;left:0;right:0;opacity:0}
.ph{position:absolute}.ph img{width:100%;display:block;filter:drop-shadow(0 30px 34px rgba(0,0,0,.45))}
@keyframes sway{from{transform:rotate(-.9deg)}to{transform:rotate(.9deg)}}
@keyframes wig{from{transform:rotate(-2.2deg) scale(1)}to{transform:rotate(1.6deg) scale(1.045)}}
@keyframes settle{from{transform:scale(1.13)}to{transform:scale(1)}}
@keyframes slide{0%{transform:translate(170px,330px) rotate(14deg)}22%{transform:translate(20px,-70px) rotate(5deg)}36%{transform:translate(60px,60px) rotate(10deg)}55%{transform:translate(10px,-100px) rotate(3deg)}68%{transform:translate(40px,-20px) rotate(7deg)}88%,100%{transform:translate(0,0) rotate(0)}}
@keyframes tk{0%{opacity:1}100%{opacity:0}}
@keyframes win{0%{opacity:0}1%,99%{opacity:1}100%{opacity:0}}
@keyframes hide{0%,99%{opacity:1}100%{opacity:0}}
@keyframes rise{from{transform:translateY(1100px) rotate(9deg)}to{transform:translateY(0) rotate(0)}}
@keyframes zoomline{0%{transform:scale(1)}30%{transform:scale(1.02)}100%{transform:scale(1.34)}}
@keyframes loopin{from{transform:translateY(1920px)}to{transform:translateY(0)}}
</style></head>
<body data-duration="__D__">
<div class="sc" style="opacity:1;animation:hide 3000ms both">
 '''+head('animation:settle 420ms both')+'''
 <div class="due">'''+tick+'''</div>'''+shelf+'''
</div>
<div class="sc" style="animation:win 2450ms 2800ms both">
 <div class="h" style="position:absolute;top:255px;left:40px;right:40px;font-size:108px;z-index:3;animation:punch 420ms 2950ms both">It's in writing.<br><span class="g">On the front.</span></div>
 <div class="ph" style="left:40px;top:560px;width:1000px;animation:rise 480ms 2800ms cubic-bezier(.2,.9,.3,1.1) both"><div style="transform-origin:50% 0;animation:zoomline 2300ms 3000ms ease-in-out both"><img src="../assets/bs-sand-cut.png"></div></div>
</div>
<div class="sc" style="animation:inLast 260ms 5250ms both">
 <div class="h" style="position:absolute;top:250px;left:40px;right:40px;font-size:100px;animation:up 350ms 5250ms both">Book Swap Society</div>
 <div class="ph" style="left:395px;top:420px;width:640px;animation:up 380ms 5300ms both, drift 1900ms 5700ms ease-in-out infinite reverse"><img src="../assets/bs-blue-cut.png"></div>
 <div class="ph" style="left:35px;top:520px;width:680px;animation:up 380ms 5400ms both, drift 1700ms 5800ms ease-in-out infinite"><img src="../assets/bs-sand-cut.png"></div>
 <div style="position:absolute;top:1190px;left:0;right:0;text-align:center;font:800 52px Figtree;color:#fff;animation:up 350ms 5500ms both">crewneck · front print · from $28.99</div>
 <div style="position:absolute;top:1290px;left:0;right:0;text-align:center;animation:up 350ms 5600ms both"><span class="cta" style="background:#FFD27A;color:#1d2540;font-size:49px">Find MilestoneAndMeaning on Etsy</span></div>
</div>
<div class="chip" style="background:#FFD27A;color:#1d2540;z-index:6;animation:hide 5200ms both">book club sweatshirt</div>
<div id="caps"></div>
<div style="position:absolute;inset:0;z-index:9;background:radial-gradient(circle at 50% 35%,#3d4c74 0%,#1d2540 75%);transform:translateY(1920px);animation:loopin 380ms 7600ms cubic-bezier(.2,.8,.3,1) both">
 <div class="chip" style="background:#FFD27A;color:#1d2540">book club sweatshirt</div>'''+head('transform:scale(1.13)')+shelf.replace('class="hero"','class="hero" style="animation:none;transform:translate(170px,330px) rotate(14deg)"')+'''
</div>
<script>
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="animation:show ${z-a}ms ${a}ms both"><span>${t}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page.replace('__D__',str(D)))
json.dump({"length":8.0,"exaggeration":0.8,"cfg":0.35,"lines":[[0.1,"Book club sweatshirt. Return policy: eventually."],[3.1,"It's in writing. On the front."],[5.3,"Find us on Etsy!"]]},open(H+'/vo.json','w'))
