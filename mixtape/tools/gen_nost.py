import json,sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
T=sys.argv[1]
k=Kokoro(T+"/kokoro-v1.0.onnx",T+"/voices-v1.0.bin")
P={
 "dialup":{"year":"1997","scenes":[("tmb4.jpg","POV: IT'S 1997"),("tmb4.jpg","40 MINUTES. ONE SONG."),("tmb3.jpg","THEN SOMEONE PICKED UP THE PHONE")],
   "vo":["Nineteen ninety-seven.","Forty minutes into one download.","And then... someone picked up the phone."],"q":"What took YOU forever<br>to download? 👇"},
 "video":{"year":"1995","scenes":[("tmb2.jpg","FRIDAY NIGHT, 1995"),("tmb2.jpg","REWIND IT BEFORE YOU RETURN IT"),("tmb5.jpg","THEN WAIT FOR YOUR SONG ON THE RADIO")],
   "vo":["Friday night.","Rewind it before you return it.","Then wait all night for your song on the radio."],"q":"What did you ALWAYS<br>rent? 👇"},
 "street":{"year":"1994","scenes":[("tmb1.jpg","SUMMER, 1994"),("tmb1.jpg","HOME WHEN THE STREETLIGHTS CAME ON"),("tmb6.jpg","UNLESS IT WAS RINK NIGHT")],
   "vo":["Summer.","Home when the streetlights came on.","Unless it was rink night."],"q":"What time was YOUR<br>curfew? 👇"},
}
tpl=open("tpl_nost.html").read()
for key,c in P.items():
    sr=24000; clips=[]; t=0.4; starts=[]
    for l in c["vo"]:
        a,sr=k.create(l,voice="af_nicole",speed=1.0,lang="en-us"); starts.append(t); clips.append((t,a)); t+=len(a)/sr+0.7
    end=t-0.2
    a,sr=k.create("Take me back.",voice="af_nicole",speed=0.92,lang="en-us"); clips.append((end+0.6,a))
    total=max(round(end+0.6+len(a)/sr+2.6,1),10.0)
    out=np.zeros(int(sr*total))
    for s,a in clips: i=int(s*sr); out[i:i+len(a)]+=a
    for d,g in((0.045,.2),(0.09,.11),(0.14,.05)):
        m=int(d*sr); out[m:]+=g*out[:-m]
    sf.write(f"vo_{key}.wav",out/np.abs(out).max()*.9,sr)
    ms=lambda x:int(x*1000)
    sc=""
    bounds=starts+[end]
    for i,(img,cap) in enumerate(c["scenes"]):
        s0,s1=ms(bounds[i]) if i else 0,ms(bounds[i+1]); d=s1-s0
        kb="kb1" if i%2 else "kb2"
        first='opacity:1;animation:sh0' if i==0 else 'animation:sh'
        sc+=f'<div class="s" style="{first} {d}ms {s0}ms forwards"><img src="{img}" style="animation:{kb} {d}ms {s0}ms linear both"><div class="band"></div><div class="cap in" style="animation-delay:{s0+150}ms">{cap}</div></div>\n'
    html=tpl.replace("{SCENES}",sc).replace("{END}",str(ms(end))).replace("{Q}",c["q"]).replace("{DUR}",str(ms(total))).replace("{E1}",str(ms(end)+400)).replace("{E2}",str(ms(end)+1100))
    open(f"v-nost-{key}.html","w").write(html)
    print(key,[round(x,2) for x in starts],round(end,2),total)
