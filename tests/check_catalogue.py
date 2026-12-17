"""Verify a generated catalogue, including the six-model grouping and PDF bookmarks."""
import json
from pathlib import Path
import sys

from PIL import Image, ImageChops, ImageOps
from pypdf import PdfReader


def check_challenge(root, data):
    plans = [p for p in data["plans"] if p.get("collection") == "challenge15"]
    assert len(plans) == 20 and len({p["name"] for p in plans}) == 20
    assert all(13 <= p["pieces"] <= 15 for p in plans)
    assert max(p["pieces"] for p in plans) == 15
    info = data["challenge15"]
    reader = PdfReader(root / info["file"])
    assert len(reader.pages) == info["pages"] == 4
    assert info["per_page"] == 6 and info["plans"] == 20
    assert [item.title for item in reader.outline] == [p["name"] for p in plans]
    assert [reader.get_destination_page_number(item) for item in reader.outline] == [
        i // 6 for i in range(len(plans))]
    assert all(abs(p.mediabox.width - 595) < 1 and abs(p.mediabox.height - 842) < 1
               for p in reader.pages)


def check_flat(root, data):
    plans = [p for p in data["plans"] if p["age"] == "3-4"]
    info = data["flat34"]
    reader = PdfReader(root / info["file"])
    assert len(plans) == info["plans"] and info["per_page"] == 6
    assert len(reader.pages) == info["pages"] == (len(plans) + 5) // 6
    assert [item.title for item in reader.outline] == [p["name"] for p in plans]
    for n, plan in enumerate(plans):
        page = n // 6
        assert reader.get_destination_page_number(reader.outline[n]) == page
        assert plan["flat_pdf"] == f"flat-{page + 1:02d}.pdf"
        if n % 6 == 0:
            sheet, = PdfReader(root / plan["flat_pdf"]).pages
            assert sheet.images[0].data == reader.pages[page].images[0].data
            assert abs(sheet.mediabox.width - 595) < 1 and abs(sheet.mediabox.height - 842) < 1
        folder = root / plan["id"]
        with Image.open(folder / "done.png") as front, Image.open(folder / "done_back.png") as back:
            assert not ImageChops.difference(ImageOps.mirror(front), back).getbbox()
            # Only fills, outlines and the white canvas, with no perspective shading.
            assert front.getcolors(1 + 2 * plan["pieces"]) is not None
    assert not any(p.get("flat_pdf") for p in data["plans"] if p["age"] != "3-4")


def check(root):
    data = json.loads((root / "index.json").read_text(encoding="utf-8"))
    check_challenge(root, data)
    check_flat(root, data)
    plans = data["plans"]
    assert plans and len({p["id"] for p in plans}) == len(plans)
    assert "mats" not in data and all("per_page" not in age for age in data["ages"])
    bundle = data["bundle"]
    reader = PdfReader(root / bundle["file"])
    assert len(reader.pages) == bundle["pages"]
    assert bundle["plans"] == len(plans)
    assert bundle["per_page"] == 6
    assert len(reader.pages) == (len(plans) + 5) // 6
    assert [item.title for item in reader.outline] == [p["name"] for p in plans]
    assert [reader.get_destination_page_number(item) for item in reader.outline] == [
        i // 6 for i in range(len(plans))]
    for i, page in enumerate(reader.pages):
        filename = f"sheet-{i + 1:02d}.pdf"
        assert all(p["pdf"] == filename for p in plans[i * 6:i * 6 + 6])
        sheet, = PdfReader(root / filename).pages
        assert abs(sheet.mediabox.width - 595) < 1 and abs(sheet.mediabox.height - 842) < 1, filename
        assert len(sheet.images) == 1 and sheet.images[0].data == page.images[0].data, filename
    for plan in plans:
        folder = root / plan["id"]
        assert not {"steps", "parts", "inventory_img", "tip", "pdfs"}.intersection(plan), folder
        assert plan["done"] == ["done.png", "done_back.png"]
        assert {f.name for f in folder.iterdir()} == {plan["cover"], *plan["done"]}, folder
        for filename in plan["done"]:
            with Image.open(folder / filename) as image:
                left, top, right, bottom = ImageChops.invert(image.convert("RGB")).getbbox()
                assert 0 < left < right < image.width and 0 < top < bottom < image.height, folder
    print(f"{len(plans)} models, {len(reader.pages)} A4 sheets, six models per full sheet")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else "data"))
