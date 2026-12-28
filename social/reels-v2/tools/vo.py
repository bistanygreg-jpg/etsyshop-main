# Usage: python3 vo.py <spec.json> <out.wav>
# spec: {"lines":[[start_s,"text"],...],"length":10.5,"speed":1.12,"voice":"mm_cheery"}
# Milestone & Meaning house voice (owner, Dec 7): "mm_cheery" = 60% af_bella + 40% af_nova.
# Natural delivery: each line is split into phrases at punctuation and voiced phrase by phrase,
# with a real pause after each (longer after . ? !, shorter after commas), short punchy phrases a touch slower.
# A line starts at its given time if that is later than where the previous line ended (use it to pin lines to scene cuts).
# Prints the real start/end of each line so captions and scenes can sync. Models: $KOKORO_DIR (kokoro-v1.0.onnx, voices-v1.0.bin).
# Mixtape keeps "af_nicole" (pass "voice":"af_nicole"; it is voiced the same way).
import sys,os,re,json,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
D=os.environ.get("KOKORO_DIR",".")
k=Kokoro(os.path.join(D,"kokoro-v1.0.onnx"),os.path.join(D,"voices-v1.0.bin"))
spec=json.load(open(sys.argv[1])); sr=24000
v=spec.get("voice","mm_cheery")
voice=0.6*k.get_voice_style("af_bella")+0.4*k.get_voice_style("af_nova") if v=="mm_cheery" else v
base=spec.get("speed",1.12)
PAUSE={".":0.30,"?":0.34,"!":0.32,",":0.13,";":0.2,":":0.2,"…":0.3}
def phrases(line):
    parts=re.findall(r"[^,.;:?!…]+[,.;:?!…]*",line)
    return [p.strip() for p in parts if p.strip()]
out=np.zeros(int(sr*spec["length"]),dtype=np.float32); cur=0.0; tim=[]
for t,line in spec["lines"]:
    t=max(t,cur+0.1); start=t; pos=t
    ps=phrases(line)
    for n,p in enumerate(ps):
        words=len(p.split())
        sp=base*(0.92 if words<=2 else 1.0)
        a,sr=k.create(p,voice=voice,speed=sp,lang="en-us")
        idx=np.where(np.abs(a)>0.01)[0]
        if len(idx): a=a[max(0,idx[0]-240):idx[-1]+480]
        i=int(pos*sr); m=max(0,min(len(a),len(out)-i)); out[i:i+m]+=a[:m]
        pos+=len(a)/sr
        if n<len(ps)-1: pos+=PAUSE.get(p[-1],0.08)
    cur=pos; tim.append([round(start,2),round(cur,2),line]); print(f"{start:5.2f}->{cur:5.2f} {line}")
out=out/max(1e-6,np.abs(out).max())*0.9
sf.write(sys.argv[2],out,sr); json.dump(tim,open(sys.argv[2]+".json","w"))
