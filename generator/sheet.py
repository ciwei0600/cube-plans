"""Six finished models per portrait A4, in reading order."""
from functools import lru_cache
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DPI = 300
MM = DPI / 25.4
PW, PH = round(210 * MM), round(297 * MM)
MARGIN = round(9 * MM)
GAP = round(4 * MM)
COLS, ROWS = 2, 3
PER_PAGE = COLS * ROWS
INK = "#1f2a37"
MUTED = "#536477"


@lru_cache
def font(size, bold=False):
    weight = "Bold" if bold else "Regular"
    for folder in ("/usr/share/fonts/opentype/noto", "/usr/share/fonts/noto-cjk"):
        path = Path(folder) / f"NotoSansCJK-{weight}.ttc"
        if path.exists():
            return ImageFont.truetype(str(path), size, index=2)
    mac = Path("/System/Library/Fonts") / ("STHeiti Medium.ttc" if bold else "STHeiti Light.ttc")
    if mac.exists():
        return ImageFont.truetype(str(mac), size, index=1)
    raise SystemExit("Install Noto Sans CJK (fonts-noto-cjk)")


def make_pdf(data, plans):
    if not 1 <= len(plans) <= PER_PAGE:
        raise ValueError("Expected one to six models")
    page = Image.new("RGB", (PW, PH), "white")
    draw = ImageDraw.Draw(page)
    width = (PW - 2 * MARGIN - GAP) // COLS
    height = (PH - 2 * MARGIN - 2 * GAP) // ROWS
    for i, plan in enumerate(plans):
        row, col = divmod(i, COLS)
        x = MARGIN + col * (width + GAP)
        y = MARGIN + row * (height + GAP)
        with Image.open(data / plan["id"] / plan["done"][0]) as front:
            front.thumbnail((width - 16, height - 160), Image.Resampling.LANCZOS)
            page.paste(front, (x + (width - front.width) // 2, y + (height - 120 - front.height) // 2))
        draw.rounded_rectangle((x, y, x + width, y + height), radius=26, outline="#cbd5df", width=3)
        draw.text((x + 48, y + height - 94), plan["name"], font=font(60, True), fill=INK, anchor="lm")
        draw.text((x + width - 48, y + height - 94), f"{plan['pieces']} 块",
                  font=font(46), fill=MUTED, anchor="rm")
    title = "磁力方块 · " + "、".join(p["name"] for p in plans)
    output = BytesIO()
    page.save(output, format="PDF", resolution=DPI, quality=94, title=title)
    return output.getvalue()
