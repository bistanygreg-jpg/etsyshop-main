# mux.sh <id>: insert a 1.3 s pause before the last voice line, then mux with the rendered video
set -e; cd "$(dirname "$0")"; id=$1; S=/tmp/claude-0/s/504356383960/scratchpad
cut=$(python3 -c "import json;t=json.load(open('$id.wav.json'));print(t[-1][0]-0.06)")
ffmpeg -nostdin -loglevel error -y -i $id.wav -filter_complex "[0]atrim=0:$cut,asetpts=N/SR/TB[a];[0]atrim=$cut,asetpts=N/SR/TB[b];anullsrc=r=24000:cl=mono,atrim=0:1.3[s];[a][s][b]concat=n=3:v=0:a=1[o]" -map "[o]" $S/$id-gap.wav
ffmpeg -nostdin -loglevel error -y -i $S/$id.mp4 -i $S/$id-gap.wav -af "loudnorm=I=-14,apad" -c:v copy -c:a aac -b:a 160k -shortest $id/$id-tiktok.mp4
ffmpeg -nostdin -loglevel error -y -ss 3.6 -i $id/$id-tiktok.mp4 -frames:v 1 $id/$id-cover.jpg
