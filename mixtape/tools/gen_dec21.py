# Riff, Dec 20: 5 fully animated nostalgia videos for mixtape/wk-dec21-pack (reuses gen_motion.py's page()).
# usage: python3 gen_dec21.py <pack dir>   (needs kokoro-v1.0.onnx + voices-v1.0.bin in the cwd's KOKORO env dir)
import sys,os,json
HERE=os.path.dirname(os.path.abspath(__file__))
PACK=os.path.abspath(sys.argv[1])
src=open(os.path.join(HERE,'gen_motion.py')).read().split('# 1 cassette')[0]
exec(src)  # chdir(argv[1]) + HEAD/caps/page
import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K=Kokoro(os.environ['KOKORO_DIR']+"/kokoro-v1.0.onnx",os.environ['KOKORO_DIR']+"/voices-v1.0.bin")
def vo(slug,lines):
    os.makedirs(slug,exist_ok=True); sr=24000; t=0.3; clips=[]; tj=[]
    for l in lines:
        a,sr=K.create(l,voice="af_nicole",speed=1.12,lang="en-us"); clips.append((t,a)); tj.append([round(t,2),round(t+len(a)/sr,2),l]); t+=len(a)/sr+0.25
    total=t+0.8; out=np.zeros(int(sr*total))
    for s,a in clips: i=int(s*sr); out[i:i+len(a)]+=a
    sf.write(f"{slug}/vo.wav",out/np.abs(out).max()*.9,sr)
    json.dump(tj,open(f"{slug}/vo.wav.json","w")); json.dump({"voice":"af_nicole","lines":lines},open(f"{slug}/vo.json","w"))
    return int(total*1000), int(tj[-1][0]*1000)
def mk(slug,lines,hook,body,q,chip='90s nostalgia'):
    dur,qat=vo(slug,lines); page(slug,dur,chip,hook,body,q,qat); print(slug,dur,qat)

# 1 Discman skip: disc spins, waveform bumps, skip flashes
bumps=''.join(f'<div style="width:30px;background:#2EE6D6;border-radius:6px;animation:eq {260+i*47}ms {i*30}ms ease-in-out infinite alternate"></div>' for i in range(16))
disc=f'''<style>@keyframes eq{{from{{height:30px}}to{{height:210px}}}}
@keyframes bump{{0%,100%{{transform:translateY(0)}}20%{{transform:translateY(-26px) rotate(-1deg)}}45%{{transform:translateY(12px) rotate(1deg)}}70%{{transform:translateY(-14px)}}}}
@keyframes skp{{0%,38%{{opacity:1}}39%,45%{{opacity:0}}46%,100%{{opacity:1}}}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#2b2a52,#0b0714 70%)"></div>
<div style="position:absolute;left:190px;top:560px;width:700px;height:700px;animation:bump 700ms ease-in-out infinite">
 <div style="position:absolute;inset:0;border-radius:50%;background:conic-gradient(#d9d9e8,#9aa0c8,#f4f0ff,#8cc6e0,#d9d9e8,#c8a0d8,#f4f0ff,#d9d9e8);animation:spin 900ms linear infinite;border:10px solid #aab"></div>
 <div style="position:absolute;left:290px;top:290px;width:120px;height:120px;border-radius:50%;background:#0b0714;border:8px solid #cfd"></div></div>
<div style="position:absolute;left:150px;top:1330px;width:780px;height:230px;display:flex;align-items:flex-end;gap:14px">{bumps}</div>
<div style="position:absolute;left:150px;top:1590px;font-family:'Space Mono';font-size:48px;color:#FFC93C;animation:skp 1200ms steps(1) infinite">TRACK 07 ▶ ▶ ▶ SKIP</div>'''
mk('discman-skip',["1998. Every step, your Discman skips.","You carry it flat. Like a tray of soup.","How did you carry yours?"],"1998.<br>DON'T<br>BUMP IT",disc,"HOW DID YOU<br>CARRY YOURS? 👇")

# 2 Christmas Eve awake: twinkling stars, moon, clock, bedroom window, sleigh bell glints
stars=''.join(f'<i style="position:absolute;left:{(i*137)%960+40}px;top:{(i*89)%520+40}px;width:{8+i%3*5}px;height:{8+i%3*5}px;background:#fff;border-radius:50%;animation:tw {600+i*70}ms {i*90}ms ease-in-out infinite alternate"></i>' for i in range(30))
bells=''.join(f'<div style="position:absolute;left:{190+i*150}px;top:880px;width:56px;height:56px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3b0,#c9a24a);animation:ringb {500+i*60}ms ease-in-out infinite alternate;transform-origin:50% -80px"></div>' for i in range(5))
xmas=f'''<style>@keyframes tw{{from{{opacity:.15;transform:scale(.6)}}to{{opacity:1;transform:scale(1.3)}}}}
@keyframes ringb{{from{{transform:rotate(-14deg)}}to{{transform:rotate(14deg)}}}}
@keyframes sleigh{{from{{transform:translate(-300px,60px)}}to{{transform:translate(1300px,-120px)}}}}
@keyframes tick{{from{{transform:rotate(0)}}to{{transform:rotate(720deg)}}}}</style>
<div style="position:absolute;inset:0;background:linear-gradient(#0a1030,#1b2a5c 60%,#0b0714)"></div>
<div style="position:absolute;left:100px;top:540px;width:880px;height:640px;border:16px solid #3a2f4f;background:#0d1740;overflow:hidden;border-radius:20px">{stars}
 <div style="position:absolute;right:90px;top:70px;width:110px;height:110px;border-radius:50%;background:#fff6d0;box-shadow:0 0 60px #fff6d0"></div>
 <div style="position:absolute;left:0;top:300px;font-size:90px;animation:sleigh 4200ms linear infinite">🛷</div></div>
{bells}
<div style="position:absolute;left:380px;top:1280px;width:320px;height:320px;border-radius:50%;background:#f6efe2;border:14px solid #2a2238">
 <div style="position:absolute;left:148px;top:30px;width:12px;height:130px;background:#2a2238;transform-origin:bottom;animation:tick 8000ms linear infinite;border-radius:6px"></div>
 <div style="position:absolute;left:144px;top:80px;width:20px;height:80px;background:#e0182d;transform-origin:bottom;animation:tick 24000ms linear infinite;border-radius:8px"></div>
 <div style="position:absolute;left:134px;top:140px;width:40px;height:40px;border-radius:50%;background:#2a2238"></div></div>'''
mk('christmas-eve-awake',["1997. Christmas Eve, and you are definitely not asleep.","Every creak is a reindeer.","What did you hear first?"],"1997.<br>LISTENING<br>FOR BELLS",xmas,"WHAT DID YOU<br>HEAR FIRST? 👇",'Christmas Eve nostalgia')

# 3 Video store: tape spines slide past, a hand reaches, "BE KIND REWIND" sticker pulses
cols=['#d11','#27a','#fb2','#2a6','#a2c','#e60','#37c','#c3a']
spines=''.join(f'<div style="width:96px;height:360px;background:{cols[i%8]};border:4px solid #1b1424;border-radius:6px;flex:none;position:relative"><div style="position:absolute;left:10px;right:10px;top:30px;height:210px;background:#f6efe2;opacity:.9"></div></div>' for i in range(30))
vid=f'''<style>@keyframes slide{{from{{transform:translateX(0)}}to{{transform:translateX(-1500px)}}}}
@keyframes slide2{{from{{transform:translateX(-1500px)}}to{{transform:translateX(0)}}}}
@keyframes stk{{0%,100%{{transform:rotate(-6deg) scale(1)}}50%{{transform:rotate(4deg) scale(1.12)}}}}</style>
<div style="position:absolute;inset:0;background:#1a1230"></div>
<div style="position:absolute;left:0;top:560px;width:3200px;height:380px;display:flex;gap:10px;animation:slide 5000ms linear infinite alternate">{spines}</div>
<div style="position:absolute;left:0;top:980px;width:3200px;height:380px;display:flex;gap:10px;animation:slide2 5600ms linear infinite alternate">{spines}</div>
<div style="position:absolute;left:260px;top:1290px;width:560px;padding:24px;text-align:center;background:#ffd23c;border:8px dashed #1b1424;font-family:Bungee;font-size:62px;color:#1b1424;animation:stk 900ms ease-in-out infinite">PLEASE<br>REWIND</div>'''
mk('video-store',["1996. Friday night at the video store.","The one you wanted was already out.","What did you rent anyway?"],"1996.<br>FRIDAY NIGHT<br>VIDEO STORE",vid,"WHAT DID YOU<br>RENT ANYWAY? 👇")

# 4 Answering machine: red light blinks, tape reels spin, message counter ticks
am=f'''<style>@keyframes led2{{0%,100%{{opacity:1}}50%{{opacity:.15}}}}
@keyframes cnt{{from{{transform:translateY(0)}}to{{transform:translateY(-100%)}}}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#3a2a2a,#0b0714 70%)"></div>
<div style="position:absolute;left:130px;top:620px;width:820px;height:700px;background:#cfc7b8;border-radius:40px;border:10px solid #8f8778;box-shadow:0 30px 70px rgba(0,0,0,.6)">
 <div style="position:absolute;left:60px;top:50px;width:700px;height:260px;background:#1a1520;border-radius:30px"></div>
 <div style="position:absolute;left:150px;top:120px;width:110px;height:110px;border-radius:50%;border:12px solid #ccc;border-top-color:#333;animation:spin 1100ms linear infinite"></div>
 <div style="position:absolute;left:560px;top:120px;width:110px;height:110px;border-radius:50%;border:12px solid #ccc;border-top-color:#333;animation:spin 1500ms linear infinite"></div>
 <div style="position:absolute;left:60px;top:370px;width:150px;height:150px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 50px #ff2a3c;animation:led2 600ms steps(1) infinite"></div>
 <div style="position:absolute;left:260px;top:390px;width:240px;height:110px;background:#111;border-radius:12px;font-family:'Space Mono';font-size:84px;color:#ff4a4a;text-align:center;overflow:hidden;height:110px"><span style="display:block;animation:cnt 4000ms steps(4) infinite"><span style="display:block;height:110px">03</span><span style="display:block;height:110px">02</span><span style="display:block;height:110px">01</span><span style="display:block;height:110px">00</span></span></div>
 <div style="position:absolute;left:560px;top:380px;width:200px;height:130px;background:#e8e0d0;border:6px solid #8f8778;border-radius:16px;font:800 44px Figtree;text-align:center;line-height:130px;animation:pulse 700ms ease-in-out infinite">▶ PLAY</div></div>'''
mk('answering-machine',["1994. You come home and the red light is blinking.","Press play, hold your breath.","Who did you hope it was?"],"1994.<br>THE RED LIGHT<br>IS BLINKING",am,"WHO WAS ON<br>THE TAPE? 👇")

# 5 Polaroid shake: photo fades in from dark, hand-shake motion, sparkles
pol=f'''<style>@keyframes shk{{0%,100%{{transform:rotate(-5deg) translateX(-10px)}}50%{{transform:rotate(5deg) translateX(14px)}}}}
@keyframes dev{{0%{{filter:brightness(0) saturate(0)}}100%{{filter:brightness(1) saturate(1)}}}}
@keyframes spk{{0%{{transform:scale(0) rotate(0);opacity:0}}50%{{opacity:1}}100%{{transform:scale(1.4) rotate(120deg);opacity:0}}}}</style>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#4a3320,#0b0714 72%)"></div>
<div style="position:absolute;left:220px;top:560px;width:640px;height:780px;background:#f6f0e4;border-radius:10px;box-shadow:0 30px 70px rgba(0,0,0,.6);animation:shk 500ms ease-in-out infinite">
 <div style="position:absolute;left:40px;top:40px;width:560px;height:560px;background:linear-gradient(160deg,#ff9a5a,#ffd23c 40%,#3aa6d6);animation:dev 5200ms ease-in both;overflow:hidden">
  <div style="position:absolute;left:60px;bottom:-10px;width:200px;height:300px;background:#3a2a4a;border-radius:100px 100px 0 0;animation:pulse 1400ms ease-in-out infinite"></div>
  <div style="position:absolute;right:70px;bottom:-10px;width:240px;height:240px;background:#8e3a5a;border-radius:120px 120px 0 0;animation:pulse 1200ms ease-in-out infinite"></div>
  <div style="position:absolute;right:50px;top:40px;width:120px;height:120px;border-radius:50%;background:#fff6d0"></div></div>
 <div style="position:absolute;left:0;right:0;bottom:50px;text-align:center;font:800 54px 'Space Mono';color:#2a2238">summer '95</div></div>
<div style="position:absolute;left:230px;top:620px;font-size:90px;animation:spk 1200ms 1000ms ease-out infinite">✨</div><div style="position:absolute;left:800px;top:900px;font-size:80px;animation:spk 1300ms 1500ms ease-out infinite">✨</div><div style="position:absolute;left:480px;top:540px;font-size:70px;animation:spk 1100ms 600ms ease-out infinite">✨</div>'''
mk('polaroid-shake',["1995. The picture slides out, and everybody shakes it.","Slowly, the faces come back.","Who was in yours?"],"1995.<br>SHAKE IT<br>LIKE THAT",pol,"WHO WAS IN<br>YOURS? 👇")
