"""Verify a generated catalogue, including every contents link and A4 page."""
import json
from pathlib import Path
import sys

from PIL import Image, ImageChops
from pypdf import PdfReader


def check(root):
    data = json.loads((root / "index.json").read_text(encoding="utf-8"))
    plans = data["plans"]
    assert plans and len({p["id"] for p in plans}) == len(plans)
    assert "mats" not in data and all("per_page" not in age for age in data["ages"])
    bundle = data["bundle"]
    reader = PdfReader(root / bundle["file"])
    assert len(reader.pages) == bundle["pages"]
    assert bundle["plans"] == len(plans)
    first = len(reader.pages) - len(plans)
    links = [link.get_object()["/Dest"][0].idnum for page in reader.pages[:first] for link in page["/Annots"]]
    assert links == [page.indirect_reference.idnum for page in reader.pages[first:]]
    order = [p for age in data["ages"] for theme in data["themes"] for p in plans
             if p["age"] == age["id"] and p["theme"] == theme["id"]]
    assert len(order) == len(plans)
    for i, plan in enumerate(order, first):
        folder = root / plan["id"]
        assert not {"steps", "parts", "inventory_img", "tip", "pdfs"}.intersection(plan), folder
        assert plan["done"] == ["done.png", "done_back.png"]
        assert {f.name for f in folder.iterdir()} == {plan["cover"], plan["pdf"], *plan["done"]}, folder
        for filename in plan["done"]:
            with Image.open(folder / filename) as image:
                left, top, right, bottom = ImageChops.invert(image.convert("RGB")).getbbox()
                assert 0 < left < right < image.width and 0 < top < bottom < image.height, folder
        sheet, = PdfReader(folder / plan["pdf"]).pages
        assert abs(sheet.mediabox.width - 595) < 1 and abs(sheet.mediabox.height - 842) < 1, folder
        assert len(sheet.images) == 1 and sheet.images[0].data == reader.pages[i].images[0].data, folder
    print(f"{len(plans)} models, {len(links)} working links, {len(reader.pages)} pages")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else "data"))
