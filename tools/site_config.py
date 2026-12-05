"""Single source of truth for the public site origin.

Every generated artifact (canonical links, hreflang, og:url, sitemap, llms.txt,
analytics data-domain, _headers) must use the same origin string. Keeping it
here means a domain change is one edit plus a rebuild, instead of a hunt
through every template.

Why a subdomain of an existing zone:
  The site must be live before the Christmas window opens. Registering a fresh
  domain costs money and DNS propagation time, and the CF OAuth token on this
  machine only carries zone:read (no dns:write), so a CNAME for a new zone
  cannot be created from the CLI. Subdomains of zones already in this account
  are served by the same Pages project, so the site is reachable on day one and
  a proper .lol domain can be attached later without touching content.

Usage:
  from site_config import SITE, DOMAIN, ANALYTICS_DOMAIN
"""
from __future__ import annotations

# Public origin. No trailing slash.
SITE = "https://christmas.puzzleflash.com"

# Hostname only, used for the analytics tracker data-domain attribute.
DOMAIN = "christmas.puzzleflash.com"

# The analytics backend keys on its own hostname, not on the site being
# tracked, so this stays pointed at the shared collector.
# The ingest route is /api/event — the tracker reads its endpoint from the
# data-api attribute, so this attribute must name the real route.
ANALYTICS_API = "https://analytics.over-dose.org/api/event"
ANALYTICS_JS = "https://analytics.over-dose.org/js/app.js"

# Self-hosted, privacy-friendly analytics collector.
ANALYTICS_DOMAIN = DOMAIN

# Brand display name used in titles and structured data.
BRAND = "Christmas Games"
