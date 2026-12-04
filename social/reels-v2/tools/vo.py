# Usage: python3 vo.py <spec.json> <out.wav>   spec: {"lines":[[start_s,"text"],...],"length":10.5,"speed":1.0,"voice":"af_nicole"}
# Prints the real start/end of each line so captions and scenes can sync. Models: $KOKORO_DIR (kokoro-v1.0.onnx, voices-v1.0.bin).
import sys,os,json,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
D=os.environ.get("KOKORO_DIR",".")
k=Kokoro(os.path.join(D,"kokoro-v1.0.onnx"),os.path.join(D,"voices-v1.0.bin"))
spec=json.load(open(sys.argv[1])); sr=24000
out=np.zeros(int(sr*spec["length"]),dtype=np.float32); cur=0.0; tim=[]
for t,line in spec["lines"]:
    a,sr=k.create(line,voice=spec.get("voice","af_nicole"),speed=spec.get("speed",1.0),lang="en-us")
    t=max(t,cur+0.08); i=int(t*sr); n=max(0,min(len(a),len(out)-i)); out[i:i+n]+=a[:n]; cur=t+len(a)/sr
    tim.append([round(t,2),round(cur,2),line]); print(f"{t:5.2f}->{cur:5.2f} {line}")
out=out/max(1e-6,np.abs(out).max())*0.9
sf.write(sys.argv[2],out,sr); json.dump(tim,open(sys.argv[2]+".json","w"))
