"""One printable A4 page per model, showing both finished views."""
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DPI = 200
MM = DPI / 25.4
PW, PH = round(210 * MM), round(297 * MM)
MARGIN = round(10 * MM)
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


def make_pdf(path, name, pieces, front, back):
    page = Image.new("RGB", (PW, PH), "white")
    draw = ImageDraw.Draw(page)
    draw.text((MARGIN, MARGIN + 34), name, font=font(62, True), fill=INK, anchor="lm")
    draw.text((PW - MARGIN, MARGIN + 34), f"磁力方块   /   {pieces} 块",
              font=font(34), fill=MUTED, anchor="rm")
    top = MARGIN + 110
    height = (PH - top - MARGIN) // 2
    for label, view in (("正面", front), ("背面", back)):
        width = round(view.width * height / view.height)
        page.paste(view.resize((width, height), Image.Resampling.LANCZOS), ((PW - width) // 2, top))
        draw.line((MARGIN, top, PW - MARGIN, top), fill="#cbd5df", width=3)
        draw.text((MARGIN, top + 54), label, font=font(34, True), fill=MUTED, anchor="lm")
        top += height
    page.save(path, resolution=DPI, quality=94, title=f"磁力方块 · {name}")
