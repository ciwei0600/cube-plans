#!/usr/bin/env python3
"""Lay out the finished models once for both the individual sheets and the collection."""
import json
from pathlib import Path
import sys
import time

from pypdf import PdfReader, PdfWriter
from sheet import PER_PAGE, make_pdf


def main():
    data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data"
    index = data / "index.json"
    idx = json.loads(index.read_text(encoding="utf-8"))
    plans = [p for age in idx["ages"] for theme in idx["themes"] for p in idx["plans"]
             if p["age"] == age["id"] and p["theme"] == theme["id"]]
    if not plans or len(plans) != len(idx["plans"]):
        raise ValueError("Check age and theme for every plan")
    writer = PdfWriter()
    writer.add_metadata({"/Title": "磁力方块 · 成品图册"})
    for start in range(0, len(plans), PER_PAGE):
        group = plans[start:start + PER_PAGE]
        page = start // PER_PAGE
        filename = f"sheet-{page + 1:02d}.pdf"
        make_pdf(data, filename, group)
        writer.add_page(PdfReader(data / filename).pages[0])
        for plan in group:
            plan["pdf"] = filename
            writer.add_outline_item(title=plan["name"], page_number=page)
    path = data / "all-plans.pdf"
    writer.write(path)
    idx["plans"] = plans
    idx["version"] = time.strftime("%Y%m%d%H%M%S")
    idx["bundle"] = {"file": path.name, "pages": len(writer.pages), "plans": len(plans),
                     "per_page": PER_PAGE, "mb": round(path.stat().st_size / 1e6, 1)}
    index.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    print(idx["bundle"])


if __name__ == "__main__":
    main()
