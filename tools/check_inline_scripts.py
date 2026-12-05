"""Syntax-check every inline script on the site's pages.

A single stray apostrophe inside a quoted string kills the whole script and
leaves a blank game, so every inline <script> block is parsed with Node
before the site is considered good.

Run:  py tools/check_inline_scripts.py
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(r"D:\yy\christmas")

SCRIPT_RE = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S)
# JSON-LD blocks are data, not JavaScript: they are parsed as JSON separately.
JSONLD_RE = re.compile(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S)


def main() -> None:
    failures = 0
    checked = 0

    for page in sorted(ROOT.rglob("*.html")):
        if "assets" in page.parts:
            continue
        html = page.read_text(encoding="utf-8")
        # Remove JSON-LD blocks first so their JSON is not parsed as JS.
        html_wo_ld = JSONLD_RE.sub("", html)
        for i, block in enumerate(SCRIPT_RE.findall(html_wo_ld)):
            if not block.strip():
                continue
            checked += 1
            with tempfile.NamedTemporaryFile(
                "w", suffix=".js", delete=False, encoding="utf-8"
            ) as fh:
                fh.write(block)
                tmp = fh.name
            proc = subprocess.run(
                ["node", "--check", tmp],
                capture_output=True,
                text=True,
            )
            Path(tmp).unlink(missing_ok=True)
            if proc.returncode != 0:
                failures += 1
                rel = page.relative_to(ROOT).as_posix()
                print(f"FAIL {rel} script #{i}:")
                print("   ", proc.stderr.strip().splitlines()[0] if proc.stderr else "unknown")

    print(f"\n{checked} inline scripts checked, {failures} failed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
