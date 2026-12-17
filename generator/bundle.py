#!/usr/bin/env python3
"""Build the full collection, individual sheets and a printable 15-cube challenge."""
from io import BytesIO
import json
from pathlib import Path
import sys
import time

from pypdf import PdfReader, PdfWriter
from sheet import PER_PAGE, make_pdf


def write_collection(data, plans, filename, title, *, individual=None):
    writer = PdfWriter()
    writer.add_metadata({"/Title": title})
    for start in range(0, len(plans), PER_PAGE):
        group = plans[start:start + PER_PAGE]
        page = start // PER_PAGE
        sheet = make_pdf(data, group)
        writer.add_page(PdfReader(BytesIO(sheet)).pages[0])
        if individual:
            name = f"{individual}-{page + 1:02d}.pdf"
            (data / name).write_bytes(sheet)
            for plan in group:
                plan["pdf" if individual == "sheet" else "flat_pdf"] = name
        for plan in group:
            writer.add_outline_item(title=plan["name"], page_number=page)
    path = data / filename
    writer.write(path)
    return {"file": path.name, "pages": len(writer.pages), "plans": len(plans),
            "per_page": PER_PAGE, "mb": round(path.stat().st_size / 1e6, 1)}


def main():
    data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data"
    index = data / "index.json"
    idx = json.loads(index.read_text(encoding="utf-8"))
    plans = [p for age in idx["ages"] for theme in idx["themes"] for p in idx["plans"]
             if p["age"] == age["id"] and p["theme"] == theme["id"]]
    if not plans or len(plans) != len(idx["plans"]):
        raise ValueError("Check age and theme for every plan")
    # Keep existing sheets in order, filling the last empty slot before adding sheets.
    challenge = [p for p in plans if p.get("collection") == "challenge15"]
    plans = [p for p in plans if p.get("collection") != "challenge15"] + challenge
    idx["plans"] = plans
    idx["bundle"] = write_collection(data, plans, "all-plans.pdf", "磁力方块 · 成品图册", individual="sheet")
    flat = [p for p in plans if p["age"] == "3-4"]
    idx["flat34"] = write_collection(data, flat, "flat-3-4.pdf", "磁力方块 · 3–4 岁平面图册", individual="flat")
    idx["challenge15"] = write_collection(data, challenge, "challenge-15.pdf", "磁力方块 · 13–15 块进阶款")
    idx["version"] = time.strftime("%Y%m%d%H%M%S")
    index.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    print(idx["bundle"], idx["challenge15"])


if __name__ == "__main__":
    main()
