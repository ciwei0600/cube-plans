#!/usr/bin/env python3
"""Create a linked visual index and one A4 page per finished model."""
import io
import json
from pathlib import Path
import sys

from PIL import Image, ImageDraw
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from sheet import DPI, MM, PW, PH, MARGIN, INK, MUTED, font

COLS, ROWS = 3, 5
PER_PAGE = COLS * ROWS
TOP = round(34 * MM)
CW = (PW - 2 * MARGIN) // COLS
CH = (PH - TOP - MARGIN) // ROWS


def cell(i):
    return MARGIN + (i % COLS) * CW, TOP + (i % PER_PAGE // COLS) * CH


def contents_page(data, entries, start, count):
    page = Image.new("RGB", (PW, PH), "white")
    draw = ImageDraw.Draw(page)
    draw.text((MARGIN, MARGIN), "磁力方块 · 成品图册", font=font(56, True), fill=INK)
    draw.text((PW - MARGIN, MARGIN + 40), f"目录   {start // PER_PAGE + 1} / {count}",
              font=font(32), fill=MUTED, anchor="rm")
    draw.text((MARGIN, MARGIN + 90), f"共 {len(entries)} 款   /   每款一页 A4，含正面和背面",
              font=font(30), fill=MUTED)
    for i, (label, plan) in enumerate(entries[start:start + PER_PAGE], start):
        x, y = cell(i)
        draw.rounded_rectangle((x + 8, y + 8, x + CW - 8, y + CH - 8),
                               radius=16, outline="#c9d2dc", width=3)
        with Image.open(data / plan["id"] / plan["cover"]) as image:
            image.thumbnail((CW - 40, CH - 150), Image.Resampling.LANCZOS)
            page.paste(image, (x + (CW - image.width) // 2, y + 18))
        draw.text((x + 30, y + CH - 103), plan["name"], font=font(34, True), fill=INK, anchor="lm")
        draw.text((x + CW - 30, y + CH - 103), f"第 {count + i + 1} 页",
                  font=font(28), fill=MUTED, anchor="rm")
        draw.text((x + 30, y + CH - 51), f"{label} · {plan['pieces']} 块",
                  font=font(26), fill=MUTED, anchor="lm")
    buf = io.BytesIO()
    page.save(buf, format="PDF", resolution=DPI, quality=92)
    return PdfReader(buf).pages[0]


def main():
    data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data"
    index = data / "index.json"
    idx = json.loads(index.read_text(encoding="utf-8"))
    entries = [(f"{age['name']} · {theme['name']}", p)
               for age in idx["ages"] for theme in idx["themes"] for p in idx["plans"]
               if p["age"] == age["id"] and p["theme"] == theme["id"]]
    if not entries or len(entries) != len(idx["plans"]):
        raise ValueError("Check age and theme for every plan")
    count = (len(entries) + PER_PAGE - 1) // PER_PAGE
    writer = PdfWriter()
    writer.add_metadata({"/Title": "磁力方块 · 成品图册"})
    for start in range(0, len(entries), PER_PAGE):
        writer.add_page(contents_page(data, entries, start, count))
    for i, (_, plan) in enumerate(entries):
        pages = PdfReader(data / plan["id"] / plan["pdf"]).pages
        if len(pages) != 1:
            raise ValueError(f"{plan['id']} must fit on one page")
        writer.add_page(pages[0])
        writer.add_outline_item(title=plan["name"], page_number=count + i)
        x, y = cell(i)
        # PDF coordinates start at the lower left and use points.
        rect = tuple(round(v * 72 / DPI, 2) for v in (x, PH - y - CH, x + CW, PH - y))
        writer.add_annotation(i // PER_PAGE, Link(rect=rect, target_page_index=count + i))
    path = data / "all-plans.pdf"
    writer.write(path)
    idx["bundle"] = {"file": path.name, "pages": len(writer.pages), "plans": len(entries),
                     "mb": round(path.stat().st_size / 1e6, 1)}
    index.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    print(idx["bundle"])


if __name__ == "__main__":
    main()
