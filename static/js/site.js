/* So[Pour] shared behaviour: mode, smooth scroll, nav, cursor, reveals, letters form */
window.SP = (function () {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const hasGsap = typeof gsap !== 'undefined';
  if (reduce || !hasGsap) root.classList.add('no-motion');
  if (hasGsap && typeof ScrollTrigger !== 'undefined') gsap.registerPlugin(ScrollTrigger);

  /* ---- day / night ---- */
  const modeListeners = [];
  function syncModeButtons() {
    const m = root.getAttribute('data-mode');
    document.querySelectorAll('.mode [data-set-mode]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.setMode === m)));
  }
  function setMode(m, save) {
    root.setAttribute('data-mode', m);
    if (save) { try { localStorage.setItem('sp-mode', m); } catch (e) {} }
    syncModeButtons();
    modeListeners.forEach(fn => fn(m));
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-set-mode]');
    if (b) setMode(b.dataset.setMode, true);
  });
  syncModeButtons();

  /* ---- always start at the top (or at the #section asked for) ----
     Browsers, embedding viewers and scroll libraries can each try to restore an old
     position after load. Until the visitor touches the page, keep pulling back to the top. */
  let touched = false, holdUntil = performance.now() + 2500;
  ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(ev => addEventListener(ev, () => { touched = true; }, { passive: true, once: true }));
  addEventListener('load', () => { holdUntil = performance.now() + 3500; });
  function holdTop() {
    if (touched || location.hash) return;
    if (window.scrollY > 1) { window.scrollTo(0, 0); if (lenis) lenis.scrollTo(0, { immediate: true, force: true }); }
    if (performance.now() < holdUntil) requestAnimationFrame(holdTop);
  }

  /* ---- smooth scroll ---- */
  let lenis = null;
  if (!reduce && hasGsap && typeof Lenis !== 'undefined') {
    lenis = new Lenis({ lerp: 0.085, smoothWheel: true, anchors: { offset: -80 } });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  if (hasGsap && typeof ScrollTrigger !== 'undefined' && ScrollTrigger.clearScrollMemory) ScrollTrigger.clearScrollMemory('manual');
  requestAnimationFrame(holdTop);

  /* ---- nav ---- */
  const nav = document.getElementById('nav');
  const isHome = document.body.classList.contains('home');
  let lastY = 0;
  function onScroll() {
    const y = window.scrollY;
    const threshold = 40;
    nav.classList.toggle('solid', y > threshold);
    nav.classList.toggle('hide', y > lastY && y > threshold + 200 && !document.body.classList.contains('menu-open'));
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const menu = document.getElementById('menu');
  // mobile quick bar: appears after the first screen, steps aside for the footer and the menu
  const mbar = document.getElementById('mbar');
  if (mbar && !/\/reserve\//.test(location.pathname)) {
    const foot = document.querySelector('.foot');
    const upd = () => {
      const past = window.scrollY > innerHeight * 0.6;
      const atFoot = foot && foot.getBoundingClientRect().top < innerHeight - 40;
      mbar.classList.toggle('show', past && !atFoot && !document.body.classList.contains('menu-open'));
    };
    addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
  }
  const menuBtn = document.querySelector('.menu-btn');
  function toggleMenu(open) {
    menu.classList.toggle('open', open);
    menu.setAttribute('aria-hidden', String(!open));
    menuBtn.setAttribute('aria-expanded', String(open));
    document.body.classList.toggle('menu-open', open);
    if (lenis) open ? lenis.stop() : lenis.start();
    menu.querySelectorAll('a.big').forEach((a, i) => { a.style.transitionDelay = open ? (0.15 + i * 0.06) + 's' : '0s'; });
  }
  if (menuBtn) {
    menuBtn.addEventListener('click', () => toggleMenu(true));
    menu.querySelector('.menu-close').addEventListener('click', () => toggleMenu(false));
    menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => toggleMenu(false)));
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('open')) toggleMenu(false); });
  }

  /* ---- cursor ---- */
  const cur = document.getElementById('cur');
  if (cur && fine && !reduce) {
    let x = -100, y = -100, cx = -100, cy = -100;
    window.addEventListener('pointermove', e => { x = e.clientX; y = e.clientY; }, { passive: true });
    (function loop() { cx += (x - cx) * 0.2; cy += (y - cy) * 0.2; cur.style.transform = `translate(${cx}px,${cy}px)`; requestAnimationFrame(loop); })();
    const label = cur.querySelector('span');
    document.addEventListener('pointerover', e => {
      const t = e.target.closest('[data-cursor], .frame.on, .stack');
      if (t) { label.textContent = t.dataset.cursor || (t.classList.contains('stack') ? 'Read' : 'View'); cur.classList.add('big'); }
      else cur.classList.remove('big');
    });
  } else if (cur) cur.remove();

  /* ---- split headings into words ---- */
  function split(el) {
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            const w = document.createElement('span'); w.className = 'w';
            const s = document.createElement('span'); s.textContent = part; w.appendChild(s); frag.appendChild(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') walk(n);
      });
    };
    walk(el);
    return el.querySelectorAll('.w > span');
  }

  function reveals(scope) {
    scope = scope || document;
    if (reduce || !hasGsap) return;
    scope.querySelectorAll('[data-split]:not([data-hold])').forEach(el => {
      const words = split(el);
      gsap.set(words, { yPercent: 110 });
      ScrollTrigger.create({ trigger: el, start: 'top 88%', once: true,
        onEnter: () => gsap.to(words, { yPercent: 0, duration: 1.3, ease: 'expo.out', stagger: 0.06 }) });
    });
    scope.querySelectorAll('[data-reveal]').forEach(el => {
      ScrollTrigger.create({ trigger: el, start: 'top 90%', once: true,
        onEnter: () => gsap.to(el, { opacity: 1, y: 0, duration: 1.2, ease: 'expo.out', delay: 0.1 }) });
    });
  }

  /* ---- conversion tracking (no-op unless analytics or ad tags were accepted) ---- */
  const META = { reservation_request: 'Lead', whatsapp_click: 'Contact', phone_click: 'Contact', directions_click: 'FindLocation', sign_up: 'CompleteRegistration' };
  function track(name, params) {
    try { if (window.gtag) window.gtag('event', name, params || {}); } catch (e) {}
    try { if (window.fbq && META[name]) window.fbq('track', META[name], params || {}); } catch (e) {}
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]'); if (!a) return;
    const h = a.getAttribute('href');
    if (/wa\.me\//.test(h)) track('whatsapp_click', { link_text: a.textContent.trim().slice(0, 40) });
    else if (/^tel:/.test(h)) track('phone_click');
    else if (/google\.com\/maps/.test(h)) track('directions_click');
  }, { capture: true });

  /* ---- letters form ---- */
  function encode(fd) { return new URLSearchParams(fd).toString(); }
  async function netlifyPost(form) {
    try {
      const r = await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: encode(new FormData(form)) });
      return r.ok;
    } catch (e) { return false; }
  }
  document.querySelectorAll('.f-form').forEach(f => {
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const msg = f.parentElement.querySelector('.f-msg');
      const email = f.querySelector('[name=email]').value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { msg.textContent = 'That email looks incomplete.'; return; }
      msg.textContent = 'Sending...';
      await netlifyPost(f);
      msg.textContent = 'Thank you. We write rarely.';
      track('sign_up', { method: 'letters' });
      f.reset();
    });
  });

  /* video helpers */
  const portrait = () => matchMedia('(max-aspect-ratio: 4/5)').matches;
  function lazyVideos(selector) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => {
        const v = en.target;
        if (en.isIntersecting) {
          if (!v.src && v.dataset.src) v.src = (root.getAttribute('data-mode') === 'night' && v.dataset.night) ? v.dataset.night : v.dataset.src;
          if (!reduce) v.play().catch(() => {});
        } else v.pause();
      });
    }, { rootMargin: '200px 0px' });
    document.querySelectorAll(selector).forEach(v => io.observe(v));
    return io;
  }

  return { track, root, reduce, fine, lenis, setMode, onMode: fn => modeListeners.push(fn), split, reveals, netlifyPost, portrait, lazyVideos };
})();

if (!document.body.classList.contains('home')) {
  window.addEventListener('load', () => SP.reveals());
  if (SP.reduce || typeof gsap === 'undefined') document.querySelectorAll('[data-reveal]').forEach(el => { el.style.opacity = 1; el.style.transform = 'none'; });
}
