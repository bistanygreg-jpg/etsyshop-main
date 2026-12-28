# nye-today: "Kids' New Year's Eve party. Planned today." (Reach rec, Dec 25). 9.0 s, loops. Writes video.tpl.html + vo.json.
# Pages are crops of the real 6-page listing photo (listings/nye-kit-photos/02.jpg). The 7:00 label shows another typed activity (the field is fillable).
import os,json
H=os.path.dirname(os.path.abspath(__file__))
cols=['#8D1B1B','#1F2A44','#FBF6EC','#204D39']
conf='<div class="conf">'+''.join(f'<i style="left:{(i*137)%1060}px;background:{cols[i%4]};animation-duration:{[3000,4500][i%2]}ms;animation-delay:-{(i*433)%4500}ms;--s:{.7+(i%3)*.3}"></i>' for i in range(34))+'</div>'
def printer(feed):
    return f'''<div class="slot">{feed}</div><div class="prn"><div class="hum"><b class="lip"></b><b class="body"></b><b class="led"></b><b class="tray"></b></div></div>'''
def s1(tick):
    items=['something for every hour','a game','something to keep']
    li=''.join(f'<li><s>{"<em style=%sanimation-delay:%dms%s>✓</em>"%(chr(34),650+i*480,chr(34)) if tick else ""}</s>{t}</li>' for i,t in enumerate(items))
    feed='<img src="../assets/nye-p-bags.jpg" style="position:absolute;left:30px;width:440px;top:150px;'+('animation:peek 2800ms linear both' if tick else '')+'">'
    return conf+f'''<div class="h hook"><span class="w1">Kids' New Year's<br>Eve party.</span><br><span class="r w2">Planned today.</span></div>
 <div class="note"><u>Thu, Dec 31</u><ul>{li}</ul></div>'''+printer(feed)
pages=[('bags','hourly bag labels'),('review','year in review'),('capsule','time capsule'),('bingo','2 bingo cards'),('cert','stayed-up certificate'),('howto','how-to page')]
T0=2800; ST=430; grid=''
for i,(n,l) in enumerate(pages):
    x=70+325*(i%3); y=355+425*(i//3); t=T0+80+i*ST
    grid+=f'''<div class="pg" style="left:{x}px;top:{y}px;--x:{395-x}px;--y:{1190-y}px;animation:out 520ms {t}ms cubic-bezier(.3,.8,.35,1) both"><div style="animation:sway {1500+i*90}ms {t+520}ms ease-in-out infinite alternate"><img src="../assets/nye-p-{n}.jpg"></div></div>
<div class="lb" style="left:{x-22}px;top:{y+374}px;animation:pop 260ms {t+430}ms both">{l}</div>'''
cnt=''.join(f'<div class="cnt" style="animation:{"win" if i<5 else "stay"} {ST if i<5 else 300}ms {T0+80+i*ST}ms both">{i+1} of 6</div>' for i in range(6))
page='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,800;1,9..144,600&family=Figtree:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../tools/base.css">
<style>
body,.bg{background:radial-gradient(circle at 50% 32%,#FFD56B 0%,#F0AE2B 80%)}
.h{font-family:Fraunces;font-weight:800;color:#1F2A44;text-align:center;line-height:1.02}
.r{color:#8D1B1B;font-style:italic}
.chip{background:#1F2A44;color:#FFD56B;z-index:6}
.hook{position:absolute;top:240px;left:20px;right:20px;font-size:124px}.hook span{display:inline-block}
.w1{animation:wig 900ms ease-in-out infinite alternate}.w2{animation:wig 900ms ease-in-out infinite alternate-reverse}
@keyframes wig{from{transform:rotate(-1.3deg) scale(1)}to{transform:rotate(1.2deg) scale(1.035)}}
.conf i{position:absolute;top:0;width:16px;height:26px;border-radius:3px;opacity:.8;animation:cf linear infinite}
@keyframes cf{from{transform:translateY(-60px) rotate(0) scale(var(--s))}to{transform:translateY(1960px) rotate(540deg) scale(var(--s))}}
.note{position:absolute;left:190px;top:655px;width:700px;height:425px;background:#fff;border-radius:10px;padding:26px 44px;box-shadow:0 22px 34px rgba(90,50,0,.3);animation:nt 900ms ease-in-out infinite alternate}
@keyframes nt{from{transform:rotate(-2deg)}to{transform:rotate(-.6deg) translateY(-8px)}}
.note u{display:block;text-decoration:none;font:800 50px Figtree;color:#8D1B1B;border-bottom:4px solid #eadfc8;padding-bottom:12px}
.note ul{list-style:none;padding:0;margin:14px 0 0}.note li{font:800 45px/88px Figtree;color:#1F2A44;white-space:nowrap}
.note s{display:inline-block;position:relative;width:46px;height:46px;border:5px solid #1F2A44;border-radius:9px;margin-right:22px;vertical-align:-8px;text-decoration:none}
.note em{position:absolute;left:-2px;top:-36px;font:800 74px/88px Figtree;color:#204D39;animation:pop 260ms both}
@keyframes pop{0%{transform:scale(0);opacity:0}70%{transform:scale(1.25);opacity:1}100%{transform:scale(1);opacity:1}}
.slot{position:absolute;left:290px;top:1080px;width:500px;height:150px;overflow:hidden}.slot img{border-radius:6px}
@keyframes peek{0%{top:150px}22%{top:112px}26%{top:112px}48%{top:72px}52%{top:72px}78%{top:28px}100%{top:5px}}
.prn{position:absolute;left:160px;top:1215px;width:760px;height:290px;z-index:4}.hum{position:absolute;inset:0;animation:hum 300ms linear infinite}
@keyframes hum{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
.prn b{position:absolute;display:block}
.lip{left:90px;right:90px;top:0;height:36px;border-radius:12px;background:#1b1f2a}
.body{left:0;right:0;top:26px;height:210px;border-radius:38px;background:linear-gradient(#fff,#d5cfc4);box-shadow:0 28px 40px rgba(90,50,0,.35)}
.led{right:52px;top:70px;width:26px;height:26px;border-radius:50%;background:#3fbf6a;animation:blink 600ms infinite}
.tray{left:120px;right:120px;top:206px;height:22px;border-radius:12px;background:#b9b2a5}
.cnt{position:absolute;left:290px;top:1290px;width:500px;text-align:center;font:800 78px Figtree;color:#1F2A44;z-index:5}
.pg{position:absolute;width:290px;z-index:2}.pg img{width:290px;display:block;border-radius:6px;box-shadow:0 14px 24px rgba(90,50,0,.35)}
@keyframes win{0%{opacity:0}1%,99%{opacity:1}100%{opacity:0}}
@keyframes out{0%{transform:translate(var(--x),var(--y));opacity:0}2%{opacity:1}45%{transform:translate(var(--x),calc(var(--y) - 330px)) scale(1.08);opacity:1}100%{transform:none;opacity:1}}
@keyframes sway{from{transform:rotate(-1.6deg)}to{transform:rotate(1.6deg) translateY(-7px)}}
.lb{position:absolute;width:334px;text-align:center;font:800 31px Figtree;color:#1F2A44;white-space:nowrap}
@keyframes cut{0%,99%{opacity:1}100%{opacity:0}}@keyframes stay{0%{opacity:0;transform:scale(1.35)}5%{opacity:1}100%{opacity:1;transform:none}}
@keyframes loopin{from{transform:translateY(1920px)}to{transform:none}}
.ph{position:absolute;z-index:2}.ph img{width:100%;display:block;border-radius:8px;box-shadow:0 22px 36px rgba(90,50,0,.4)}
.t{position:absolute;left:0;right:0;text-align:center;font-family:Figtree;color:#1F2A44}
</style></head>
<body data-duration="9000">
<div class="sc" style="animation:cut 2810ms both">'''+s1(True)+'''</div>
<div class="sc" style="animation:win 3660ms 2800ms both">'''+conf+'''
 <div class="h" style="position:absolute;top:236px;left:20px;right:20px;font-size:90px;animation:punch 340ms 2800ms both">The printer <span class="r">did the work.</span></div>
 <div style="position:absolute;left:0;top:0;width:1080px;height:1260px;overflow:hidden">'''+grid+'</div>'+printer('')+cnt+'''</div>
<div class="sc" style="animation:inLast 160ms 6430ms both">'''+conf+'''
 <div class="h" style="position:absolute;top:240px;left:20px;right:20px;font-size:92px;animation:punch 340ms 6440ms both">Kids' New Year's Eve Kit</div>
 <div class="ph" style="left:35px;top:480px;width:400px;animation:up 340ms 6440ms both"><div style="animation:drift 1700ms 6440ms ease-in-out infinite"><img src="../assets/nye-p-bingo.jpg"></div></div>
 <div class="ph" style="left:645px;top:480px;width:400px;animation:up 340ms 6500ms both"><div style="animation:drift 1900ms 6500ms ease-in-out infinite reverse"><img src="../assets/nye-p-cert.jpg"></div></div>
 <div class="ph" style="left:310px;top:410px;width:460px;z-index:3;animation:up 340ms 6800ms both"><div style="animation:drift 2100ms 6800ms ease-in-out infinite"><img src="../assets/nye-p-bags.jpg"></div></div>
 <div class="t" style="top:1070px;font-weight:800;font-size:128px;color:#8D1B1B;animation:up 300ms 6640ms both">$5.99</div>
 <div class="t" style="top:1230px;font-weight:800;font-size:46px;line-height:1.25;animation:up 300ms 6720ms both">6 fillable pages · US Letter + A4<br>instant download</div>
 <div class="t" style="top:1385px;animation:up 300ms 6800ms both"><span class="cta" style="background:#1F2A44;color:#FFD56B;font-size:50px">Find MilestoneAndMeaning on Etsy</span></div>
</div>
<div class="chip">new years eve with kids</div>
<div id="caps"></div>
<div class="bg" style="position:absolute;inset:0;z-index:9;transform:translateY(1920px);animation:loopin 380ms 8600ms cubic-bezier(.2,.8,.3,1) both"><div class="chip">new years eve with kids</div>'''+s1(False)+'''</div>
<script>
const C=__CAPS__;
document.getElementById('caps').innerHTML=C.map(([a,z,t])=>`<div class="cap" style="z-index:7;animation:show ${z-a}ms ${a}ms both"><span>${t}</span></div>`).join('');
</script></body></html>'''
open(H+'/video.tpl.html','w').write(page)
json.dump({"length":9.0,"exaggeration":0.8,"cfg":0.35,"lines":[[0.1,"New Year's Eve with kids? Planned today."],[2.7,"The printer did the work."],[4.5,"Bags, bingo, a certificate."],[6.5,"Find us on Etsy!"]]},open(H+'/vo.json','w'))
