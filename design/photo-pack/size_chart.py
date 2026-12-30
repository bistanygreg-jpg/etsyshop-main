"""Size chart photo (2000x2000) for blanks that have no Printify size-chart camera.
Usage: python3 design/photo-pack/size_chart.py <table> <printify_product_id> <plain_variant_id> <plain_back_camera> <out.jpg> [more out.jpg ...]
build.py uses the same card when a config has "size_table". Numbers come from the maker's spec sheet only; never guess one.
"""
import base64, os, shutil, subprocess, sys, tempfile

TABLES = {
    # Gildan's own 5000B spec sheet, read Dec 30 2026 in two copies that agree:
    # https://www.blankstyle.com/files/specs/279/SpecSheetMeasurements_5000B.pdf (chest width 1 in below the armhole)
    # https://customcaps.ca/image/catalog/T-Shirts/G5000B/Gildan_5000B_Spec_Sheet.pdf ("Finished Measurements", tolerance -/+ 1)
    # Printify's API has no size data for this blank. Centimetres are the inches x 2.54.
    "gildan-5000b": dict(title="Gildan 5000B kids tee", sizes=["XS", "S", "M", "L", "XL"],
                         width=[16, 17, 18, 19, 20], length=[20.5, 22, 23.5, 25, 26.5], tol="1 in (2.5 cm)"),
}
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,900;1,9..144,600&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">'


def frac(x):
    return f"{int(x)}½" if x % 1 else str(int(x))


def body(table, img_uri, ink="#204D39", accent="#8D1B1B", bg="#F3ECDD"):
    t = TABLES[table]
    cell = "display:flex;align-items:center;justify-content:center"
    row = lambda label, vals, size, extra="": (
        f'<div style="{cell};font-size:58px;font-weight:700;color:{ink};line-height:1;text-align:center;{extra}">{label}</div>'
        + "".join(f'<div style="{cell};font-size:{size}px;font-weight:700;color:{ink};{extra}">{v}</div>' for v in vals))
    line = f"border-top:4px solid {ink}22;"
    cm = lambda vs: [f"{v * 2.54:.1f}" for v in vs]
    unit = lambda a, u: f'<div>{a}<br><span style="font-size:40px;font-weight:600;color:{accent}">{u}</span></div>'
    return f"""<div style="position:absolute;inset:0;background:{bg};font-family:'Barlow Condensed'">
<div style="position:absolute;left:0;right:0;top:64px;text-align:center;font-family:Fraunces;font-weight:900;font-size:118px;line-height:1;color:{ink}">Find the right <span style="font-style:italic;font-weight:600;color:{accent}">size</span></div>
<div style="position:absolute;left:590px;top:220px;width:820px;height:820px;overflow:hidden;background:#fff;border-radius:28px"><img src="{img_uri}" style="width:100%;height:100%;object-fit:contain;transform:scale(1.25)">
<svg viewBox="0 0 820 820" style="position:absolute;inset:0"><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{accent}"/></marker></defs><g stroke="{accent}" stroke-width="7" marker-start="url(#a)" marker-end="url(#a)"><path d="M160 395 H663"/><path d="M322 86 V743"/></g></svg></div>
<div style="position:absolute;left:90px;top:400px;width:440px;text-align:center;color:{ink};font-size:56px;font-weight:600;line-height:1.2"><b style="color:{accent}">Width</b><br>laid flat, just<br>below the armpits</div>
<div style="position:absolute;right:90px;top:400px;width:440px;text-align:center;color:{ink};font-size:56px;font-weight:600;line-height:1.2"><b style="color:{accent}">Length</b><br>top of the back<br>to the hem</div>
<div style="position:absolute;left:90px;right:90px;top:1090px;height:690px;background:#fff;border-radius:28px;overflow:hidden;display:grid;grid-template-columns:1.25fr repeat(5,1fr);grid-template-rows:130px repeat(4,1fr)">
{row("Size", t["sizes"], 80, f"background:{ink};color:#fff;")}
{row(unit("Width", "inches"), map(frac, t["width"]), 84)}
{row(unit("Length", "inches"), map(frac, t["length"]), 84, line)}
{row(unit("Width", "cm"), cm(t["width"]), 66, line)}
{row(unit("Length", "cm"), cm(t["length"]), 66, line)}
</div>
<div style="position:absolute;left:90px;right:90px;top:1812px;text-align:center;font-size:52px;font-weight:600;color:{ink};line-height:1.25">{t["title"]}, the maker's measurements. Each shirt can vary by {t["tol"]}.<br>Tip: lay a shirt that fits well flat and compare.</div></div>"""


def page(inner):
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>*{{box-sizing:border-box;margin:0}}body{{width:2000px;height:2000px;overflow:hidden;position:relative}}</style></head><body>{inner}</body></html>'


if __name__ == "__main__":
    table, pid, var, cam, *outs = sys.argv[1:]
    d = tempfile.mkdtemp(prefix="sz_"); jpg = os.path.join(d, "s.jpg")
    subprocess.run(["curl", "-sSf", "-o", jpg, f"https://images.printify.com/mockup/{pid}/{var}/{cam}/x.jpg?s=2048"], check=True)
    uri = "data:image/jpeg;base64," + base64.b64encode(open(jpg, "rb").read()).decode()
    h = os.path.join(d, "html"); os.makedirs(h); open(os.path.join(h, "size.html"), "w").write(page(body(table, uri)))
    subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots.js"), h, d], check=True)
    for o in outs: shutil.copy(os.path.join(d, "size.jpg"), o)
