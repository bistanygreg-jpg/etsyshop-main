set -e; H=/home/user/etsyshop-main/social/humor-pins/tiktok; S=/tmp/claude-0/s/504356383960/scratchpad
for id in 02-elf 03-golf 04-box 05-list 06-reindeer 07-midnight 08-tree; do
 cd $H; node build.js $id >/dev/null
 cd /home/user/etsyshop-main/social/motion; node render.js ../../social/humor-pins/tiktok/$id/video.html $S/$id.mp4 >/dev/null
 $H/mux.sh $id; rm -f $H/$id/video.html
 cd $H/$id; python3 - $id <<'PY'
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
