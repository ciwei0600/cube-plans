# 磁力方块图纸 (cube-plans)

Building instructions for magnetic pixel cubes (about 3 cm, magnets on all six faces), sorted by age group and theme,
with LEGO-manual-style step images and printable A4 sheets. Standalone app, deployed like lego-plans.

- `server.py` — stdlib-only; serves `static/` (list + step viewer), `data/` (generated images, `index.json`),
  `GET api/plans`, `POST api/state` (favourites / built marks, stored in `state.json`)
- Plans are **shape-first**: every model must be recognisable from its outline alone (mostly one-cube-deep
  silhouettes facing the viewer, a few real 3D shapes). Cubes are drawn in plain colours (only a suggestion);
  step texts talk about positions and counts, never about cube patterns.
- `generator/cubes.py` — colours, plain-colour cube rendering,
  `validate_steps()` (no overlap; every group stands on the table during the build; finished model is one piece;
  each new cube can be put down from above), VTK rendering of textured cubes
- `generator/plans.py` — ages, themes and all designs (original builds only)
- `generator/build.py` — step images, inventory, done views, cover, A4 PDFs (4 / 6 / 8 per page), `index.json`
- `generator/render.py`, `generator/sheet.py` — copied from lego-plans (scene/fonts, A4 sheet layout)
- `generator/bundle.py` — one PDF with every plan `data/all-plans.pdf` (contents + all ages, recommended layout each), `bundle` in index.json;
  download bar on the list page
- `./build.sh [id ...]` — re-draw plans into `data/` (no restart needed). Needs python3-vtk, Pillow, numpy, fonts-noto-cjk.

## Deployment (VPS)

- systemd user service `cube-plans` → 127.0.0.1:8120 (`~/.config/systemd/user/cube-plans.service`)
  `systemctl --user restart cube-plans` after changing `server.py`
- nginx: `location /cubes/` in `/etc/nginx/snippets/pm-site.inc` (auth_request = site login);
  local no-password test route `http://127.0.0.1:8090/cubes/` (sites-available/pm)
- Public URL: `https://<IP>:8443/cubes/`; button 「磁力方块图纸」 on the site home page
- Frontend paths must stay relative (`api/...`, `data/...`) because of the sub-path.
