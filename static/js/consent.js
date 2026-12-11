/* So[Pour] cookie notice + analytics/ad tags. Nothing loads until the visitor agrees.
   IDs come from data attributes on this script tag (set in src/site_config.json). */
(function () {
  const me = document.currentScript;
  const GA = me.dataset.ga4 || '', PX = me.dataset.pixel || '';
  if (!GA && !PX) return;
  const KEY = 'sp-consent';
  let choice = null;
  try { choice = localStorage.getItem(KEY); } catch (e) {}
  const add = (src) => { const s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s); };
  let loaded = false;
  function load() {
    if (loaded) return; loaded = true;
    if (GA) {
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', GA, { anonymize_ip: true });
      add('https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA));
    }
    if (PX) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; }(window, document, 'script');
      fbq('init', PX); fbq('track', 'PageView');
      add('https://connect.facebook.net/en_US/fbevents.js');
    }
  }
  // the notice
  const bar = document.createElement('div');
  bar.className = 'cookie'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', 'Cookie choice');
  const root = (me.getAttribute('src') || '').replace(/js\/consent\.js.*$/, '');
  bar.innerHTML = '<p>We use a few cookies to understand visits and improve our ads. Only if you agree. <a href="' + root + 'privacy/index.html">Privacy</a></p>' +
    '<div class="cookie-b"><button type="button" data-c="no">No thanks</button><button type="button" data-c="yes" class="yes">Accept</button></div>';
  function show() { document.body.appendChild(bar); requestAnimationFrame(() => bar.classList.add('show')); }
  function hide() { bar.classList.remove('show'); }
  bar.addEventListener('click', e => {
    const b = e.target.closest('[data-c]'); if (!b) return;
    choice = b.dataset.c === 'yes' ? 'granted' : 'denied';
    try { localStorage.setItem(KEY, choice); } catch (e2) {}
    if (choice === 'granted') load();
    hide();
  });
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-cookie-settings]').forEach(b => { b.hidden = false; b.addEventListener('click', show); });
    if (choice === 'granted') load(); else if (choice !== 'denied') setTimeout(show, 1200);
  });
})();
