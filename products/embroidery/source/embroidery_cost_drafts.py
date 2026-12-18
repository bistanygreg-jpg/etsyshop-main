"""Stitched golf line: UNPUBLISHED embroidery cost-check drafts in the Printify eBay shop (Reach, Dec 18, 2026).

Adds embroidered candidates that the Dec 15 drafts (crest_cost_drafts.py) did not cover. Never publishes.
Art: Bob's v2 Marsh Heron at true stitch size (chest 2.09 in wide, cap 1.82 in wide).
Usage:  .venv/bin/python tools/shirts/embroidery_cost_drafts.py --dry-run [--only key1,key2]
        .venv/bin/python tools/shirts/embroidery_cost_drafts.py            # create (skips keys already made)
        .venv/bin/python tools/shirts/embroidery_cost_drafts.py --costs    # read cost of every variant
Assumes Printify embroidery areas are 300 px per inch (Printify guide: left chest 4x4 in = 1200x1200 px).
"""
import argparse, base64, json, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import printify as P

EBAY_SHOP = "30111742"
OUT = ROOT / "products/ebay/crest-line/cost-check"
DRAFTS = OUT / "embroidery-drafts.json"
COSTS = OUT / "embroidery-costs.json"
CHEST = ROOT / "products/ebay/crest-line/v2/heron_chest_2.09in_300dpi.png"
CAP = ROOT / "products/ebay/crest-line/v2/heron_cap_1.82in_300dpi.png"

# key: blueprint, provider, embroidery position, colours to enable (cost is read for every variant anyway)
CANDIDATES = {
    "polo_gildan64800_99": dict(name="Golf Polo (Gildan 64800)", bp=1750, pv=99, pos="front_left_chest", art="chest",
                                colors=["White", "Sport Grey", "Navy", "Black"]),
    "polo_st740_217":      dict(name="Golf Polo (Sport-Tek ST740)", bp=1984, pv=217, pos="front_left_chest", art="chest",
                                colors=["White", "Grey Concrete", "True Navy", "Forest Green"]),
    "crew_gildan18000_217": dict(name="Crewneck (Gildan 18000)", bp=49, pv=217, pos="front_left_chest", art="chest",
                                colors=["Sand", "Ash", "Sport Grey", "White"]),
    "crew_cc1566_29":      dict(name="Crewneck (Comfort Colors 1566)", bp=1296, pv=29, pos="front_left_chest", art="chest",
                                colors=["White", "Grey", "Blue Spruce", "Pepper"]),
    "crew_lane7_99":       dict(name="Crewneck (Lane Seven LS11004)", bp=1687, pv=99, pos="front_left_chest", art="chest",
                                colors=["Salt and Pepper", "Navy Blue", "Terra Brown"]),
    "crew_gildan18000_61": dict(name="Crewneck (Gildan 18000, Dimona)", bp=49, pv=61, pos="front_left_chest", art="chest",
                                colors=["Sand", "Ash", "Sport Grey", "White"]),
    "qz_st850_217":        dict(name="Quarter-Zip (Sport-Tek ST850)", bp=2023, pv=217, pos="front_left_chest", art="chest",
                                colors=["White", "Charcoal Grey Heather", "True Navy"]),
    "qz_st407_217":        dict(name="Quarter-Zip (Sport-Tek ST407)", bp=2017, pv=217, pos="front_left_chest", art="chest",
                                colors=["Light Grey Heather", "Dark Grey Heather", "True Navy Heather"]),
    "qz_cozyfleece_99":    dict(name="Quarter-Zip Fleece (Port Authority Cozy)", bp=3625, pv=99, pos="left_chest_embroidery", art="chest",
                                colors=["Oatmeal Heather", "Grey Heather", "Charcoal"]),
    "qz_swannies_217":     dict(name="Quarter-Zip (Swannies Emery)", bp=10358, pv=217, pos="left_chest_embroidery", art="chest",
                                colors=["Navy Heather", "Black Heather", "Olive/ Grey Heather"]),
    "cap_6245cm_217":      dict(name="Golf Cap (Yupoong 6245CM)", bp=1447, pv=217, pos="front", art="cap",
                                colors=["Stone", "Khaki", "White", "Navy"]),
    "cap_ccwc0_99":        dict(name="Golf Cap (Comfort Colors washed)", bp=6598, pv=99, pos="front_embroidery", art="cap",
                                colors=["Ivory", "Sandstone", "Granite", "Blue Jean"]),
    "cap_c934_217":        dict(name="Golf Cap (Flexfit pique C934)", bp=5219, pv=217, pos="front_embroidery", art="cap",
                                colors=["White", "Silver", "Navy"]),
}


def call(method, path, body=None):
    for i in range(6):
        try:
            return P.call(method, path, body)
        except SystemExit as e:
            if "429" in str(e):
                time.sleep(20 * (i + 1)); continue
            raise
    raise SystemExit("rate-limited: " + path)


def build(g, image_id, art_px_w):
    vs = call("GET", f"/catalog/blueprints/{g['bp']}/print_providers/{g['pv']}/variants.json")["variants"]
    on = [v for v in vs if v["options"].get("color") in g["colors"]]
    groups = {}
    for v in on:
        ph = [p for p in v["placeholders"] if p["position"] == g["pos"]][0]
        assert "embroid" in str(ph.get("decoration_method", "")).lower(), (g, ph)
        groups.setdefault((ph["width"], ph["height"]), []).append(v["id"])
    areas = [{"variant_ids": ids, "placeholders": [{"position": g["pos"], "images": [
        {"id": image_id, "x": 0.5, "y": 0.5, "scale": round(art_px_w / w, 4), "angle": 0}]}]}
        for (w, h), ids in groups.items()]
    payload = {
        "title": f"DRAFT cost check - embroidery - {g['name']}",
        "description": "Internal cost-check draft for the stitched golf line. Not for sale. Do not publish.",
        "tags": [], "blueprint_id": g["bp"], "print_provider_id": g["pv"],
        "variants": [{"id": v["id"], "price": 6999, "is_enabled": True} for v in on],
        "print_areas": areas,
    }
    return payload, groups


def create(a):
    keys = a.only.split(",") if a.only else list(CANDIDATES)
    OUT.mkdir(parents=True, exist_ok=True)
    results = json.loads(DRAFTS.read_text()) if DRAFTS.exists() else {}
    ids = {"chest": "CHEST_IMAGE_ID", "cap": "CAP_IMAGE_ID"}
    arts = {"chest": CHEST, "cap": CAP}
    from PIL import Image
    widths = {k: Image.open(p).size[0] for k, p in arts.items()}
    if not a.dry_run:
        for k, p in arts.items():
            ids[k] = call("POST", "/uploads/images.json",
                          {"file_name": p.name, "contents": base64.b64encode(p.read_bytes()).decode()})["id"]
    for k in keys:
        if k in results and results[k].get("product_id") and not a.dry_run:
            print(f"{k}: already created ({results[k]['product_id']}), skipping"); continue
        g = CANDIDATES[k]
        payload, groups = build(g, ids[g["art"]], widths[g["art"]])
        print(f"\n== {k}: {payload['title']} | shop {EBAY_SHOP} | {len(payload['variants'])} variants enabled")
        for (w, h), vids in groups.items():
            print(f"   {g['pos']} area {w}x{h}px, art {widths[g['art']]}px wide, scale {round(widths[g['art']] / w, 4)} ({len(vids)} variants)")
        if a.dry_run:
            continue
        try:
            prod = call("POST", f"/shops/{EBAY_SHOP}/products.json", payload)
            results[k] = {"product_id": prod.get("id"), "title": prod.get("title"), "status": "draft (unpublished)"}
            print("   created", prod.get("id"))
        except SystemExit as e:
            results[k] = {"error": str(e)[:500]}
            print("   ERROR", e)
        DRAFTS.write_text(json.dumps(results, indent=2))
        time.sleep(1)


def costs(a):
    results = json.loads(DRAFTS.read_text())
    out = {}
    for k, r in results.items():
        if not r.get("product_id"):
            continue
        prod = call("GET", f"/shops/{EBAY_SHOP}/products/{r['product_id']}.json")
        out[k] = {"product_id": r["product_id"], "published": bool(prod.get("external")),
                  "blueprint": prod.get("blueprint_id"), "provider": prod.get("print_provider_id"),
                  "variants": [{"id": v["id"], "title": v.get("title"), "cost": v.get("cost"),
                                "enabled": v.get("is_enabled"), "available": v.get("is_available")}
                               for v in prod["variants"]]}
        time.sleep(0.5)
    COSTS.write_text(json.dumps(out, indent=2))
    print("wrote", COSTS)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only")
    ap.add_argument("--costs", action="store_true")
    a = ap.parse_args()
    costs(a) if a.costs else create(a)
