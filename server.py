#!/usr/bin/env python3
"""磁力方块图纸 —— magnetic pixel-cube finished models by age group (stdlib only, no dependencies).

Serves:
  static/            pages (index.html list, plan.html front and back views)
  data/              generated finished views and PDFs + index.json (generator/build.py)
  GET  api/plans     index.json + shared state (favourites, built marks)
  POST api/state     {"op": "fav" | "done", "id": plan id, "on": bool}

Access control is done by the reverse proxy (nginx auth_request of the project site);
the server binds to 127.0.0.1 only.
Env: HOST / PORT (default 127.0.0.1 / 8120)
"""
import json, mimetypes, os, threading, time
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parent
STATIC, DATA, STATE = ROOT / "static", ROOT / "data", ROOT / "state.json"
lock = threading.Lock()
mimetypes.add_type("application/javascript", ".js")


def load_index():
    try:
        return json.loads((DATA / "index.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"ages": [], "plans": [], "version": "0"}


def load_state():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"fav": {}, "done": {}}


def save_state(st):
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, STATE)


class CatalogueServer(ThreadingHTTPServer):
    # A catalogue view can queue dozens of thumbnail requests in a burst.
    request_queue_size = 128


class H(BaseHTTPRequestHandler):
    server_version = "cube-plans"

    def log_message(self, fmt, *a):
        pass

    def send_json(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def send_file(self, base, rel, cache):
        p = (base / rel).resolve()
        if base.resolve() not in p.parents or not p.is_file():
            return self.send_json(404, {"error": "not found"})
        b = p.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", (mimetypes.guess_type(p.name)[0] or "application/octet-stream")
                         + ("; charset=utf-8" if p.suffix in (".html", ".css", ".js", ".json") else ""))
        self.send_header("Cache-Control", cache)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(b)

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        path = unquote(urlsplit(self.path).path)
        if path == "/api/plans":
            d = load_index(); d["state"] = load_state()
            return self.send_json(200, d)
        if path == "/healthz":
            return self.send_json(200, {"ok": True, "plans": len(load_index()["plans"])})
        if path.startswith("/data/"):
            # images are versioned with ?v=…, index.json is never cached
            cache = "no-cache" if path.endswith(".json") else "private, max-age=604800"
            return self.send_file(DATA, path[len("/data/"):], cache)
        rel = path.lstrip("/") or "index.html"
        return self.send_file(STATIC, rel, "no-cache")

    def do_POST(self):
        if urlsplit(self.path).path != "/api/state":
            return self.send_json(404, {"error": "not found"})
        # JSON-only: a cross-site HTML form cannot send this content type without a CORS preflight
        if not (self.headers.get("Content-Type") or "").startswith("application/json"):
            return self.send_json(415, {"error": "需要 JSON"})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > 2000:
                raise ValueError
            b = json.loads(self.rfile.read(n) or b"{}")
            op, pid, on = b.get("op"), str(b.get("id") or ""), bool(b.get("on"))
        except (ValueError, TypeError):
            return self.send_json(400, {"error": "请求格式不对"})
        if op not in ("fav", "done") or pid not in {p["id"] for k in ("plans",) for p in load_index().get(k, [])}:
            return self.send_json(400, {"error": "参数不对"})
        with lock:
            st = load_state()
            if on:
                st[op][pid] = time.strftime("%Y-%m-%d")
            else:
                st[op].pop(pid, None)
            save_state(st)
        return self.send_json(200, {"ok": True, "state": st})


def main():
    host, port = os.environ.get("HOST", "127.0.0.1"), int(os.environ.get("PORT", "8120"))
    srv = CatalogueServer((host, port), H)
    print(f"磁力方块图纸 on http://{host}:{port}/", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
