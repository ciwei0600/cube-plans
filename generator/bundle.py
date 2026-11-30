#!/usr/bin/env python3
"""
One PDF with every plan, for printing everything at once: data/all-plans.pdf.
Contents page(s) (thumbnail, name, age · theme, page number) followed by every plan's own A4 PDF, ordered by
age then theme, each age in its recommended cells-per-page layout, each plan starting on a new page.
Writes "bundle" into index.json. Run after build.py (build.py calls it).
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
    tname = {t["id"]: t["name"] for t in idx["themes"]}
    order = {t["id"]: i for i, t in enumerate(idx["themes"])}
    groups = []                                         # (age, recommended cells per page, plans)
    for age in idx["ages"]:
        plans = sorted([p for p in idx["plans"] if p["age"] == age["id"]], key=lambda p: order.get(p["theme"], 99))
        if plans:
            groups.append((age, str(age["per_page"]), plans))
    allp = [p for _, _, ps in groups for p in ps]
    page = -(-len(allp) // (COLS * ROWS)) + 1
    entries = []
    for age, per, plans in groups:
        for p in plans:
            entries.append((f"{age['name']} · {tname.get(p['theme'], '')}", p, page))
            page += p["pdfs"][per]["pages"]
    total = page - 1
    sub = f"{len(allp)} 份图纸 · 共 {total} 页 · " + "、".join(f"{a['name']}一页 {per} 张" for a, per, _ in groups) + " · 打印选 A4、实际大小（100%）"
    w, buf = PdfWriter(), io.BytesIO()
    cps = contents_pages("磁力方块图纸 · 全部图纸合集", sub, entries)
    cps[0].save(buf, format="PDF", save_all=True, append_images=cps[1:], resolution=DPI)
    buf.seek(0)
    for pg in PdfReader(buf).pages:
        w.add_page(pg)
    for age, per, plans in groups:
        for p in plans:
            for pg in PdfReader(os.path.join(DATA, p["id"], p["pdfs"][per]["file"])).pages:
                w.add_page(pg)
    fn = "all-plans.pdf"
    with open(os.path.join(DATA, fn), "wb") as f:
        w.write(f)
    for old in os.listdir(DATA):                        # earlier per-age bundles
        if old.startswith("bundle-") and old.endswith(".pdf"):
            os.remove(os.path.join(DATA, old))
    print(f"{fn}: {len(allp)} plans, {total} pages", flush=True)
    idx = json.load(open(idx_path, encoding="utf-8"))          # re-read: keep anything written meanwhile
    idx.pop("bundles", None)
    idx["bundle"] = {"file": fn, "pages": total, "plans": len(allp),
                     "mb": round(os.path.getsize(os.path.join(DATA, fn)) / 1e6, 1)}
    json.dump(idx, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
