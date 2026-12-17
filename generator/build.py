#!/usr/bin/env python3
"""Render the front and back of each finished design: build.py [out_dir] [plan_id ...]."""
import json
from pathlib import Path
import sys
import time

from PIL import Image
from cubes import Scene, validate_steps
from plans import MODELS, AGES, THEMES, CAM_3D


def final_image(cubes, cam):
    scene = Scene(1440, 1080)
    for cube in cubes:
        scene.cube(cube)
    return scene.shot(cam)


def build(model, out):
    # The construction groups remain internal to the geometry validator.
    cubes = validate_steps(model["steps"])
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
