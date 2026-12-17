#!/usr/bin/env python3
"""Render the front and back of each finished design: build.py [out_dir] [plan_id ...]."""
import json
from pathlib import Path
import sys
import time

from PIL import Image, ImageDraw, ImageColor, ImageOps
from cubes import MATS, Scene, validate_steps
from plans import MODELS, AGES, THEMES, CAM_3D


def final_image(cubes, cam):
    scene = Scene(1440, 1080)
    for cube in cubes:
        scene.cube(cube)
    return scene.shot(cam)


def flat_image(cubes):
    """One square per cube. A second depth would hide pieces in this drawing."""
    if len({c.y for c in cubes}) != 1:
        raise ValueError("3–4 岁图纸必须是单层平面")
    left, top = min(c.x for c in cubes), max(c.z for c in cubes)
    cols = max(c.x for c in cubes) - left + 1
    rows = top - min(c.z for c in cubes) + 1
    img = Image.new("RGB", (1440, 1080), "white")
    size = min(1300 // cols, 972 // rows)
    draw = ImageDraw.Draw(img)
    gap = max(2, size // 80)
    for c in cubes:
        x = (img.width - cols * size) // 2 + (c.x - left) * size
        y = (img.height - rows * size) // 2 + (top - c.z) * size
        color = ImageColor.getrgb(MATS[c.mat][1])
        edge = tuple(int(channel * 0.70) for channel in color)
        draw.rounded_rectangle((x + gap, y + gap, x + size - gap - 1, y + size - gap - 1),
                               radius=size // 14, fill=color, outline=edge, width=max(3, size // 48))
    return img


def build(model, out):
    # The construction groups remain internal to the geometry validator.
    cubes = validate_steps(model["steps"])
    if model["age"] == "3-4":
        front = flat_image(cubes)
        back = ImageOps.mirror(front)
    else:
        x, y, z = model.get("cam", CAM_3D)
        front = final_image(cubes, (x, y, z))
        # Flat symmetrical designs look identical after a half turn. Show the
        # opposite edge on screen for them, and the hidden faces for 3D builds.
        flat = len({c.y for c in cubes}) == 1
        back = final_image(cubes, (x if flat else -x, -y, z))
    folder = out / model["id"]
    folder.mkdir(exist_ok=True)
    views = ["done.png", "done_back.png"]
    for image, filename in zip((front, back), views):
        image.save(folder / filename)
    front.resize((800, 600), Image.Resampling.LANCZOS).save(folder / "cover.jpg", quality=88)
    keys = ("id", "name", "age", "level", "minutes", "desc", "theme", "collection")
    return {key: model[key] for key in keys if key in model} | {
        "pieces": len(cubes), "cover": "cover.jpg", "done": views,
        "updated": time.strftime("%Y-%m-%d"),
    }


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data"
    only = set(sys.argv[2:])
    if "--flat34" in only:
        only.remove("--flat34")
        only.update(m["id"] for m in MODELS if m["age"] == "3-4")
    unknown = only - {m["id"] for m in MODELS}
    if unknown:
        raise SystemExit(f"Unknown plan IDs: {sorted(unknown)}")
    out.mkdir(parents=True, exist_ok=True)
    index = out / "index.json"
    old = {}
    if only and index.exists():
        # Never carry a previous generation of step sheets into the new catalogue.
        old = {p["id"]: p for p in json.loads(index.read_text(encoding="utf-8"))["plans"] if "pdf" in p}
    plans = []
    for model in MODELS:
        pid = model["id"]
        if pid in old and pid not in only:
            plans.append(old[pid])
        else:
            print("building", pid, flush=True)
            plans.append(build(model, out))
    payload = {"ages": AGES, "themes": THEMES, "version": time.strftime("%Y%m%d%H%M%S"), "plans": plans}
    index.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(plans)} plans -> {out}")


if __name__ == "__main__":
    main()
