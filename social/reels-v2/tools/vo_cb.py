# Milestone & Meaning house voice (owner, Dec 7: sample "cb-2"): Chatterbox TTS (MIT, free, runs on CPU),
# cloned from the owner-picked Bella+Nova blend (social/voice-samples/9-bella-nova-blend.mp3), exaggeration 0.8, cfg 0.35.
# Usage: <venv>/bin/python vo_cb.py <spec.json> <out.wav>
# spec: {"lines":[[start_s,"text"],...],"length":10.5}  (a line starts at its time, or right after the previous line if that ends later)
# Prints each line's real start/end and writes <out.wav>.json for caption sync, like vo.py.
# Setup (once per container, ~3 min): python3 -m venv $VENV && $VENV/bin/pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu && $VENV/bin/pip install chatterbox-tts
# About 6 s of CPU time per second of speech. Mixtape keeps Kokoro af_nicole (vo.py).
import sys,os,json,subprocess,tempfile,numpy as np,torch
from chatterbox.tts import ChatterboxTTS
HERE=os.path.dirname(os.path.abspath(__file__))
REF_MP3=os.path.join(HERE,"../../voice-samples/9-bella-nova-blend.mp3")
ref=os.path.join(tempfile.gettempdir(),"mm_ref_blend.wav")
if not os.path.exists(ref): subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-i",REF_MP3,"-ar","24000",ref],check=True)
spec=json.load(open(sys.argv[1]))
m=ChatterboxTTS.from_pretrained(device="cpu"); sr=m.sr
out=np.zeros(int(sr*spec["length"]),dtype=np.float32); cur=0.0; tim=[]
ex=spec.get("exaggeration",0.8); cfg=spec.get("cfg",0.35)
for t,line in spec["lines"]:
    w=m.generate(line,audio_prompt_path=ref,exaggeration=ex,cfg_weight=cfg).squeeze(0).numpy()
    i=np.where(np.abs(w)>0.01)[0]
    if len(i): w=w[max(0,i[0]-240):i[-1]+600]
    t=max(t,cur+0.12); a=int(t*sr); n=max(0,min(len(w),len(out)-a)); out[a:a+n]+=w[:n]
    cur=t+len(w)/sr; tim.append([round(t,2),round(cur,2),line]); print(f"{t:5.2f}->{cur:5.2f} {line}",flush=True)
out=out/max(1e-6,np.abs(out).max())*0.9
import soundfile as sf
sf.write(sys.argv[2],out,sr); json.dump(tim,open(sys.argv[2]+".json","w"))
