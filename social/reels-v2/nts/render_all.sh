# Voice (cb-2), captions, render, mux and gate-check each "Nothing to ship" video.
set -e; R=/home/user/etsyshop-main/social/reels-v2; S=${S:-/tmp/claude-0/s/504356383960/scratchpad}
for id in ${IDS:-nts-megabox nts-santaletter nts-lastday nts-christmaseve}; do
 cd $R/$id
 [ -f vo.wav.json ] || $S/cbx/bin/python ../tools/vo_cb.py vo.json vo.wav >/dev/null 2>&1
 python3 - <<'PY'
import json
t=json.load(open('vo.wav.json')); caps=[[round(a*1000),round(b*1000)+150,x] for a,b,x in t]
open('video.html','w').write(open('video.tpl.html').read().replace('__CAPS__',json.dumps(caps)))
end=t[-1][1]; print('voice ends',round(end,2))
PY
 cd /home/user/etsyshop-main/social/motion && node render.js ../reels-v2/$id/video.html $S/$id.mp4 >/dev/null
 cd $R/$id
 ffmpeg -nostdin -loglevel error -y -i $S/$id.mp4 -i vo.wav -af "loudnorm=I=-14,apad" -c:v copy -c:a aac -b:a 160k -shortest $id-tiktok.mp4
 ffmpeg -nostdin -loglevel error -y -ss 8.8 -i $id-tiktok.mp4 -frames:v 1 $id-cover.jpg
 rm -f video.html
 python3 - $id <<'PY'
import subprocess,numpy as np,sys
id=sys.argv[1]
r=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',f'{id}-tiktok.mp4','-vf','scale=108:192,format=gray','-f','rawvideo','-'],capture_output=True).stdout
f=np.frombuffer(r,np.uint8).reshape(-1,192,108).astype(int);d=np.abs(np.diff(f,axis=0)).mean(axis=(1,2));run=m=0
for x in d:
  run=run+1 if x<0.3 else 0;m=max(m,run)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{id}-tiktok.mp4'],capture_output=True,text=True).stdout)
print(id,'dur',round(dur,1),'still-run',m,flush=True)
PY
done
