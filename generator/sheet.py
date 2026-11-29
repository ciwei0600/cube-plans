"""
Printable A4 sheets, called from build.py. One PDF per layout: 4, 6 or 8 cells per page (2 columns).
Page 1 starts with a parts strip ("先找出这 N 块积木"); then one cell per step; the finished
model gets a cell only if it fits on the last page without adding a page.
Step cell: big step number + new parts (thumbnails, "N×") on the left, model on the right.
All step pictures use the same crop, so the model keeps its scale from step to step.
"""
import os
import numpy as np
from PIL import Image, ImageDraw
from render import font

DPI = 200
MM = DPI / 25.4
PW, PH = round(210 * MM), round(297 * MM)
MARGIN = round(9 * MM)
COLS = 2
GAP_X, GAP_Y = round(4 * MM), round(3.5 * MM)
HEAD = round(12 * MM)                  # title line
STRIP = round(27 * MM)                 # parts strip (page 1; empty band on later pages keeps cells aligned)
INK = "#1f2a37"
LAYOUT = {   # cells per page -> rows, caption height, left column width, number size, tile size, caption font
    4: dict(rows=2, cap=12, left=30, num=96, tile=150, fcap=32),
    6: dict(rows=3, cap=11, left=27, num=84, tile=124, fcap=29),
    8: dict(rows=4, cap=10.5, left=23, num=66, tile=92, fcap=26),
}


def content_box(img):
    """bbox of everything that is not the vertical-gradient background (sampled at the right edge)."""
    a = np.asarray(img.convert("RGB")).astype(int)
    ys, xs = np.nonzero(np.abs(a - a[:, -1:, :]).sum(2) > 40)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def union(boxes, w, h, pad=14):
    return (max(0, min(b[0] for b in boxes) - pad), max(0, min(b[1] for b in boxes) - pad),
            min(w, max(b[2] for b in boxes) + pad), min(h, max(b[3] for b in boxes) + pad))


def wrap(d, text, f, width, max_lines=2):
    lines, cur = [], ""
    for ch in text:
        if d.textlength(cur + ch, font=f) > width:
            lines.append(cur); cur = ch
        else:
            cur += ch
    lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]; lines[-1] = lines[-1][:-1] + "…"
    return lines


def fit(im, w, h):
    s = min(w / im.width, h / im.height)
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)


def flat(im):
    """gradient background -> white, so pictures sit cleanly in the white cell"""
    a = np.asarray(im.convert("RGB")).astype(int)
    out = a.copy(); out[np.abs(a - a[:, -1:, :]).sum(2) <= 40] = 255
    return Image.fromarray(out.astype(np.uint8))


def make_pdf(od, m, age_name, pieces, inv_tiles, steps, done_img, per):
    L = LAYOUT[per]; rows = L["rows"]
    cap_h, left = round(L["cap"] * MM), round(L["left"] * MM)
    top = MARGIN + HEAD + STRIP
    cw = (PW - 2 * MARGIN - (COLS - 1) * GAP_X) // COLS
    ch = (PH - top - MARGIN - (rows - 1) * GAP_Y) // rows
    ih = ch - cap_h - 12
    W, Hh = steps[0]["raw"].size
    crop = union([content_box(s["raw"]) for s in steps], W, Hh)
    done_pic = flat(done_img.crop(union([content_box(done_img)], *done_img.size, 30)))
    fnum, fq, fcap = font(L["num"], True), font(max(24, L["tile"] // 4), True), font(L["fcap"])

    def strip(pg, d):
        y = MARGIN + HEAD
        d.rounded_rectangle([MARGIN, y, PW - MARGIN, y + STRIP - GAP_Y], radius=18, fill="white", outline="#c9d2dc", width=3)
        f = font(30, True)
        d.text((MARGIN + 18, y + 14), "先找出", font=f, fill=INK)
        d.text((MARGIN + 18, y + 54), f"这 {pieces} 块", font=f, fill=INK)
        x0 = MARGIN + 18 + round(d.textlength(f"这 {pieces} 块", font=f)) + 30
        n = len(inv_tiles)
        slot = min(round(30 * MM), (PW - MARGIN - 12 - x0) // n)
        tw = min(STRIP - GAP_Y - 60, slot - 10)
        for i, (im, q, color, typ) in enumerate(inv_tiles):
            cx = x0 + i * slot
            pg.paste(im.resize((tw, tw), Image.LANCZOS).convert("RGB"), (cx, y + 6))
            d.text((cx + 4, y + 6 + tw - 2), f"{q}×", font=font(28, True), fill=INK)

    def step_cell(pg, d, x, y, n, s):
        d.text((x + 16, y + 2), str(n), font=fnum, fill=INK)
        tiles = s["tiles"]
        two = len(tiles) > 2
        tw = (left - 34) // 2 if two else min(L["tile"], left - 30)
        ty = y + 14 + round(L["num"] * 1.15)
        for i, (im, q) in enumerate(tiles):
            if two:
                tx = x + 12 + (i % 2) * (tw + 6)
                if i and i % 2 == 0:
                    ty += tw + 34
            else:
                tx = x + 14
                if i:
                    ty += tw + 34
            d.rounded_rectangle([tx - 4, ty - 4, tx + tw + 4, ty + tw + 30], radius=10, outline=INK, width=2)
            pg.paste(im.resize((tw, tw), Image.LANCZOS), (tx, ty))
            d.text((tx + 4, ty + tw - 6), f"{q}×", font=fq, fill=INK)
        pic = fit(flat(s["raw"].crop(crop)), cw - left - 12, ih)
        pg.paste(pic, (x + left + (cw - left - 12 - pic.width) // 2, y + 6 + (ih - pic.height) // 2))

    def done_cell(pg, d, x, y):
        pic = fit(done_pic, cw - 24, ih)
        pg.paste(pic, (x + (cw - pic.width) // 2, y + 6 + (ih - pic.height) // 2))

    cells = [(step_cell, (i, s), f"{i}. {s['text']}") for i, s in enumerate(steps, 1)]
    if len(cells) % per:                                    # room left on the last page
        cells.append((done_cell, (), "完成啦！"))
    npages = (len(cells) + per - 1) // per
    pages = []
    for pi in range(npages):
        pg = Image.new("RGB", (PW, PH), "white"); d = ImageDraw.Draw(pg)
        d.text((MARGIN, MARGIN - 8), m["name"], font=font(40, True), fill=INK)
        sub = f"{age_name} · {pieces} 块 · {len(steps)} 步" + (f" · 第 {pi + 1}/{npages} 页" if npages > 1 else "")
        d.text((PW - MARGIN - d.textlength(sub, font=font(24)), MARGIN + 8), sub, font=font(24), fill="#6b7480")
        if pi == 0:
            strip(pg, d)
        for k, (fn, arg, cap) in enumerate(cells[pi * per:(pi + 1) * per]):
            r, c = divmod(k, COLS)
            x = MARGIN + c * (cw + GAP_X); y = top + r * (ch + GAP_Y)
            d.rounded_rectangle([x, y, x + cw, y + ch], radius=18, outline="#c9d2dc", width=3)
            fn(pg, d, x, y, *arg)
            for j, ln in enumerate(wrap(d, cap, fcap, cw - 28)):
                d.text((x + 14, y + 6 + ih + 4 + j * round(L["fcap"] * 1.3)), ln, font=fcap, fill=INK)
        pages.append(pg)
    out = f"{m['id']}-A4-{per}.pdf"
    pages[0].save(os.path.join(od, out), save_all=True, append_images=pages[1:], resolution=DPI)
    pages[0].resize((PW // 2, PH // 2), Image.LANCZOS).save(os.path.join(od, f"sheet{per}.png"), optimize=True)
    return {"file": out, "pages": npages, "preview": f"sheet{per}.png"}
