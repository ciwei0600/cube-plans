#!/usr/bin/env python3
"""
Build instruction images + A4 PDFs + index.json for all designs in plans.py.
Usage: python3 build.py [out_dir] [plan_id ...]     (default out_dir: ../data)
"""
import json, math, os, sys, time
from PIL import Image, ImageDraw
from cubes import E, MATS, full_name, ORDER, Scene, thumb as _thumb, validate_steps
from render import font
from plans import MODELS, AGES, THEMES, SIZE, CAM_SIDE
from sheet import make_pdf

AGE_NAME = {a["id"]: a["name"] for a in AGES}
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
ONLY = set(sys.argv[2:])
W_, H_ = 1200, 900
LIFT = 1.7 * E
CAM = CAM_SIDE
_TH = {}


def thumb(mat, size):
    if (mat, size) not in _TH:
        _TH[(mat, size)] = _thumb(mat, size)
    return _TH[(mat, size)]


def save(img, path):
    img.convert("P", palette=Image.ADAPTIVE, colors=256).save(path, optimize=True)


def bounds_of(cubes, lift=0.0):
    pts = []
    for c in cubes:
        pts += [(c.x * E - 2, c.y * E - 2, c.z * E + lift), ((c.x + 1) * E + 2, (c.y + 1) * E + 2, (c.z + 1) * E + lift)]
    return pts


def group(cubes):
    out = {}
    for c in cubes:
        out[c.mat] = out.get(c.mat, 0) + 1
    return sorted(out.items(), key=lambda t: ORDER.index(t[0]))


def callout(img, cubes):
    g = group(cubes)
    d = ImageDraw.Draw(img)
    tw = 130 if len(g) <= 3 else 108
    bw, bh = len(g) * (tw + 16) + 24, tw + 76
    x0, y0 = 30, 140
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=18, fill="#ffffff", outline="#1f2a37", width=3)
    for i, (mat, n) in enumerate(g):
        cx = x0 + 18 + i * (tw + 16)
        img.paste(thumb(mat, tw), (cx, y0 + 8))
        d.text((cx + 4, y0 + tw + 10), f"{n}×", font=font(28, True), fill="#1f2a37")
        d.text((cx + 4 + d.textlength(f"{n}×", font=font(28, True)) + 4, y0 + tw + 18), MATS[mat], font=font(19), fill="#444")


def badge(img, n, total):
    d = ImageDraw.Draw(img)
    d.text((36, 10), str(n), font=font(110, True), fill="#1f2a37")
    x = 36 + d.textlength(str(n), font=font(110, True)) + 10
    d.text((x, 74), f"/ {total}", font=font(34), fill="#6b7480")


def step_image(placed, new, frame, cam, n, total):
    s = Scene(W_, H_)
    for c in placed:
        s.cube(c)
    for c in new:
        s.cube(c, offset=(0, 0, LIFT), new=True)
    occ_new = {c.pos() for c in new}
    for c in new:
        if (c.x, c.y, c.z - 1) in occ_new:
            continue                                   # stacked on another new cube: one arrow is enough
        cx, cy = (c.x + 0.5) * E, (c.y + 0.5) * E
        s.arrow((cx, cy, c.z * E + LIFT - 2), (cx, cy, c.z * E + 3), radius=2.4)
    img = s.shot(cam, zoom=0.86, frame=frame, shift=(0.12, -0.04))
    raw = img.copy()
    badge(img, n, total)
    callout(img, new)
    return img, raw


def final_image(cubes, cam, w=W_, h=H_, zoom=0.9):
    s = Scene(w, h)
    for c in cubes:
        s.cube(c)
    return s.shot(cam, zoom=zoom)


def inventory_image(cubes):
    g = group(cubes)
    cols = 4 if len(g) > 6 else 3
    rows = math.ceil(len(g) / cols)
    tw, gap = 200, 24
    w = cols * (tw + gap) + gap + 40
    h = 110 + rows * (tw + 96) + 20
    img = Image.new("RGB", (w, h), "#ffffff")
    d = ImageDraw.Draw(img)
    d.text((40, 24), f"方块清单 · 共 {len(cubes)} 块", font=font(42, True), fill="#1f2a37")
    for i, (mat, n) in enumerate(g):
        cx = 40 + (i % cols) * (tw + gap); cy = 100 + (i // cols) * (tw + 96)
        d.rounded_rectangle([cx - 6, cy - 6, cx + tw + 6, cy + tw + 80], radius=16, fill="#f3f6fa")
        img.paste(thumb(mat, tw), (cx, cy))
        d.text((cx + 6, cy + tw + 4), f"{n}×", font=font(36, True), fill="#1f2a37")
        d.text((cx + 6 + d.textlength(f"{n}×", font=font(36, True)) + 8, cy + tw + 14), full_name(mat), font=font(22), fill="#333")
    return img


def build(m):
    cubes = validate_steps(m["steps"])
    cam = m.get("cam", CAM)
    od = os.path.join(OUT, m["id"]); os.makedirs(od, exist_ok=True)
    frame = bounds_of(cubes)
    for s in m["steps"]:
        frame += bounds_of(s["add"], LIFT)
    steps, placed, sheet_steps = [], [], []
    for i, s in enumerate(m["steps"], 1):
        img, raw = step_image(placed, s["add"], frame, cam, i, len(m["steps"]))
        fn = f"step{i:02d}.png"; save(img, os.path.join(od, fn))
        g = group(s["add"])
        sheet_steps.append({"raw": raw, "text": s["text"], "tiles": [(thumb(mat, 120), n) for mat, n in g]})
        steps.append({"img": fn, "text": s["text"], "parts": [f"{n}× {full_name(mat)}" for mat, n in g]})
        placed += s["add"]
    done_img = final_image(cubes, cam)
    save(done_img, os.path.join(od, "done.png"))
    back = (-cam[0] * 0.9, -cam[1] * 0.9, cam[2])
    save(final_image(cubes, back), os.path.join(od, "done_back.png"))
    final_image(cubes, cam, 800, 600, zoom=0.84).convert("RGB").save(os.path.join(od, "cover.jpg"), quality=86)
    save(inventory_image(cubes), os.path.join(od, "parts.png"))
    inv_tiles = [(thumb(mat, 120), n, "", MATS[mat]) for mat, n in group(cubes)]
    pdfs = {str(n): make_pdf(od, m, AGE_NAME.get(m["age"], ""), len(cubes), inv_tiles, sheet_steps, done_img, n)
            for n in (4, 6, 8)}
    return {"id": m["id"], "name": m["name"], "age": m["age"], "level": m["level"], "minutes": m["minutes"],
            "desc": m["desc"], "tip": m["tip"], "size": SIZE, "pieces": len(cubes), "cover": "cover.jpg",
            "inventory_img": "parts.png", "pdfs": pdfs, "theme": m["theme"], "done": ["done.png", "done_back.png"],
            "parts": [{"name": full_name(mat), "qty": n} for mat, n in group(cubes)], "steps": steps,
            "updated": time.strftime("%Y-%m-%d")}


def main():
    os.makedirs(OUT, exist_ok=True)
    idx_path = os.path.join(OUT, "index.json")
    old = {}
    if os.path.exists(idx_path):
        old = {p["id"]: p for p in json.load(open(idx_path, encoding="utf-8")).get("plans", [])}
    plans = []
    for m in MODELS:
        if ONLY and m["id"] not in ONLY and m["id"] in old:
            plans.append(old[m["id"]]); continue
        print("building", m["id"], flush=True)
        plans.append(build(m))
    mats = [{"id": k, "name": full_name(k)} for k, v in MATS.items()]
    for k in MATS:
        thumb(k, 160).save(os.path.join(OUT, f"mat-{k}.png"))
    json.dump({"ages": AGES, "themes": THEMES, "mats": mats, "version": time.strftime("%Y%m%d%H%M%S"), "plans": plans},
              open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(plans)} plans -> {OUT}")


if __name__ == "__main__":
    main()
