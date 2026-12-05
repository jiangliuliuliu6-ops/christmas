"""Local QA for the christmasgames.lol build.

Checks every generated page for:
  - valid JSON-LD blocks
  - a canonical link that matches the page's own address
  - internal links that resolve to a file that actually exists
  - referenced local assets that exist
  - no accidental leftover Google AdSense auto-inject markers

Run:  py tools/verify_build.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(r"D:\yy\christmas")
from site_config import SITE

errors: list[str] = []
warnings: list[str] = []

pages = sorted(p for p in ROOT.rglob("*.html") if "assets" not in p.parts)
print(f"checking {len(pages)} pages\n")

for page in pages:
    html = page.read_text(encoding="utf-8")
    rel = page.relative_to(ROOT).as_posix()
    if rel.endswith("/index.html"):
        rel = rel[: -len("index.html")]
    elif rel == "index.html":
        rel = "/"

    # A playable build inside an iframe is not a standalone page: it must not
    # carry its own canonical or be indexed on its own.
    is_embed = page.name == "game.html"

    # A redirect stub points at another page on the same site, so its canonical
    # is that other page and it must be noindex.
    is_stub = page.suffix == ".html" and page.parent == ROOT / "games"

    # Cloudflare Pages serves 404.html for any unresolvable path. It is not a
    # normal page: it has no address of its own and must not be indexed.
    is_404 = page.name == "404.html"

    # ---- JSON-LD ----
    for i, block in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)):
        try:
            json.loads(block)
        except Exception as exc:
            errors.append(f"{rel}: JSON-LD block {i} invalid -> {exc}")

    # ---- canonical ----
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    if is_embed:
        if m:
            errors.append(f"{rel}: embedded game build must not carry a canonical")
    elif is_404:
        # The 404 page has no canonical of its own and must stay out of the index.
        if m:
            errors.append(f"{rel}: 404 page must not carry a canonical")
        if not re.search(r'name="robots"[^>]*content="[^"]*noindex', html):
            errors.append(f"{rel}: 404 page must be noindex")
    elif not m:
        errors.append(f"{rel}: missing canonical")
    else:
        canon = m.group(1)
        if is_stub:
            # The stub's canonical must be the page it forwards to.
            target = canon.replace(SITE, "")
            if not ((ROOT / target.lstrip("/") / "index.html").is_file()):
                errors.append(f"{rel}: stub canonical does not resolve -> {canon}")
        else:
            expected = SITE + (rel if rel.startswith("/") else "/" + rel)
            if canon != expected:
                errors.append(f"{rel}: canonical mismatch\n     got      {canon}\n     expected {expected}")

    # ---- stub must be noindex ----
    if is_stub and not re.search(r'name="robots"[^>]*content="[^"]*noindex', html):
        errors.append(f"{rel}: redirect stub must be noindex")

    # ---- internal links ----
    for href in re.findall(r'href="(/[^"#?]*)', html):
        if href.startswith("//"):
            continue
        target = ROOT / href.lstrip("/")
        ok = (
            target.is_file()
            or (target / "index.html").is_file()
            or target.with_suffix(".html").is_file()
        )
        if not ok:
            errors.append(f"{rel}: internal link resolves to nothing -> {href}")

    # ---- local assets ----
    for src in re.findall(r'src="(/[^"]+)"', html):
        if src.startswith("//"):
            continue
        path = src.split("?")[0].split("#")[0]
        target = ROOT / path.lstrip("/")
        # Cloudflare Pages serves an extensionless path from the matching .html
        # file (that is what the .html -> extensionless 308 redirect resolves
        # to), so both spellings are valid targets.
        if not target.is_file() and not target.with_suffix(".html").is_file():
            errors.append(f"{rel}: asset missing -> {src}")

    # ---- AdSense placeholder leakage ----
    if "ca-pub-REPLACE_ME" in html or "REPLACE_ME" in html:
        errors.append(f"{rel}: placeholder ad id left in markup")

    # ---- hreflang consistency ----
    if not is_embed:
        own = SITE + (rel if rel.startswith("/") else "/" + rel)
        for alt in re.findall(r'<link rel="alternate" hreflang="[^"]+" href="([^"]+)"', html):
            if alt != own and not alt.endswith("/tools/christmas-countdown/"):
                warnings.append(f"{rel}: hreflang points elsewhere -> {alt}")

print("=== ERRORS ===" if errors else "=== ERRORS: none ===")
for e in errors:
    print(" ", e)

print("\n=== WARNINGS ===" if warnings else "\n=== WARNINGS: none ===")
for w in warnings:
    print(" ", w)

print(f"\n{len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
