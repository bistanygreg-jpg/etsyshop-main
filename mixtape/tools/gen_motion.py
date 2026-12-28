import json,sys,os
os.chdir(sys.argv[1])
HEAD='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Monoton&family=Space+Mono:wght@700&family=Figtree:wght@800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0b0714;font-family:Figtree}
:root{--pink:#FF3C8E;--cyan:#2EE6D6;--yel:#FFC93C}
.cam{position:absolute;inset:-40px;animation:cam 6000ms ease-in-out infinite alternate}
@keyframes cam{from{transform:scale(1) rotate(-.6deg) translate(0,0)}to{transform:scale(1.05) rotate(.6deg) translate(-14px,10px)}}
@keyframes spin{from{transform:rotate(0)}to{transform:rotate(360deg)}}
@keyframes spinr{from{transform:rotate(360deg)}to{transform:rotate(0)}}
@keyframes show{0%{opacity:0}6%{opacity:1}94%{opacity:1}100%{opacity:0}}
@keyframes inl{from{opacity:0}to{opacity:1}}
@keyframes outl{from{opacity:1}to{opacity:0}}
@keyframes dim{from{opacity:0}to{opacity:.72}}
@keyframes punch{0%{transform:scale(1.5);opacity:0}35%{transform:scale(.96);opacity:1}55%{transform:scale(1.03)}100%{transform:scale(1)}}
@keyframes up{from{transform:translateY(120px);opacity:0}to{transform:none;opacity:1}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@keyframes gr{0%{transform:translate(0,0)}25%{transform:translate(-30px,20px)}50%{transform:translate(20px,-30px)}75%{transform:translate(-10px,-20px)}100%{transform:translate(0,0)}}
@keyframes scan{from{background-position:0 0}to{background-position:0 120px}}
.hook{position:absolute;left:60px;right:60px;top:210px;text-align:center;font-family:Bungee;font-size:84px;line-height:1.05;color:#fff;text-shadow:5px 5px 0 var(--pink),10px 10px 0 rgba(46,230,214,.7);z-index:6}
.chip{position:absolute;top:110px;left:50%;transform:translateX(-50%);font-family:'Space Mono';font-size:36px;color:var(--yel);z-index:6;white-space:nowrap}
.cap{position:absolute;left:60px;right:60px;bottom:240px;text-align:center;opacity:0;z-index:8}
.cap span{display:inline-block;background:rgba(11,7,20,.88);color:#fff;font:800 54px/1.15 Figtree;padding:14px 26px;border-radius:16px;border:3px solid var(--cyan)}
.endq{position:absolute;left:50px;right:50px;top:520px;text-align:center;z-index:7;opacity:0}
.endq .q{font-family:Bungee;font-size:78px;line-height:1.05;color:var(--yel);text-shadow:5px 5px 0 var(--pink)}
.endq .n1{font-family:Monoton;font-size:96px;color:#ff74b4;text-shadow:0 0 12px #ff3c8e,0 0 40px #ff3c8e;margin-top:40px}
.endq .n2{font-family:Monoton;font-size:70px;color:#7ffcf0;text-shadow:0 0 12px #2ee6d6,0 0 40px #2ee6d6}
.grain{position:absolute;inset:-60px;z-index:20;pointer-events:none;opacity:.14;animation:gr 900ms steps(4) infinite;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.scan{position:absolute;inset:0;z-index:19;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 2px,transparent 2px 6px);animation:scan 1500ms linear infinite}
.vig{position:absolute;inset:0;z-index:18;background:radial-gradient(ellipse at 50% 50%,transparent 55%,rgba(0,0,0,.55) 100%)}
.ai{position:absolute;left:40px;bottom:40px;z-index:21;font-family:'Space Mono';font-size:24px;color:rgba(255,255,255,.75)}
</style>'''
def caps(t,dur):
    out=[]
    for i,(a,z,txt) in enumerate(t):
        A=int(a*1000);Z=int((t[i+1][0]*1000) if i+1<len(t) else dur)
        out.append(f'<div class="cap" style="animation:show {Z-A}ms {A}ms both"><span>{txt}</span></div>')
    return '\n'.join(out)
def page(slug,dur,chip,hook,body,q,qat):
    t=json.load(open(f'{slug}/vo.wav.json'))
    html=HEAD+f'''</head><body data-duration="{dur}">
<div class="cam">{body}</div>
<div class="chip">{chip}</div>
<div class="hook" style="animation:punch 600ms both, outl 250ms {qat}ms forwards">{hook}</div>
{caps(t,dur)}
<div style="position:absolute;inset:0;background:#0b0714;opacity:0;z-index:5;animation:dim 400ms {qat}ms both"></div>
<div class="endq" style="animation:inl 300ms {qat}ms both"><div class="q" style="animation:pulse 900ms {qat}ms ease-in-out infinite">{q}</div><div class="n1">MIXTAPE</div><div class="n2">MERCANTILE</div></div>
<div class="vig"></div><div class="scan"></div><div class="grain"></div>
<div class="ai">AI voice</div>
</body></html>'''
    open(f'{slug}/video.html','w').write(html)

# 1 cassette + pencil
reel=lambda cx,cy,r,dur,cls: f'''<g transform="translate({cx} {cy})"><g style="transform-box:fill-box;transform-origin:center;animation:{cls} {dur}ms linear infinite"><circle r="{r}" fill="#2a2238"/><circle r="{r-14}" fill="#3a2f4f"/><circle r="46" fill="#eee"/>{''.join(f'<rect x="-8" y="-46" width="16" height="22" fill="#2a2238" transform="rotate({a})"/>' for a in range(0,360,60))}</g></g>'''
tape=f'''<svg style="position:absolute;left:90px;top:640px" width="900" height="600" viewBox="0 0 900 600">
<rect x="10" y="10" width="880" height="560" rx="34" fill="#1d1630" stroke="#FF3C8E" stroke-width="8"/>
<rect x="70" y="60" width="760" height="150" rx="14" fill="#f6efe2"/>
<text x="450" y="125" text-anchor="middle" font-family="Bungee" font-size="44" fill="#FF3C8E">SIDE A</text>
<text x="450" y="180" text-anchor="middle" font-family="Space Mono" font-size="30" fill="#2a2238">for the car, do not tape over</text>
<rect x="150" y="250" width="600" height="230" rx="110" fill="#0e0a18"/>
<path d="M300 365 C 420 560, 520 140, 600 365" fill="none" stroke="#5a3b22" stroke-width="10" stroke-linecap="round" stroke-dasharray="900" style="animation:tp 3000ms ease-in-out infinite alternate"/>
{reel(300,365,95,1400,'spin')}{reel(600,365,70,1100,'spin')}
<path d="M250 520 L650 520 L700 570 L200 570 Z" fill="#2a2238"/>
</svg>
<style>@keyframes tp{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:420}}}}</style>
<div style="position:absolute;left:390px;top:1005px;width:0;height:0;animation:spin 1400ms linear infinite">
 <div style="position:absolute;left:-14px;top:-420px;width:28px;height:420px;background:linear-gradient(90deg,#f2b632,#ffd76a 50%,#e0a21f);border-radius:4px"><div style="position:absolute;top:-40px;left:0;width:28px;height:44px;background:#f2a0b6;border-radius:8px 8px 2px 2px"></div><div style="position:absolute;bottom:-46px;left:0;width:0;height:0;border-left:14px solid transparent;border-right:14px solid transparent;border-top:46px solid #f1d9b0"></div></div>
</div>'''
page('tape-pencil',10000,'90s nostalgia','1994.<br>THE TAPE<br>GOT TANGLED',tape,'WHAT TAPE DID<br>YOU SAVE FIRST? 👇',6600)

# 2 VHS rewind
digs=lambda n,ms,cls='down': f'<span style="display:inline-block;height:1.1em;overflow:hidden;vertical-align:top"><span style="display:block;animation:{cls} {ms}ms steps({n}) infinite">'+''.join(f'<span style="display:block;height:1.1em">{(9-i)%10 if n==10 else (5-i)%6}</span>' for i in range(n))+'</span></span>'
vhs=f'''<div style="position:absolute;inset:0;background:#1734c9"></div>
<style>@keyframes down{{from{{transform:translateY(0)}}to{{transform:translateY(-100%)}}}}
@keyframes track{{0%{{top:-200px}}100%{{top:2100px}}}}
@keyframes jit{{0%,100%{{transform:translateX(0)}}30%{{transform:translateX(-6px)}}60%{{transform:translateX(5px)}}}}</style>
<div style="position:absolute;left:0;right:0;height:140px;background:linear-gradient(transparent,rgba(255,255,255,.25),transparent);animation:track 1700ms linear infinite"></div>
<div style="position:absolute;left:0;right:0;height:60px;background:linear-gradient(transparent,rgba(255,255,255,.18),transparent);animation:track 2300ms 600ms linear infinite"></div>
<div style="position:absolute;left:110px;top:620px;font-family:'Space Mono';font-size:96px;color:#fff;animation:jit 300ms steps(3) infinite"><span style="animation:blink 800ms steps(1) infinite">◀◀</span> REWIND</div>
<div style="position:absolute;left:110px;top:780px;font-family:'Space Mono';font-size:130px;color:#fff;line-height:1.1;animation:jit 400ms steps(3) infinite">1:4{digs(10,10000)}:{digs(6,400)}{digs(10,40)}</div>
<div style="position:absolute;left:120px;top:1000px;width:840px;height:260px;border-radius:24px;background:#111;border:8px solid #eee">
 <div style="position:absolute;left:90px;top:40px;width:180px;height:180px;border-radius:50%;background:repeating-conic-gradient(#ddd 0 20deg,#333 20deg 60deg);animation:spinr 500ms linear infinite"></div>
 <div style="position:absolute;right:90px;top:40px;width:180px;height:180px;border-radius:50%;background:repeating-conic-gradient(#ddd 0 20deg,#333 20deg 60deg);animation:spinr 500ms linear infinite"></div>
 <div style="position:absolute;left:300px;top:110px;width:240px;height:40px;background:#3b2a1a"></div>
</div>'''
page('vhs-rewind',10000,'90s nostalgia','1997.<br>IT GOES BACK<br>TOMORROW',vhs,'WHAT DID YOU RENT<br>EVERY WEEKEND? 👇',6470)

# 3 snow day radio
names=["Ashford Elementary","Brookside Middle","Cedar Hill Schools","Clearwater Academy","Dunmore Elementary","Elm Street School","Fairview Middle","Glenwood High","Harbor View Elementary","Hillcrest Schools","Lakeview Middle","Maple Grove Elementary","North Ridge High","Oak Park Schools","Pine Valley Elementary","Riverside Middle","Summit High","Westfield Schools"]
rows=''.join(f'<div style="height:78px;font:800 46px Figtree;color:#fff;display:flex;justify-content:space-between;border-bottom:2px solid rgba(255,255,255,.15);padding:10px 0"><span>{n}</span><span style="color:#FFC93C;font-family:Space Mono;font-size:38px">CLOSED</span></div>' for n in names)
flakes=''.join(f'<i style="position:absolute;left:{(i*137)%1080}px;top:0;width:{8+i%4*4}px;height:{8+i%4*4}px;border-radius:50%;background:#fff;opacity:.8;animation:fl {4200+(i%5)*800}ms {-(i*370)}ms linear infinite"></i>' for i in range(40))
snow=f'''<style>@keyframes fl{{from{{transform:translate(0,-60px)}}to{{transform:translate(60px,2000px)}}}}
@keyframes roll{{from{{transform:translateY(0)}}to{{transform:translateY(-760px)}}}}
@keyframes needle{{0%{{left:160px}}40%{{left:610px}}55%{{left:560px}}100%{{left:590px}}}}
@keyframes glow{{0%,100%{{opacity:.75}}50%{{opacity:1}}}}</style>
<div style="position:absolute;inset:0;background:linear-gradient(#141a3a,#0b0714)"></div>{flakes}
<div style="position:absolute;left:90px;top:600px;width:900px;height:200px;border-radius:26px;background:#2a1e14;border:8px solid #c9a24a">
 <div style="position:absolute;left:40px;right:40px;top:40px;height:120px;border-radius:12px;background:#f7d98a;animation:glow 1200ms ease-in-out infinite">
  <div style="position:absolute;left:0;right:0;top:12px;display:flex;justify-content:space-around;font-family:Space Mono;font-size:30px;color:#3a2a10"><span>54</span><span>60</span><span>70</span><span>80</span><span>100</span><span>120</span><span>160</span></div>
  <div style="position:absolute;top:0;width:8px;height:120px;background:#d11;animation:needle 5000ms ease-in-out both"></div>
 </div>
</div>
<div style="position:absolute;left:110px;top:840px;font-family:Space Mono;font-size:34px;color:#2EE6D6">SCHOOL CLOSINGS · A–Z</div>
<div style="position:absolute;left:110px;right:110px;top:900px;height:420px;overflow:hidden">
 <div style="animation:roll 9500ms linear both">{rows}</div>
</div>'''
page('snow-day',11000,'90s nostalgia','1998. 6 A.M.<br>RADIO ON',snow,'DID YOUR SCHOOL<br>MAKE THE LIST? 👇',8130)

# 4 CD burn
tracks=["01 the one from the car","02 slow one for later","03 the song from that summer","04 recorded off the radio","05 the one you play twice"]
tl=''.join(f'<div style="font-family:Space Mono;font-size:38px;color:#fff;margin:10px 0;opacity:0;animation:inl 200ms {600+i*650}ms both">{t}</div>' for i,t in enumerate(tracks))
cd=f'''<style>@keyframes bar{{from{{width:6%}}to{{width:78%}}}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#2a1a4a,#0b0714 70%)"></div>
<div style="position:absolute;left:300px;top:540px;width:480px;height:480px;border-radius:50%;background:conic-gradient(#c9d6e8,#f6b3d8,#b6f0ea,#fff3b0,#c9d6e8,#f6b3d8,#b6f0ea,#c9d6e8);box-shadow:0 0 60px rgba(46,230,214,.35);animation:spin 700ms linear infinite">
 <div style="position:absolute;left:190px;top:190px;width:100px;height:100px;border-radius:50%;background:#0b0714;border:16px solid #ddd"></div>
 <div style="position:absolute;left:230px;top:30px;width:20px;height:120px;background:rgba(255,255,255,.5);border-radius:10px"></div>
</div>
<div style="position:absolute;left:100px;right:100px;top:1060px;height:50px;border:4px solid #2EE6D6;border-radius:10px;overflow:hidden"><div style="height:100%;background:repeating-linear-gradient(90deg,#FF3C8E 0 30px,#ff74b4 30px 40px);animation:bar 10000ms linear both"></div></div>
<div style="position:absolute;left:100px;top:1130px;font-family:Space Mono;font-size:36px;color:#FFC93C">Burning... time left 11:5<span style="display:inline-block;height:1.1em;overflow:hidden;vertical-align:top"><span style="display:block;animation:down 10000ms steps(10) both">{''.join(f'<span style="display:block;height:1.1em">{9-i}</span>' for i in range(10))}</span></span></div>
<style>@keyframes down{{from{{transform:translateY(0)}}to{{transform:translateY(-100%)}}}}</style>
<div style="position:absolute;left:100px;top:1200px">{tl}</div>'''
page('cd-burn',10000,'90s nostalgia','1999.<br>12 MINUTES<br>LEFT ON THE BURN',cd,'WHAT WAS TRACK 1<br>ON YOUR MIX? 👇',6380)
