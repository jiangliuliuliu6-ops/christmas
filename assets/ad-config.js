// ---------------------------------------------------------------------------
// Adsterra placement config.
//
// ZONE_ID below is a real, live zone from this publisher account (it is the
// zone currently serving the browser-game site). Swap it for a dedicated
// Adsterra zone once one is created for this domain in the Adsterra panel;
// it is the only value that needs to change.
//
// The invoke.js URL is built from ZONE_ID so the brand domain can also be
// rotated without touching page markup.
//
// data-cfasync="false" is required on every Adsterra script: Cloudflare
// Rocket Loader rewrites the src into data-rocketsrc otherwise, the ad code
// silently fails to execute, and impressions are lost while the dashboard
// still shows the page.
// ---------------------------------------------------------------------------
window.XMAS_AD = {
  ZONE_ID: '4920ca4b83685d6604ef22d426e3fbd3',
  BRAND_HOST: 'beavercolourfuldelinquent.com'
};
