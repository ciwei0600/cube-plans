#!/usr/bin/env python3
"""
Per-age PDF bundles for printing everything at once: data/bundle-<age>-<per>.pdf (per = 4 / 6 / 8 cells per page).
A contents page (thumbnail, name, page number, grouped by theme) followed by every plan's own A4 PDF,
each plan starting on a new page. Writes "bundles" into index.json. Run after build.py (build.py calls it).
Usage: python3 bundle.py [data_dir]
"""
import io, json, os, sys
from PIL import Image, ImageDraw
from pypdf import PdfReader, PdfWriter
from render import font
from sheet import DPI, MM, PW, PH, MARGIN, INK

DATA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
COLS, ROWS = 3, 5                       # contents entries per page
TOP = round(34 * MM)


def contents_pages(title, sub, entries):
    """entries: [(theme_label or None, plan dict, first page)] -> list of PIL pages"""
    per = COLS * ROWS
    cw = (PW - 2 * MARGIN) // COLS
    ch = (PH - TOP - MARGIN) // ROWS
    pages = []
    for k in range(0, len(entries), per):
        pg = Image.new("RGB", (PW, PH), "white"); d = ImageDraw.Draw(pg)
        d.text((MARGIN, MARGIN), title, font=font(60, True), fill=INK)
        d.text((MARGIN, MARGIN + 92), sub, font=font(28), fill="#6b7480")
        for i, (theme, p, start) in enumerate(entries[k:k + per]):
            x = MARGIN + (i % COLS) * cw; y = TOP + (i // COLS) * ch
            d.rounded_rectangle([x + 8, y + 8, x + cw - 8, y + ch - 8], radius=16, outline="#c9d2dc", width=3)
            im = Image.open(os.path.join(DATA, p["id"], p["cover"])).convert("RGB")
            th = ch - 150
            im = im.resize((round(im.width * th / im.height), th), Image.LANCZOS)
            if im.width > cw - 40:
                im = im.crop(((im.width - (cw - 40)) // 2, 0, (im.width + cw - 40) // 2, th))
            pg.paste(im, (x + (cw - im.width) // 2, y + 18))
            d.text((x + 24, y + th + 26), p["name"], font=font(34, True), fill=INK)
            d.text((x + 24, y + th + 76), f"{theme} · {p['pieces']} 块 · 第 {start} 页", font=font(24), fill="#6b7480")
        pages.append(pg)
    return pages


def main():
    idx_path = os.path.join(DATA, "index.json")
    idx = json.load(open(idx_path, encoding="utf-8"))
    tname = {t["id"]: f"{t['name']}" for t in idx["themes"]}
    order = {t["id"]: i for i, t in enumerate(idx["themes"])}
    bundles = {}
    for age in idx["ages"]:
        plans = sorted([p for p in idx["plans"] if p["age"] == age["id"]], key=lambda p: order.get(p["theme"], 99))
        if not plans:
            continue
        bundles[age["id"]] = {}
        for per in ("4", "6", "8"):
            n_contents = -(-len(plans) // (COLS * ROWS))
            entries, page = [], n_contents + 1
            for p in plans:
                entries.append((tname.get(p["theme"], ""), p, page))
                page += p["pdfs"][per]["pages"]
            total = page - 1
            sub = f"{len(plans)} 份图纸 · 共 {total} 页 · 一页 {per} 张 · 打印选 A4、实际大小（100%）"
            w = PdfWriter()
            buf = io.BytesIO()
            cps = contents_pages(f"磁力方块图纸合集 · {age['name']}", sub, entries)
            cps[0].save(buf, format="PDF", save_all=True, append_images=cps[1:], resolution=DPI)
            buf.seek(0)
            for pg in PdfReader(buf).pages:
                w.add_page(pg)
            for p in plans:
                for pg in PdfReader(os.path.join(DATA, p["id"], p["pdfs"][per]["file"])).pages:
                    w.add_page(pg)
            fn = f"bundle-{age['id']}-{per}.pdf"
            with open(os.path.join(DATA, fn), "wb") as f:
                w.write(f)
            bundles[age["id"]][per] = {"file": fn, "pages": total, "plans": len(plans),
                                       "mb": round(os.path.getsize(os.path.join(DATA, fn)) / 1e6, 1)}
            print(f"{fn}: {len(plans)} plans, {total} pages", flush=True)
    idx = json.load(open(idx_path, encoding="utf-8"))          # re-read: keep anything written meanwhile
    idx["bundles"] = bundles
    json.dump(idx, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
