"""Check the self-hosted analytics backend for the Christmas Games site.

Logs in as the owner and reads the site overview, so the number of recorded
visitors can be compared against what the site should have reported.

Run:  py tools\\check_analytics_overview.py
"""
from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path

BASE = "https://analytics.over-dose.org"
ACCOUNT_FILE = Path(r"D:\yy\analytics\README-ACCOUNT.txt")
TARGET = "christmas.puzzleflash.com"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def read_credentials() -> tuple[str, str]:
    lines = [ln.strip() for ln in ACCOUNT_FILE.read_text(encoding="utf-8").splitlines()]

    def value_after(label: str) -> str:
        for i, ln in enumerate(lines):
            if ln.startswith(label):
                if ":" in ln or "：" in ln:
                    tail = re.split(r"[:：]", ln, maxsplit=1)[1].strip()
                    if tail:
                        return tail
                if i + 1 < len(lines) and lines[i + 1]:
                    return lines[i + 1]
        raise SystemExit(f"Could not read {label}")

    return value_after("账号"), value_after("密码")


def main() -> None:
    email, password = read_credentials()
    opener = urllib.request.build_opener(
        urllib.request.HTTPCookieProcessor(CookieJar()),
        urllib.request.HTTPRedirectHandler(),
    )

    form = urllib.parse.urlencode({"email": email, "password": password}).encode()
    req = urllib.request.Request(
        f"{BASE}/login",
        data=form,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": UA,
            "Origin": BASE,
            "Referer": f"{BASE}/login",
        },
    )
    try:
        with opener.open(req, timeout=30) as resp:
            resp.read()
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"Login failed with HTTP {exc.code}")

    req = urllib.request.Request(
        f"{BASE}/api/sites/overview", headers={"User-Agent": UA, "Referer": f"{BASE}/"}
    )
    with opener.open(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    sites = data if isinstance(data, list) else data.get("sites", data.get("overview", []))
    print(f"{len(sites)} site(s) in the overview")

    found = None
    for s in sites:
        domain = s.get("domain") or s.get("site") or s.get("name")
        if domain == TARGET:
            found = s
            break

    if found is None:
        print(f"{TARGET} is NOT in the overview")
        print("registered domains (first 10):")
        for s in sites[:10]:
            print("  ", s.get("domain") or s.get("site"))
        sys.exit(1)

    print(f"\n{TARGET} found:")
    for k, v in found.items():
        if k not in ("domain", "site", "name"):
            print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
