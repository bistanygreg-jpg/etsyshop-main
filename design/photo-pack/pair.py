"""Two real Printify front photos side by side (2000x2000), "Each shirt sold separately". Used in slot 3 on sibling listings.
Usage: python3 design/photo-pack/pair.py <left product/variant/camera> <right product/variant/camera> "<title html>" "<left label>" "<right label>" <out.jpg>"""
import base64, os, shutil, subprocess, sys, tempfile
l, r, title, ll, rl, out = sys.argv[1:7]
t = tempfile.mkdtemp(prefix="pair_"); h = os.path.join(t, "html"); os.makedirs(h); here = os.path.dirname(os.path.abspath(__file__))
def pic(ref, n):
    f = os.path.join(t, n); subprocess.run(["curl", "-sS", "-f", "-o", f, f"https://images.printify.com/mockup/{ref}/x.jpg?s=2048"], check=True)
    assert os.path.getsize(f) > 5000
    return "data:image/jpeg;base64," + base64.b64encode(open(f, "rb").read()).decode()
def card(src, label, x):
    return f"""<div style="position:absolute;left:{x}px;top:330px;width:930px;height:1370px;background:#fff;border-radius:28px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.08)"><img src="{src}" style="position:absolute;width:1480px;left:-275px;top:-20px">
<div style="position:absolute;left:0;right:0;bottom:40px;text-align:center;font-weight:700;font-size:58px;letter-spacing:.12em;text-transform:uppercase;color:#204D39">{label}</div></div>"""
open(os.path.join(h, "pair.html"), "w").write(f"""<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,900;1,9..144,600&family=Barlow+Condensed:wght@700&display=swap" rel="stylesheet">
<style>*{{margin:0;box-sizing:border-box}}body{{width:2000px;height:2000px;background:#F3ECDD;position:relative;overflow:hidden;font-family:'Barlow Condensed'}}i{{color:#8A6420;font-weight:600}}</style></head><body>
<div style="position:absolute;left:0;right:0;top:110px;text-align:center;font-family:Fraunces;font-weight:900;font-size:120px;line-height:1;color:#204D39">{title}</div>
{card(pic(l, 'l.jpg'), ll, 50)}{card(pic(r, 'r.jpg'), rl, 1020)}
<div style="position:absolute;left:0;right:0;top:1790px;text-align:center;font-weight:700;font-size:76px;letter-spacing:.06em;color:#204D39">Each shirt sold separately</div></body></html>""")
subprocess.run(["node", os.path.join(here, "shots.js"), h, t], check=True); os.makedirs(os.path.dirname(out), exist_ok=True); shutil.move(os.path.join(t, "pair.jpg"), out); print("wrote", out)
