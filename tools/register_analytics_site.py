"""Register the Christmas Games site with the self-hosted analytics backend.

The backend stores one row per site in the `sites` table and refuses any event
whose domain is not in that table ("site not registered"). A site therefore has
to be added through the dashboard before its tracker posts anything.

This script logs in as the owner and adds the domain. Credentials are read from
D:\\yy\\analytics\\README-ACCOUNT.txt at run time and are never printed or
written to disk by this script.

Usage:  py tools\\register_analytics_site.py [domain]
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

# The edge rejects requests that do not look like a browser, so every request
# carries a normal desktop user agent.
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def read_credentials() -> tuple[str, str]:
    """Read the owner email and password from the account note.

    The file lists the fields as a label on one line and the value on the next,
    with the password line carrying its own "密码:" prefix.
    """
    lines = [ln.strip() for ln in ACCOUNT_FILE.read_text(encoding="utf-8").splitlines()]

    def value_after(label: str) -> str:
        for i, ln in enumerate(lines):
            if ln.startswith(label):
                # The label line may itself carry the value after a colon.
                if ":" in ln or "：" in ln:
                    tail = re.split(r"[:：]", ln, maxsplit=1)[1].strip()
                    if tail:
                        return tail
                if i + 1 < len(lines) and lines[i + 1]:
                    return lines[i + 1]
        raise SystemExit(f"Could not read {label} from README-ACCOUNT.txt")

    email = value_after("账号")
    password = value_after("密码")
    if "@" not in email:
        raise SystemExit("The account field does not look like an email address")
    return email, password


def make_opener() -> urllib.request.OpenerDirector:
    return urllib.request.build_opener(
        urllib.request.HTTPCookieProcessor(CookieJar()),
        urllib.request.HTTPRedirectHandler(),
    )


def get(url: str, opener: urllib.request.OpenerDirector, referer: str = "") -> bytes:
    """GET with a browser-shaped request. The edge rejects bare urllib requests."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer or url})
    with opener.open(req, timeout=30) as resp:
        return resp.read()


def main() -> None:
    domain = sys.argv[1] if len(sys.argv) > 1 else "christmas.puzzleflash.com"
    email, password = read_credentials()

    opener = make_opener()

    # Log in. The redirect to "/" is followed automatically; the session cookie
    # lands in the cookie jar on the way.
    form = urllib.parse.urlencode({"email": email, "password": password}).encode()
    req = urllib.request.Request(
        f"{BASE}/login", data=form, headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": UA, "Origin": BASE, "Referer": f"{BASE}/login"}
    )
    try:
        with opener.open(req, timeout=30) as resp:
            body = resp.read().decode("utf-8", "replace")
            final_url = resp.geturl()
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"Login failed with HTTP {exc.code}")

    if "/login" in final_url:
        raise SystemExit("Login did not succeed (still on the login page)")

    # Confirm the session works before touching anything.
    data = json.loads(get(f"{BASE}/api/sites", opener, f"{BASE}/").decode("utf-8"))
    sites = data.get("sites", [])
    print(f"logged in, {len(sites)} site(s) registered before this run")

    if any(s.get("domain") == domain for s in sites):
        print(f"{domain} is already registered")
        return

    # Add the site.
    body = json.dumps({"domain": domain}).encode()
    req = urllib.request.Request(
        f"{BASE}/api/sites",
        data=body,
        headers={"Content-Type": "application/json", "User-Agent": UA, "Origin": BASE, "Referer": f"{BASE}/"},
        method="POST",
    )
    with opener.open(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    domains = [s.get("domain") for s in data.get("sites", [])]
    print(f"registered. {domain} present: {domain in domains}")
    print(f"total sites now: {len(domains)}")


if __name__ == "__main__":
    main()
