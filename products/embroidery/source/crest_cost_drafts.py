"""eBay crest line: create 5 UNPUBLISHED cost-check drafts in the Printify eBay shop (Bob, Dec 15, 2026).

One Marsh Heron crest per garment, left chest 3.5 in (cap front 2.25 in tall). Never publishes.
Usage:  .venv/bin/python tools/shirts/crest_cost_drafts.py [--dry-run] [--only polo,cap]
        .venv/bin/python tools/shirts/crest_cost_drafts.py --costs   # read back cost + shipping into costs.json
Assumes Printify print areas are 300 px per inch.
"""
import argparse, base64, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import printify as P

EBAY_SHOP = "30111742"
OUT = ROOT / "products/ebay/crest-line/cost-check"
ART = ROOT / "products/ebay/crest-line/marsh-heron_trim_2280px.png"  # trimmed to the crest edge
DPI = 300
CREST_IN = 3.5
CAP_IN = 2.25

GARMENTS = {
    "polo":   dict(name="Golf Polo (Port Authority K500, embroidery)", bp=1730, pv=99, pos="front_left_chest",
                   colors=["White", "Stone", "Cool Grey"], sizes=None, mode="box"),
    "crewneck": dict(name="Crewneck Sweatshirt (Gildan 18000, DTG)", bp=49, pv=29, pos="front",
                   colors=["Ash", "Sand", "Sport Grey", "White"], sizes=None, mode="chest", top_in=1.0),
    "quarterzip": dict(name="Quarter-Zip Pullover (Sport-Tek ST357, DTF)", bp=1106, pv=99, pos="front",
                   colors=["White", "Grey Concrete"], sizes=None, mode="box"),
    "cap":    dict(name="Golf Cap (Yupoong 6245CM, embroidery)", bp=1447, pv=99, pos="front",
                   colors=["Stone", "Khaki", "White"], sizes=None, mode="cap"),
    "hoodie": dict(name="Hoodie (Gildan 18500, DTG)", bp=77, pv=29, pos="front",
                   colors=["Ash", "Sand", "Sport Grey", "White"], sizes=["S", "M", "L", "XL", "2XL", "3XL"],
                   mode="chest", top_in=0.6),
}


def placement(g, w, h):
    """Return x, y, scale for a placeholder w x h px. Scale is image width / area width."""
    if g["mode"] == "cap":
        return 0.5, 0.5, round(CAP_IN * DPI / w, 4)
    if g["mode"] == "box":  # a left-chest-sized area: centre the crest
        return 0.5, 0.5, round(CREST_IN * DPI / w, 4)
    # full front area: wearer's left chest, crest centre 3.25 in right of centre line (viewer's view)
    x = 0.5 + 3.25 * DPI / w
    y = (g["top_in"] + CREST_IN / 2) * DPI / h
    return round(x, 4), round(y, 4), round(CREST_IN * DPI / w, 4)


def build(key, g, image_id):
    vs = P.call("GET", f"/catalog/blueprints/{g['bp']}/print_providers/{g['pv']}/variants.json")["variants"]
    groups = {}
    enabled = []
    for v in vs:
        o = v["options"]
        on = o.get("color") in g["colors"] and (not g["sizes"] or o.get("size") in g["sizes"])
        if not on:
            continue
        enabled.append(v)
        ph = [p for p in v["placeholders"] if p["position"] == g["pos"]][0]
        groups.setdefault((ph["width"], ph["height"]), []).append(v["id"])
    areas = []
    for (w, h), ids in groups.items():
        x, y, s = placement(g, w, h)
        areas.append({"variant_ids": ids, "placeholders": [
            {"position": g["pos"], "images": [{"id": image_id, "x": x, "y": y, "scale": s, "angle": 0}]}]})
    payload = {
        "title": f"DRAFT cost check - Marsh Heron {g['name'].split(' (')[0]}",
        "description": "Internal cost-check draft for the crest line. Not for sale. Do not publish.",
        "tags": [],
        "blueprint_id": g["bp"], "print_provider_id": g["pv"],
        "variants": [{"id": v["id"], "price": 6999, "is_enabled": True} for v in enabled],
        "print_areas": areas,
    }
    return payload, groups


def create(a):
    keys = a.only.split(",") if a.only else list(GARMENTS)
    OUT.mkdir(parents=True, exist_ok=True)
    results = json.loads((OUT / "drafts.json").read_text()) if (OUT / "drafts.json").exists() else {}
    image_id = "IMAGE_ID_FROM_UPLOAD"
    if not a.dry_run:
        up = P.call("POST", "/uploads/images.json",
                    {"file_name": ART.name, "contents": base64.b64encode(ART.read_bytes()).decode()})
        image_id = up["id"]
    for k in keys:
        if k in results and not a.dry_run:
            print(f"{k}: already created ({results[k]['product_id']}), skipping"); continue
        g = GARMENTS[k]
        payload, groups = build(k, g, image_id)
        print(f"\n== {k}: {payload['title']} | shop {EBAY_SHOP} | {len(payload['variants'])} variants enabled")
        for ar in payload["print_areas"]:
            im = ar["placeholders"][0]["images"][0]
            print(f"   area {g['pos']} x={im['x']} y={im['y']} scale={im['scale']} ({len(ar['variant_ids'])} variants)")
        if a.dry_run:
            continue
        try:
            prod = P.call("POST", f"/shops/{EBAY_SHOP}/products.json", payload)
            results[k] = {"product_id": prod.get("id"), "title": prod.get("title"), "status": "draft (unpublished)"}
            print("   created", prod.get("id"))
        except SystemExit as e:
            results[k] = {"error": str(e)}
            print("   ERROR", e)
        (OUT / "drafts.json").write_text(json.dumps(results, indent=2))


def costs(a):
    results = json.loads((OUT / "drafts.json").read_text())
    out = {}
    for k, r in results.items():
        if not r.get("product_id"):
            continue
        g = GARMENTS[k]
        prod = P.call("GET", f"/shops/{EBAY_SHOP}/products/{r['product_id']}.json")
        ship = P.call("GET", f"/catalog/blueprints/{g['bp']}/print_providers/{g['pv']}/shipping.json")
        vt = {v["id"]: v for v in prod["variants"]}
        out[k] = {"product_id": r["product_id"], "visible": prod.get("visible"),
                  "variants": [{"id": v["id"], "title": v.get("title"), "cost": v.get("cost"),
                                "enabled": v.get("is_enabled"), "available": v.get("is_available")}
                               for v in prod["variants"]],
                  "shipping": ship}
    (OUT / "costs.json").write_text(json.dumps(out, indent=2))
    print("wrote", OUT / "costs.json")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only")
    ap.add_argument("--costs", action="store_true")
    a = ap.parse_args()
    costs(a) if a.costs else create(a)
