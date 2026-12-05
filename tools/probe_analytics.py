"""Probe the analytics ingest route with a real pageview payload.

Run:  py tools\\probe_analytics.py
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request

URL = "https://analytics.over-dose.org/api/event"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def post(payload: dict) -> tuple[int, str]:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        URL,
        data=body,
        headers={
            "Content-Type": "text/plain",
            "User-Agent": UA,
            "Origin": "https://christmas.puzzleflash.com",
            "Referer": "https://christmas.puzzleflash.com/",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", "replace")


CASES = [
    {"n": "pageview", "u": "https://christmas.puzzleflash.com/", "d": "christmas.puzzleflash.com", "v": 33},
    {
        "n": "pageview",
        "u": "https://christmas.puzzleflash.com/",
        "d": "christmas.puzzleflash.com",
        "r": None,
        "v": 33,
    },
    {
        "n": "pageview",
        "u": "https://christmas.puzzleflash.com/",
        "d": "christmas.puzzleflash.com",
        "r": "",
        "v": 33,
        "w": 1280,
    },
]

for case in CASES:
    status, text = post(case)
    print(f"{status} {text!r}  <=  {json.dumps(case)}")
