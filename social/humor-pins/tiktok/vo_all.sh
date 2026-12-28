cd "$(dirname "$0")"
for f in *.vo.json; do id=${f%.vo.json}; [ -f $id.wav.json ] || /tmp/claude-0/s/504356383960/scratchpad/cbx/bin/python ../../reels-v2/tools/vo_cb.py $f $id.wav >/dev/null 2>&1; echo done $id; done
