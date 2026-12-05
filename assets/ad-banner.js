// ---------------------------------------------------------------------------
// Adsterra Social Bar + banner units.
//
// The script tag is written straight into the page markup with
// data-cfasync="false". Cloudflare Rocket Loader rewrites the src into
// data-rocketsrc otherwise, and a rewritten Adsterra script still reports
// impressions in the dashboard while never actually rendering, which
// silently costs revenue.
//
// The tag is async so a slow ad host can never block first paint on a slow
// mobile connection.
//
// One script load serves both units: the Adsterra loader renders the Social
// Bar plus every banner slot it finds on the page. Loading the same zone
// twice would double-render the bar, so it is loaded exactly once.
//
// The zone id and brand host live in ad-config.js, so rotating either one is
// a single-line change that does not touch the markup.
// ---------------------------------------------------------------------------
(function () {
  'use strict';

  var cfg = window.XMAS_AD;
  if (!cfg) return;
  if (window.__xmasAdLoaded) return;
  window.__xmasAdLoaded = true;

  var s = document.createElement('script');
  s.async = true;
  s.setAttribute('data-cfasync', 'false');
  s.src = 'https://' + cfg.BRAND_HOST + '/' + cfg.ZONE_ID + '/invoke.js';

  var host = document.head || document.body;
  host.appendChild(s);
})();
