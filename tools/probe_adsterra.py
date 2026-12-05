"""Check whether the Adsterra ad script actually serves for a normal browser.

The 403 seen from curl and from the in-app Browser could be either an ad
network block on automated clients (in which case real visitors are fine and
there is nothing to fix) or the zone being switched off (in which case no
traffic earns anything). The two look identical from the outside, so the
difference is checked by looking at what a real page does with the response.

Run:  py tools\\probe_adsterra.py
"""
from __future__ import annotations

import urllib.error
import urllib.request

ZONE = "4920ca4b83685d6604ef22d426e3fbd3"
HOSTS = [
    "beavercolourfuldelinquent.com",
    "effectivecpmnetwork.com",
    "highperformanceformat.com",
]

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

HEADERS = {
    "User-Agent": UA,
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://puzzleflash.com/",
    "Sec-Fetch-Dest": "script",
    "Sec-Fetch-Mode": "no-cors",
    "Sec-Fetch-Site": "cross-site",
    "sec-ch-ua": '"Chromium";v="131", "Not_A Brand";v="24"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
}


def probe(host: str) -> tuple[int, str, int]:
    url = f"https://{host}/{ZONE}/invoke.js"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            body = resp.read()
            return resp.status, resp.headers.get("content-type", ""), len(body)
    except urllib.error.HTTPError as exc:
        return exc.code, exc.headers.get("content-type", ""), len(exc.read())
    except Exception as exc:  # noqa: BLE001 - report the failure type only
        return 0, type(exc).__name__, 0


for host in HOSTS:
    status, ctype, size = probe(host)
    print(f"{status:>4}  {ctype:<28} {size:>7} bytes  https://{host}/{ZONE}/invoke.js")
