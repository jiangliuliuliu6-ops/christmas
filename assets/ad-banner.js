// ---------------------------------------------------------------------------
// Adsterra native/banner unit.
//
// Rendered into <div id="container-ZONE_ID">. The script tag is injected at
// runtime with data-cfasync="false" so Cloudflare Rocket Loader cannot
// rewrite it (a rewritten Adsterra script still reports impressions in the
// dashboard but never actually renders, which silently costs revenue).
// ---------------------------------------------------------------------------
(function () {
  'use strict';

  function mountBanner() {
    var cfg = window.XMAS_AD;
    if (!cfg || window.__xmasBanner) return;
    window.__xmasBanner = true;

    var host = document.querySelectorAll('[data-ad-container]');
    if (!host.length) return;

    var s = document.createElement('script');
    s.async = true;
    s.defer = true;
    s.setAttribute('data-cfasync', 'false');
    s.src = 'https://' + cfg.BRAND_HOST + '/' + cfg.ZONE_ID + '/invoke.js';
    document.body.appendChild(s);
  }

  if ('requestIdleCallback' in window) {
    requestIdleCallback(mountBanner, { timeout: 3000 });
  } else {
    setTimeout(mountBanner, 1600);
  }
})();
