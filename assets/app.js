// Shared behaviour for the Christmas Games portal.
// Keeps the iframe player, share buttons, language switch and Adsterra wiring
// in one place so every page behaves identically.

(function () {
  'use strict';

  var SITE = 'https://christmas.puzzleflash.com';

  // ---- language -------------------------------------------------------
  var LANGS = ['en', 'fr', 'de', 'ja', 'pt'];
  var STRINGS = {
    en: { play: 'Play Now', fullscreen: 'Fullscreen', share: 'Share', back: 'All games' },
    fr: { play: 'Jouer', fullscreen: 'Plein écran', share: 'Partager', back: 'Tous les jeux' },
    de: { play: 'Jetzt spielen', fullscreen: 'Vollbild', share: 'Teilen', back: 'Alle Spiele' },
    ja: { play: 'プレイする', fullscreen: '全画面', share: '共有', back: '全ゲーム' },
    pt: { play: 'Jogar agora', fullscreen: 'Tela cheia', share: 'Compartilhar', back: 'Todos os jogos' }
  };

  function currentLang() {
    try {
      var saved = localStorage.getItem('xmas.lang');
      if (saved && LANGS.indexOf(saved) !== -1) return saved;
    } catch (e) { /* storage blocked */ }
    var m = /[?&]lang=([a-z]{2})/i.exec(location.search);
    if (m && LANGS.indexOf(m[1].toLowerCase()) !== -1) return m[1].toLowerCase();
    var nav = (navigator.language || 'en').slice(0, 2).toLowerCase();
    return LANGS.indexOf(nav) !== -1 ? nav : 'en';
  }

  function applyLang(lang) {
    try { localStorage.setItem('xmas.lang', lang); } catch (e) { /* ignore */ }
    var s = STRINGS[lang] || STRINGS.en;
    var i;
    var play = document.querySelectorAll('[data-i18n="play"]');
    for (i = 0; i < play.length; i++) play[i].textContent = s.play;
    var fs = document.querySelectorAll('[data-i18n="fullscreen"]');
    for (i = 0; i < fs.length; i++) fs[i].textContent = s.fullscreen;
    var sh = document.querySelectorAll('[data-i18n="share"]');
    for (i = 0; i < sh.length; i++) sh[i].textContent = s.share;
    var bk = document.querySelectorAll('[data-i18n="back"]');
    for (i = 0; i < bk.length; i++) bk[i].textContent = s.back;
    document.documentElement.lang = lang;
  }

  var LANG = currentLang();
  applyLang(LANG);

  // Language dropdown
  var sel = document.getElementById('langSelect');
  if (sel) {
    sel.value = LANG;
    sel.addEventListener('change', function () {
      var lang = sel.value;
      applyLang(lang);
      var url = new URL(location.href);
      url.searchParams.set('lang', lang);
      history.replaceState({}, '', url.toString());
    });
  }

  // ---- iframe player --------------------------------------------------
  var frame = document.getElementById('gameFrame');
  var player = document.getElementById('player');
  var playBtn = document.getElementById('playGame');

  function startGame() {
    if (!frame || !player) return;
    if (!frame.src || frame.src === 'about:blank') {
      var src = frame.getAttribute('data-src');
      if (src) frame.src = src;
    }
    player.classList.add('playing');
  }

  if (playBtn) playBtn.addEventListener('click', startGame);

  // ---- mobile fullscreen ---------------------------------------------
  var fsBtn = document.getElementById('fsBtn');
  var exitBtn = document.getElementById('fsExit');

  function isMobile() { return window.matchMedia('(max-width: 720px)').matches; }

  function toggleFullscreen() {
    if (!player) return;
    if (isMobile()) {
      var expanded = player.classList.toggle('mobile-expanded');
      document.body.classList.toggle('mobile-game-expanded', expanded);
      if (expanded) {
        startGame();
        if (frame && frame.contentWindow) {
          try { frame.contentWindow.focus(); } catch (e) { /* cross-origin */ }
        }
      }
      return;
    }
    var el = player;
    if (!document.fullscreenElement && el.requestFullscreen) {
      el.requestFullscreen().catch(function () { /* denied */ });
    } else if (document.exitFullscreen) {
      document.exitFullscreen();
    }
  }

  if (fsBtn) fsBtn.addEventListener('click', toggleFullscreen);
  if (exitBtn) {
    exitBtn.addEventListener('click', function () {
      player.classList.remove('mobile-expanded');
      document.body.classList.remove('mobile-game-expanded');
    });
  }

  // ---- share ----------------------------------------------------------
  var shareBtn = document.getElementById('share');
  if (shareBtn) {
    shareBtn.addEventListener('click', function () {
      var url = location.href.split('?')[0];
      var title = document.title;
      if (navigator.share) {
        navigator.share({ title: title, url: url }).catch(function () { /* dismissed */ });
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () {
          var original = shareBtn.textContent;
          shareBtn.textContent = 'Copied!';
          setTimeout(function () { shareBtn.textContent = original; }, 1600);
        }).catch(function () { /* clipboard blocked */ });
      }
    });
  }

  // ---- Adsterra Social Bar (lazy) ------------------------------------
  // Loaded only after the page settles so a slow ad script can never block
  // first paint on a slow mobile connection.
  function loadSocialBar() {
    if (window.__xmasSocialBar) return;
    window.__xmasSocialBar = true;
    var cfg = window.XMAS_AD || {
      ZONE_ID: '4920ca4b83685d6604ef22d426e3fbd3',
      BRAND_HOST: 'beavercolourfuldelinquent.com'
    };
    var s = document.createElement('script');
    s.async = true;
    s.defer = true;
    s.setAttribute('data-cfasync', 'false');
    s.src = 'https://' + cfg.BRAND_HOST + '/' + cfg.ZONE_ID + '/invoke.js';
    document.body.appendChild(s);
  }

  if ('requestIdleCallback' in window) {
    requestIdleCallback(loadSocialBar, { timeout: 2500 });
  } else {
    setTimeout(loadSocialBar, 1200);
  }
})();
