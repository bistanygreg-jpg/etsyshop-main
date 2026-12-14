# Riff, Dec 14: 4 fully animated nostalgia videos for mixtape/wk-dec14-pack (reuses gen_motion.py's page()).
import sys,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gen_motion.py')).read().split('# 1 cassette')[0]
exec(src)  # chdir(argv[1]) + HEAD/caps/page

# 1 toy catalog: pages flip, red pen circles draw around toys
toys=[("🤖","Walking robot"),("🏎️","Race track, 40 ft"),("📻","Walkie-talkies"),("⭐","Glow stars"),("🎮","Handheld game"),("🛼","Roller skates")]
tiles=''.join(f'''<div style="position:absolute;left:{70+(i%2)*400}px;top:{150+(i//2)*300}px;width:360px;height:260px;background:#fff;border-radius:12px;border:3px solid #e2d6c0">
<div style="font-size:120px;text-align:center;margin-top:18px;animation:bob {900+i*130}ms ease-in-out infinite alternate">{e}</div>
<div style="font:800 32px Figtree;color:#2a2238;text-align:center">{t}</div>
<div style="font:700 26px 'Space Mono';color:#d11;text-align:center">${19+i*7}.99</div>
<svg style="position:absolute;left:-30px;top:-24px" width="420" height="310"><ellipse cx="210" cy="155" rx="195" ry="140" fill="none" stroke="#e0182d" stroke-width="9" stroke-linecap="round" stroke-dasharray="1100" stroke-dashoffset="1100" style="animation:circ 700ms {900+i*900}ms ease-out forwards" transform="rotate({-4+i*3} 210 155)"/></svg></div>''' for i,(e,t) in enumerate(toys))
cat=f'''<style>@keyframes circ{{to{{stroke-dashoffset:0}}}}
@keyframes bob{{from{{transform:translateY(-8px) rotate(-4deg)}}to{{transform:translateY(8px) rotate(4deg)}}}}
@keyframes flip{{0%{{transform:rotateY(0)}}100%{{transform:rotateY(-180deg)}}}}
@keyframes pen{{0%{{transform:translate(0,0) rotate(20deg)}}25%{{transform:translate(400px,0) rotate(24deg)}}50%{{transform:translate(0,300px) rotate(18deg)}}75%{{transform:translate(400px,600px) rotate(22deg)}}100%{{transform:translate(0,0) rotate(20deg)}}}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#3a2450,#0b0714 72%)"></div>
<div style="position:absolute;left:100px;top:560px;width:880px;height:1080px;perspective:2400px">
 <div style="position:absolute;inset:0;background:#f6efe2;border-radius:18px;box-shadow:0 30px 80px rgba(0,0,0,.6)">
  <div style="position:absolute;left:0;right:0;top:40px;text-align:center;font-family:Bungee;font-size:58px;color:#e0182d">BIG TOY BOOK</div>{tiles}</div>
 <div style="position:absolute;left:440px;top:0;width:440px;height:1080px;transform-origin:left center;background:linear-gradient(90deg,#e8dcc6,#fbf6ec);border-radius:0 18px 18px 0;animation:flip 1100ms 200ms ease-in both;backface-visibility:hidden"></div>
 <div style="position:absolute;left:300px;top:320px;width:26px;height:300px;background:linear-gradient(90deg,#b80f22,#ff3346 50%,#a00c1c);border-radius:6px;animation:pen 4200ms 900ms ease-in-out infinite;transform-origin:bottom"><div style="position:absolute;bottom:-34px;left:0;border-left:13px solid transparent;border-right:13px solid transparent;border-top:34px solid #222"></div></div>
</div>'''
page('catalog-circle',11000,'90s nostalgia','1993.<br>THE TOY CATALOG<br>IS HERE',cat,'WHAT DID YOU<br>CIRCLE FIRST? 👇',7390)

# 2 game cartridge: breath puffs, static TV, blinking screen
puffs=''.join(f'<i style="position:absolute;left:{470+(i%5)*30}px;top:1240px;width:{30+i%3*16}px;height:{30+i%3*16}px;border-radius:50%;background:rgba(200,235,255,.55);animation:puff 1300ms {i*160}ms ease-out infinite"></i>' for i in range(10))
cart=f'''<style>@keyframes puff{{0%{{transform:translate(0,0) scale(.4);opacity:0}}20%{{opacity:.9}}100%{{transform:translate({{0}}px,-260px) scale(1.6);opacity:0}}}}
@keyframes shake{{0%,100%{{transform:translateX(0) rotate(0)}}25%{{transform:translateX(-18px) rotate(-3deg)}}75%{{transform:translateX(18px) rotate(3deg)}}}}
@keyframes stat{{0%{{background-position:0 0}}100%{{background-position:240px 180px}}}}
@keyframes roll2{{from{{top:-40px}}to{{top:470px}}}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,#20304a,#0b0714 70%)"></div>
<div style="position:absolute;left:150px;top:560px;width:780px;height:540px;border-radius:60px;background:#2a2238;border:14px solid #4a3f5e;overflow:hidden">
 <div style="position:absolute;inset:26px;border-radius:40px;overflow:hidden;background:#777;animation:stat 300ms steps(6) infinite;background-image:url(&quot;data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='180'><filter id='s'><feTurbulence type='fractalNoise' baseFrequency='1.4' numOctaves='1'/></filter><rect width='100%' height='100%' filter='url(%23s)'/></svg>&quot;)">
  <div style="position:absolute;left:0;right:0;height:70px;background:rgba(255,255,255,.35);animation:roll2 900ms linear infinite"></div>
  <div style="position:absolute;left:0;right:0;top:190px;text-align:center;font-family:'Space Mono';font-size:60px;color:#fff;text-shadow:3px 3px 0 #000;animation:blink 600ms steps(1) infinite">PRESS START</div></div>
</div>
<div style="position:absolute;left:360px;top:1180px;width:360px;height:300px;animation:shake 500ms ease-in-out infinite">
 <div style="position:absolute;inset:0;background:#8e8a96;border-radius:18px 18px 8px 8px;border:6px solid #5e5a68"></div>
 <div style="position:absolute;left:40px;right:40px;top:40px;height:150px;background:#FF3C8E;border-radius:8px"><div style="font-family:Bungee;font-size:40px;color:#fff;text-align:center;margin-top:44px">LEVEL 1</div></div>
 <div style="position:absolute;left:40px;right:40px;bottom:0;height:40px;background:repeating-linear-gradient(90deg,#c9a24a 0 14px,#5e5a68 14px 24px)"></div>
</div>{puffs.replace('{0}','0')}'''
page('cartridge-blow',10000,'90s nostalgia','1996.<br>THE GAME<br>WON\'T LOAD',cart,'DID BLOWING ON IT<br>EVER WORK? 👇',5720)

# 3 VCR timer: blinking 12:00, menu cursor, clock ticking to 8
vcr=f'''<style>@keyframes cur{{0%,100%{{transform:translateY(0)}}33%{{transform:translateY(90px)}}66%{{transform:translateY(180px)}}}}
@keyframes hand{{from{{transform:rotate(-80deg)}}to{{transform:rotate(10deg)}}}}
@keyframes mh{{from{{transform:rotate(0)}}to{{transform:rotate(1080deg)}}}}
@keyframes led{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}</style>
<div style="position:absolute;inset:0;background:#1734c9"></div>
<div style="position:absolute;left:110px;top:560px;font-family:'Space Mono';font-size:54px;color:#fff;line-height:1.7">
 <div>TIMER REC  PROG 1</div>
 <div style="position:relative;padding-left:70px">
  <span style="position:absolute;left:0;top:0;animation:cur 2400ms steps(1) infinite">▶</span>
  <div>DATE   12/24</div><div>START  8:00 PM</div><div>CH     <span style="display:inline-block;height:1.2em;overflow:hidden;vertical-align:top"><span style="display:block;animation:down 2000ms steps(4) infinite"><span style="display:block">04</span><span style="display:block">05</span><span style="display:block">06</span><span style="display:block">03</span></span></span></div></div></div>
<style>@keyframes down{{from{{transform:translateY(0)}}to{{transform:translateY(-100%)}}}}</style>
<div style="position:absolute;left:350px;top:930px;width:380px;height:380px;border-radius:50%;background:#f6efe2;border:14px solid #2a2238">
 <div style="position:absolute;left:178px;top:40px;width:12px;height:150px;background:#2a2238;transform-origin:bottom;animation:mh 11000ms linear both;border-radius:6px"></div>
 <div style="position:absolute;left:174px;top:90px;width:20px;height:100px;background:#e0182d;transform-origin:bottom;animation:hand 11000ms linear both;border-radius:8px"></div>
 <div style="position:absolute;left:164px;top:170px;width:40px;height:40px;border-radius:50%;background:#2a2238"></div></div>
<div style="position:absolute;left:100px;top:1340px;width:880px;height:150px;border-radius:16px;background:#151219;border:6px solid #555">
 <div style="position:absolute;left:50px;top:30px;font-family:'Space Mono';font-size:80px;color:#2EE6D6;text-shadow:0 0 18px #2EE6D6;animation:blink 700ms steps(1) infinite">12:00</div>
 <div style="position:absolute;right:60px;top:52px;width:44px;height:44px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 24px #ff2a3c;animation:led 900ms ease-in-out infinite"></div>
 <div style="position:absolute;right:130px;top:50px;font-family:'Space Mono';font-size:42px;color:#ff6a78">REC</div></div>'''
page('vcr-timer',11000,'90s nostalgia','1995.<br>THE SPECIAL<br>IS ON AT 8',vcr,'WHAT DID YOUR VCR<br>TAPE INSTEAD? 👇',8170)

# 4 dial-up: bar climbs, modem bars dance, phone lifts, bar freezes red
bars=''.join(f'<div style="width:46px;background:#2EE6D6;border-radius:6px;animation:eq {300+i*53}ms {i*40}ms ease-in-out infinite alternate"></div>' for i in range(14))
dial=f'''<style>@keyframes eq{{from{{height:30px}}to{{height:200px}}}}
@keyframes dl{{0%{{width:4%}}55%{{width:52%}}100%{{width:52%}}}}
@keyframes red{{0%,54%{{background:#2EE6D6}}56%,100%{{background:#ff2a3c}}}}
@keyframes lift{{0%,50%{{transform:translateY(0) rotate(0)}}60%{{transform:translateY(-120px) rotate(-18deg)}}100%{{transform:translateY(-140px) rotate(-14deg)}}}}
@keyframes ring{{0%,100%{{transform:rotate(-6deg)}}50%{{transform:rotate(6deg)}}}}
@keyframes pct{{from{{transform:translateY(0)}}to{{transform:translateY(-100%)}}}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#1c2c3c,#0b0714 70%)"></div>
<div style="position:absolute;left:120px;top:560px;width:840px;height:230px;display:flex;align-items:flex-end;gap:14px">{bars}</div>
<div style="position:absolute;left:120px;top:830px;font-family:'Space Mono';font-size:40px;color:#FFC93C">Downloading song.mp3 · 28.8k</div>
<div style="position:absolute;left:120px;right:120px;top:900px;height:60px;border:4px solid #fff;border-radius:10px;overflow:hidden"><div style="height:100%;animation:dl 10000ms linear both,red 10000ms linear both"></div></div>
<div style="position:absolute;left:120px;top:980px;font-family:'Space Mono';font-size:40px;color:#fff;animation:jit 300ms steps(2) infinite">Time left: <span style="display:inline-block;height:1.15em;overflow:hidden;vertical-align:top"><span style="display:block;animation:pct 10000ms steps(8) both">{''.join(f'<span style="display:block;height:1.15em">{m} min</span>' for m in [47,46,44,43,41,40,'??','??'])}</span></span></div>
<style>@keyframes jit{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(4px)}}}}</style>
<div style="position:absolute;left:330px;top:1130px;width:420px;height:380px">
 <div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:#e9e2d4;border-radius:40px 40px 20px 20px;border:6px solid #b8ad98"></div>
 <div style="position:absolute;left:20px;right:20px;top:80px;height:110px;background:#f6efe2;border-radius:60px;border:6px solid #b8ad98;animation:lift 10000ms ease-in-out both,ring 240ms linear infinite"></div>
 <svg style="position:absolute;left:60px;top:220px" width="300" height="120"><path d="M10 10 C 80 120, 160 -20, 290 100" fill="none" stroke="#b8ad98" stroke-width="10" stroke-dasharray="20 10" style="animation:cord 600ms linear infinite"/></svg>
<style>@keyframes cord{{to{{stroke-dashoffset:-60}}}}</style></div>'''
page('dialup-phone',10000,'90s nostalgia','1999.<br>HALFWAY THROUGH<br>THE DOWNLOAD',dial,'WHO ALWAYS<br>CUT YOU OFF? 👇',6120)
