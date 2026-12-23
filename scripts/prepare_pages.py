"""Adapt the generated site for GitHub Pages in the deployment job."""
from pathlib import Path
from shutil import copyfile
from html import escape

root = Path(__file__).resolve().parents[1]
dist = root / "dist"
for rule in (root / "_redirects").read_text().splitlines():
    if not rule.strip() or rule.startswith("#"):
        continue
    old, new, status = rule.split()
    if old in ("/index.html", "/guias"):
        continue  # Already served by index.html or directory normalization.
    src = dist / old.lstrip("/")
    dst = dist / new.lstrip("/")
    if not dst.exists() or not src.resolve().is_relative_to(dist):
        raise ValueError(rule)
    src.parent.mkdir(parents=True, exist_ok=True)
    if old.endswith(".jpg"):
        copyfile(dst, src)
        continue
    if old.endswith("/"):
        src.mkdir(exist_ok=True)
        src = src / "index.html"
    url = escape(new)
    src.write_text(f'<!doctype html><meta charset="utf-8"><title>SmartHome-AI</title>'
                   f'<meta http-equiv="refresh" content="0;url={url}">'
                   f'<link rel="canonical" href="https://smarthome-ai.com{url}">'
                   f'<a href="{url}">SmartHome-AI</a>')
for name in ("_headers", "_redirects"):
    (dist / name).unlink(missing_ok=True)
