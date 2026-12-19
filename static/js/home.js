/* So[Pour] homepage choreography */
{
  const { reduce } = SP;
  const motion = !reduce && typeof gsap !== 'undefined';
  const desktop = () => matchMedia('(min-width: 961px)').matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  /* ---------- hero videos ---------- */
  const dayV = document.querySelector('.hv-day');
  const nightV = document.querySelector('.hv-night');
  const pick = v => (SP.portrait() ? v.dataset.port : v.dataset.land);
  const activeHero = () => (document.documentElement.getAttribute('data-mode') === 'night' ? nightV : dayV);
  let heroPaused = reduce;
  function playHero() {
    [dayV, nightV].forEach(v => {
      if (v === activeHero()) { if (!v.src) v.src = pick(v); if (!heroPaused) v.play().catch(() => {}); }
      else v.pause();
    });
  }
  playHero();
  SP.onMode(playHero);
  const pauseBtn = document.querySelector('.pause');
  pauseBtn.textContent = heroPaused ? '[ Play ]' : '[ Pause ]';
  pauseBtn.addEventListener('click', () => {
    heroPaused = !heroPaused;
    pauseBtn.setAttribute('aria-pressed', String(heroPaused));
    pauseBtn.textContent = heroPaused ? '[ Play ]' : '[ Pause ]';
    heroPaused ? activeHero().pause() : activeHero().play().catch(() => {});
  });

  /* ---------- preloader ---------- */
  const pre = document.getElementById('pre');
  let seen = false;
  try { seen = sessionStorage.getItem('sp-pre') === '1'; } catch (e) {}
  const heroWords = () => document.querySelectorAll('.hero-copy .w > span');
  function intro() {
    if (!motion) return;
    gsap.fromTo('.hero-copy .lbl, .hero-meta', { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 1.2, ease: 'expo.out', stagger: 0.1, delay: 0.15 });
    gsap.to(heroWords(), { yPercent: 0, duration: 1.4, ease: 'expo.out', stagger: 0.07 });
  }
  function start() {
    SP.reveals();
    if (!motion) { pre.classList.add('done'); return; }
    SP.split(document.querySelector('.hero-copy .h1'));
    gsap.set(heroWords(), { yPercent: 110 });
    if (seen) { pre.classList.add('done'); intro(); return; }
    try { sessionStorage.setItem('sp-pre', '1'); } catch (e) {}
    const lb = pre.querySelector('.lg-lb'), rb = pre.querySelector('.lg-rb');
    const pour = pre.querySelectorAll('.lg-pour path'), so = pre.querySelectorAll('.lg-so path');
    const extra = pre.querySelectorAll('.lg-by, .lg-reg');
    gsap.set([lb, rb, extra], { opacity: 0 });
    gsap.set(lb, { x: 70 }); gsap.set(rb, { x: -70 });
    gsap.set(pour, { opacity: 0, y: 8 }); gsap.set(so, { opacity: 0, x: -10 });
    const phone = innerWidth < 861;
    const tl = gsap.timeline({ onComplete: () => pre.classList.add('done') });
    tl.to([lb, rb], { opacity: 1, duration: 0.5, ease: 'power2.out' })
      .to(lb, { x: 0, duration: 1.15, ease: 'expo.inOut' }, 0.35)
      .to(rb, { x: 0, duration: 1.15, ease: 'expo.inOut' }, 0.35)
      .to(pour, { opacity: 1, y: 0, duration: 0.8, ease: 'expo.out', stagger: 0.07 }, 0.75)
      .to(so, { opacity: 1, x: 0, duration: 0.9, ease: 'expo.out', stagger: 0.06 }, 0.85)
      .to(extra, { opacity: 1, duration: 0.6 }, 1.25)
      ;
    if (!phone) {
      tl.to('.pre-logo', { opacity: 0, scale: 0.97, duration: 0.6, ease: 'power2.in' }, 2.05)
        .to('.pre-l', { xPercent: -100, duration: 1.25, ease: 'expo.inOut' }, 2.25)
        .to('.pre-r', { xPercent: 100, duration: 1.25, ease: 'expo.inOut' }, 2.25)
        .add(intro, 2.75);
    } else {
      // the word steps back, the two brackets become the edges of the doors and carry them open
      const svg = pre.querySelector('.pre-logo svg'), k = 272 / svg.getBoundingClientRect().width;
      const toL = -innerWidth * 0.505 * k, toR = innerWidth * 0.505 * k;
      tl.to([pour, so, extra], { opacity: 0, duration: 0.45, ease: 'power2.in' }, 2.0)
        .to(lb, { x: toL, duration: 1.6, ease: 'power3.inOut' }, 2.35)
        .to(rb, { x: toR, duration: 1.6, ease: 'power3.inOut' }, 2.35)
        .to('.pre-l', { xPercent: -100, duration: 1.6, ease: 'power3.inOut' }, 2.35)
        .to('.pre-r', { xPercent: 100, duration: 1.6, ease: 'power3.inOut' }, 2.35)
        .add(intro, 3.0);
    }
  }

  /* ---------- hero folds into the brackets ---------- */
  function heroFold() {
    if (!motion) return;
    gsap.matchMedia().add('(min-width: 861px)', () => {
      gsap.timeline({ scrollTrigger: { trigger: '.hero', start: 'top top', end: '+=100%', scrub: 0.6, pin: true, anticipatePin: 1 } })
        .to('.hero-copy, .cue, .pause', { opacity: 0, y: -40, duration: 0.35, ease: 'none' }, 0)
        .fromTo('.hero-media', { clipPath: 'inset(0% 0vw 0% 0vw round 0px)' }, { clipPath: 'inset(19% 30vw 19% 30vw round 24px)', duration: 1, ease: 'none' }, 0)
        .to('.hero-scrim', { opacity: 0, duration: 1, ease: 'none' }, 0)
        .fromTo('.hbr-l', { x: '-30vw', top: '0%', bottom: '0%' }, { x: 0, top: '19%', bottom: '19%', duration: 1, ease: 'none' }, 0)
        .fromTo('.hbr-r', { x: '30vw', top: '0%', bottom: '0%' }, { x: 0, top: '19%', bottom: '19%', duration: 1, ease: 'none' }, 0)
        .fromTo('.hbr', { opacity: 0 }, { opacity: 1, duration: 0.35, ease: 'none' }, 0.2);
    });
  }

  /* ---------- manifesto ---------- */
  function manifesto() {
    const el = document.getElementById('manifesto');
    const parts = [];
    [...el.childNodes].forEach(n => n.textContent.split(/\s+/).filter(Boolean).forEach(w => parts.push({ w, hl: n.nodeType === 1 })));
    el.innerHTML = parts.map(p => `<span class="mw${p.hl ? ' hl' : ''}">${p.w.replace(/</g, '&lt;')}</span>`).join(' ');
    const words = el.querySelectorAll('.mw');
    if (!motion) { words.forEach(w => w.style.opacity = 1); return; }
    gsap.to(words, { opacity: 1, stagger: 0.1, ease: 'none', scrollTrigger: { trigger: el, start: 'top 80%', end: 'bottom 45%', scrub: true } });
    const last = words[words.length - 1];
    ScrollTrigger.create({ trigger: el, start: 'bottom 50%', onEnter: () => last.style.color = 'var(--hi)', onLeaveBack: () => last.style.color = '' });
  }

  /* ---------- then & now: the two pictures open like a book in 3D, then tilt to the pointer ---------- */
  function btb() {
    const box = document.getElementById('btb');
    if (!box) return;
    const figs = [...box.querySelectorAll('.tn-p')];
    if (!motion || typeof gsap === 'undefined') { figs.forEach(f => f.style.opacity = 1); return; }
    const mob = matchMedia('(max-width: 600px)').matches;
    const ang = mob ? 34 : 42;
    // scroll: angled inward, set back and dim; swing open and settle flat by the time the pair reaches mid-screen
    const tl = gsap.timeline({ scrollTrigger: { trigger: box, start: 'top 95%', end: 'center 55%', scrub: 0.8 } });
    tl.fromTo(figs[0], { rotateY: ang, rotateX: 10, z: -260, x: '18%', opacity: 0.25, transformOrigin: '100% 50%' },
                       { rotateY: 0, rotateX: 0, z: 0, x: '0%', opacity: 1, ease: 'power2.out' }, 0)
      .fromTo(figs[1], { rotateY: -ang, rotateX: 10, z: -260, x: '-18%', opacity: 0.25, transformOrigin: '0% 50%' },
                       { rotateY: 0, rotateX: 0, z: 0, x: '0%', opacity: 1, ease: 'power2.out' }, 0.06);
    // leaving: a gentle lean back, so the pair has depth on the way out too
    gsap.fromTo(figs, { rotateX: 0 }, { rotateX: -7, ease: 'none', immediateRender: false,
      scrollTrigger: { trigger: box, start: 'center 40%', end: 'bottom top', scrub: true } });
    // the photos drift inside their frames
    box.querySelectorAll('.tn-p img').forEach(img => gsap.fromTo(img, { scale: 1.08, yPercent: -2 }, { scale: 1.0, yPercent: 2, ease: 'none',
      scrollTrigger: { trigger: box, start: 'top bottom', end: 'bottom top', scrub: true } }));
    // pointer: each card tilts toward the cursor, the year floats forward, a soft light follows
    if (!matchMedia('(pointer: fine)').matches) return;
    box.querySelectorAll('.card').forEach(card => {
      card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
        card.classList.add('on');
        card.style.transform = `rotateY(${(px - 0.5) * 14}deg) rotateX(${(0.5 - py) * 11}deg) translateZ(30px)`;
        card.style.setProperty('--gx', (px * 100).toFixed(1) + '%'); card.style.setProperty('--gy', (py * 100).toFixed(1) + '%');
      });
      card.addEventListener('pointerleave', () => { card.classList.remove('on'); card.style.transform = ''; });
    });
  }

  /* ---------- the pour: smoothed scroll scrub ---------- */
  function pour() {
    const v = document.getElementById('pour-v');
    const copy = document.getElementById('pour-copy');
    const sec = document.getElementById('pour');
    if (motion && desktop()) {
      v.src = v.dataset.scrub; v.load();
      gsap.set(copy, { opacity: 0, y: 30 });
      const nm = nameMorph(copy);
      let ready = false, target = 0, cur = 0, onScreen = false;
      v.addEventListener('loadedmetadata', () => { ready = true; v.pause(); });
      ScrollTrigger.create({ trigger: sec, start: 'top top', end: 'bottom bottom', onToggle: s => onScreen = s.isActive,
        onUpdate: s => {
          if (ready) target = s.progress * (v.duration - 0.08);
          const p = clamp((s.progress - 0.1) / 0.16, 0, 1);
          gsap.set(copy, { opacity: p, y: 30 * (1 - p) });
          nm(clamp((s.progress - 0.48) / 0.22, 0, 1));
        } });
      (function loop() {
        if (ready && onScreen) {
          cur += (target - cur) * 0.14;
          if (Math.abs(v.currentTime - cur) > 0.03 && !v.seeking) v.currentTime = cur;
        }
        requestAnimationFrame(loop);
      })();
    } else {
      v.dataset.src = SP.portrait() ? v.dataset.port : v.dataset.scrub;
      v.loop = true;
      SP.lazyVideos('#pour-v');
      const nm = nameMorph(copy);
      if (!motion || typeof ScrollTrigger === 'undefined') nm(1);
      else {
        // one more scroll turns Sopore into So[Pour]; scrolling back brings Sopore back
        let tgt = 0, m = 0, on = false;
        ScrollTrigger.create({ trigger: sec, start: 'top top', end: 'bottom bottom', onToggle: st => on = st.isActive,
          onUpdate: st => { tgt = clamp((st.progress - 0.3) / 0.4, 0, 1); } });
        nm(0);
        (function loop() { if (Math.abs(tgt - m) > 0.001) { m += (tgt - m) * 0.12; nm(m); } requestAnimationFrame(loop); })();
      }
    }
  }


  /* Sopore -> So[Pour]: m runs 0..1 */
  function nameMorph(copy) {
    const w1 = copy.querySelector('.w1'), w2 = copy.querySelector('.w2'), s1 = copy.querySelector('.s1'), s2 = copy.querySelector('.s2');
    const b = w2.querySelectorAll('b');
    return m => {
      const out = clamp(m / 0.55, 0, 1), inn = clamp((m - 0.35) / 0.65, 0, 1);
      w1.style.opacity = 1 - out; w1.style.transform = `translateY(${-0.35 * out}em)`; w1.style.filter = `blur(${out * 6}px)`;
      w2.style.opacity = inn; w2.style.transform = `translateY(${0.35 * (1 - inn)}em)`;
      const sp = (1 - inn) * 0.5; b[0].style.transform = `translateX(${sp}em)`; b[1].style.transform = `translateX(${-sp}em)`; b[1].style.display = 'inline-block';
      s1.style.opacity = 1 - out; s2.style.opacity = inn;
    };
  }

  /* ---------- held space: the brackets open ---------- */
  function held() {
    const sec = document.getElementById('held'); if (!sec) return;
    const pin = sec.querySelector('.held-pin');
    const L = sec.querySelector('.hb.l'), R = sec.querySelector('.hb.r');
    const beats = [...sec.querySelectorAll('.beat')], ticks = [...sec.querySelectorAll('.held-prog i')];
    const media = sec.querySelector('.held-media'), vid = media.querySelector('video');
    const n = beats.length;
    const beatsBox = sec.querySelector('.held-beats');
    let G = null;
    const AR = 11.17 / 62.24;  // the logo bracket's width to height
    const HOLD = 1.4;          // extra scroll, in screens, held on the final line
    function layout() {
      const mob = innerWidth < 860;
      const mw = media.offsetWidth, mh = media.offsetHeight;
      const H = mh * 1.12, W = H * AR, gap = mob ? 8 : 16;
      const gEnd = mw / 2 + gap;                       // final: brackets hug the card
      const gStart = gEnd * (mob ? 0.94 : 0.78);       // first: a little closer in
      [L, R].forEach(b => { b.style.width = W + 'px'; b.style.height = H + 'px'; });
      beatsBox.style.width = Math.max(180, 2 * gStart - (mob ? 16 : 48)) + 'px';
      G = { W, H, gEnd, gStart };
    }
    const render = p => {
      if (!G) layout();
      const g = G.gStart + (G.gEnd - G.gStart) * p;
      L.style.transform = `translate(${(-g - G.W).toFixed(1)}px, -50%)`;
      R.style.transform = `translate(${g.toFixed(1)}px, -50%)`;
      const f = Math.min(n - 1, p * (n - 1 + HOLD));   // the last line and its video stay on screen for a while before the page moves on
      beats.forEach((el, i) => { const d = Math.abs(f - i); const o = clamp(1 - d * 1.8, 0, 1);
        el.style.opacity = o; el.style.transform = `translateY(${(i - f) * 40}px)`; el.style.pointerEvents = o > 0.5 ? 'auto' : 'none'; });
      ticks.forEach((t, i) => t.classList.toggle('on', Math.round(f) >= i));
      const mm = clamp((f - (n - 2)) / 1, 0, 1);
      media.style.opacity = mm; media.style.transform = `translate(-50%,-50%) scale(${(0.9 + 0.1 * mm).toFixed(3)})`;
      beats[n - 1].classList.toggle('on-media', mm > 0.5);
      if (mm > 0.05) { if (!vid.src) vid.src = (innerWidth <= 860 && vid.dataset.sq) ? vid.dataset.sq : vid.dataset.src; if (vid.paused && !reduce) vid.play().catch(() => {}); } else if (!vid.paused) vid.pause();
    };
    let lastP = 0;
    addEventListener('resize', () => { layout(); render(lastP); });
    if (!motion || typeof ScrollTrigger === 'undefined') { sec.classList.add('static'); return; }
    render(0);
    ScrollTrigger.create({ trigger: sec, pin: pin, start: 'top top', end: () => '+=' + innerHeight * (n - 0.4 + HOLD) * (innerWidth < 860 ? 0.62 : 1), scrub: true, onUpdate: s => { lastP = s.progress; render(s.progress); } });
  }

  /* ---------- ascending: the lollipop tower ---------- */
  function ascending() {
    const sec = document.getElementById('ascending');
    const tw = document.getElementById('tw');
    const plates = [...sec.querySelectorAll('.plate')];
    const panels = [...sec.querySelectorAll('.fp')];
    // each floor can have a night clip: pick the one that matches the mode, and swap on change
    const isNight = () => document.documentElement.getAttribute('data-mode') === 'night';
    const fsrc = v => (isNight() && v.dataset.night) ? v.dataset.night : v.dataset.src;
    function syncFloorMode() {
      panels.forEach(p => { const v = p.querySelector('video'); if (!v || !v.dataset.night) return;
        v.poster = isNight() ? v.dataset.posterNight : v.dataset.posterDay;
        if (!v.getAttribute('src')) return;
        const want = fsrc(v);
        if (v.getAttribute('src') === want) return;
        const playing = !v.paused;
        v.src = want;
        if (playing && !reduce) v.play().catch(() => {});
      });
    }
    syncFloorMode();
    SP.onMode(syncFloorMode);
    const ticks = [...sec.querySelectorAll('.asc-prog i')];
    const n = panels.length;
    let cur = -1, st = null;

    function vids(i) {
      panels.forEach((p, j) => { const v = p.querySelector('video'); if (!v) return;
        if (j === i) { if (!v.src) v.src = fsrc(v); if (!reduce) v.play().catch(() => {}); } else v.pause(); });
    }
    // phones: swipe the floors, the sign follows
    const track = document.getElementById('panels');
    function mobileFloors() {
      let raf = 0;
      const sync = () => {
        raf = 0;
        const x = track.scrollLeft, w = panels[1] ? panels[1].offsetLeft - panels[0].offsetLeft : 1;
        const f = clamp(x / w, 0, n - 1), i = Math.round(f);
        if (i !== cur) { cur = i; plates.forEach((p, j) => p.classList.toggle('on', j === i)); ticks.forEach((t, j) => t.classList.toggle('on', j <= i)); }
        tw.style.setProperty('--ry', (-22 + (f / (n - 1)) * 44).toFixed(2) + 'deg');
        panels.forEach((p, j) => { const v = p.querySelector('video'); if (!v) return;
          if (Math.abs(f - j) < 0.6 && onScreen) { if (!v.src) v.src = fsrc(v); if (v.paused && !reduce) v.play().catch(() => {}); }
          else if (!v.paused) v.pause(); });
      };
      let onScreen = false;
      new IntersectionObserver(en => { onScreen = en[0].isIntersecting; sync(); }, { threshold: 0.25 }).observe(track);
      track.addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(sync); }, { passive: true });
      cur = -1; sync();
    }
    function show(i, dir) {
      if (i === cur) return;
      const prev = cur; cur = i;
      plates.forEach((p, j) => p.classList.toggle('on', j === i));
      ticks.forEach((t, j) => t.classList.toggle('on', j <= i));
      if (!desktop()) return;
      vids(i);
      const inc = panels[i], out = prev >= 0 ? panels[prev] : null;
      if (out) {
        if (motion) gsap.to(out, { rotateX: dir > 0 ? -55 : 55, yPercent: dir > 0 ? -12 : 12, opacity: 0, duration: 0.7, ease: 'power3.in', transformPerspective: 1600, onComplete: () => out.classList.remove('on') });
        else out.classList.remove('on');
      }
      inc.classList.add('on');
      if (motion) gsap.fromTo(inc, { rotateX: dir > 0 ? 60 : -60, yPercent: dir > 0 ? 14 : -14, opacity: 0 }, { rotateX: 0, yPercent: 0, opacity: 1, duration: 1.1, ease: 'expo.out', delay: out ? 0.25 : 0, transformPerspective: 1600 });
      else gsap && gsap.set ? gsap.set(inc, { opacity: 1 }) : (inc.style.opacity = 1);
    }

    if (motion) {
      const mm = gsap.matchMedia();
      mm.add('(min-width: 961px)', () => {
        const txt = panels.map(p => p.firstElementChild), med = panels.map(p => p.querySelector('.media'));
        const io3 = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
        // each floor holds while you read, then glides into the next
        const toC = p => { const x = p * (n - 1), i = Math.min(n - 2, Math.floor(x)), l = x - i; return i + io3(clamp((l - 0.26) / 0.48, 0, 1)); };
        let tgt = 0, c = -1, on = false;
        function frame(cv) {
          panels.forEach((p, j) => {
            const d = cv - j, a = Math.abs(d);
            if (a >= 1) { if (p.style.visibility !== 'hidden') { p.style.visibility = 'hidden'; p.style.opacity = 0; } return; }
            p.style.visibility = 'visible';
            p.style.opacity = clamp(1 - a * 1.7, 0, 1).toFixed(3);
            p.style.pointerEvents = a < 0.3 ? 'auto' : 'none';
            txt[j].style.transform = `translate3d(0,${(-d * 70).toFixed(1)}px,0)`;
            med[j].style.transform = `perspective(1400px) translate3d(0,${(-d * 36).toFixed(1)}px,${(-a * 90).toFixed(1)}px) rotateX(${(d * 14).toFixed(2)}deg)`;
          });
          const i = clamp(Math.round(cv), 0, n - 1);
          if (i !== cur) { cur = i; plates.forEach((p, j) => p.classList.toggle('on', j === i)); ticks.forEach((t, j) => t.classList.toggle('on', j <= i)); }
          panels.forEach((p, j) => { const v = p.querySelector('video'); if (!v) return;
            if (Math.abs(cv - j) < 1.4) { if (!v.src) v.src = fsrc(v); if (Math.abs(cv - j) < 1 && v.paused && !reduce) v.play().catch(() => {}); }
            else if (!v.paused) v.pause(); });
          tw.style.setProperty('--ry', (-26 + (cv / (n - 1)) * 52).toFixed(2) + 'deg');
        }
        panels.forEach(p => { p.classList.add('on'); p.style.visibility = 'hidden'; p.style.opacity = 0; });
        // on short screens the stage can be taller than the window: hold it only once its bottom (the whole sign) is in view
        const pinEl = sec.querySelector('.asc-pin');
        st = ScrollTrigger.create({ trigger: sec, start: () => 'top+=' + Math.max(0, pinEl.offsetHeight - innerHeight) + ' top', end: () => '+=' + innerHeight * n * 0.9, pin: pinEl, anticipatePin: 1, invalidateOnRefresh: true,
          onUpdate: s => { tgt = toC(s.progress); } });
        new IntersectionObserver(en => { on = en[0].isIntersecting; }, { rootMargin: '200px 0px' }).observe(sec);
        c = 0; frame(0);
        let alive = true;
        (function loop() {
          if (!alive) return;
          if (on && Math.abs(tgt - c) > 0.0005) { c += (tgt - c) * 0.1; frame(c); }
          requestAnimationFrame(loop);
        })();
        return () => { alive = false; st = null; panels.forEach(p => { p.style.cssText = ''; p.firstElementChild.style.transform = ''; const m = p.querySelector('.media'); if (m) m.style.transform = ''; }); };
      });
      mm.add('(max-width: 960px)', () => mobileFloors());
    } else {
      panels.forEach(p => p.classList.add('on'));
      if (!desktop()) mobileFloors(); else SP.lazyVideos('.fp video');
    }

    plates.forEach((p, i) => p.addEventListener('click', () => {
      if (st && desktop()) {
        const y = st.start + (st.end - st.start) * (i / (n - 1));
        SP.lenis ? SP.lenis.scrollTo(y, { duration: 1.4 }) : window.scrollTo({ top: y, behavior: 'smooth' });
      } else track.scrollTo({ left: panels[i].offsetLeft - panels[0].offsetLeft, behavior: 'smooth' });
    }));
    if (!motion && desktop()) show(0, 1);
  }

  /* ---------- the gallery: step back from one plate to the whole wall ---------- */
  function gallery() {
    const sec = document.getElementById('gallery'), mos = document.getElementById('mos'), title = document.getElementById('gal-title');
    const tiles = [...mos.querySelectorAll('.tile')], hero = mos.querySelector('.tile.mid');
    const plates = [...mos.querySelectorAll('button.tile')].sort((x, y) => x.dataset.i - y.dataset.i);
    let L = null, z = 0, zt = 0, extra = 0, et = 0;
    const ease = t => 1 - Math.pow(1 - t, 3);
    function layout() {
      const mob = innerWidth < 860, cols = mob ? 3 : 5, rows = mob ? 5 : 3;
      const g = mob ? 10 : 16;
      const cw = Math.min((innerWidth * (mob ? .92 : .9) - g * (cols - 1)) / cols, ((innerHeight * (mob ? .8 : .86)) - g * (rows - 1)) / rows * 0.8);
      const ch = cw * 1.25;
      mos.style.setProperty('--cw', cw + 'px'); mos.style.setProperty('--ch', ch + 'px');
      const cx = (cols - 1) / 2, cy = (rows - 1) / 2;
      L = { cw, ch, S: Math.max(innerWidth / cw, innerHeight / ch) * 1.03,
        pos: tiles.map(t => { const k = +t.dataset.k, c = k % cols, r = Math.floor(k / cols);
          const dx = (c - cx) * (cw + g), dy = (r - cy) * (ch + g); return { dx, dy, c, d: Math.hypot(c - cx, r - cy) }; }) };
    }
    function render() {
      const e = ease(z), sc = L.S + (1 - L.S) * e;
      tiles.forEach((t, i) => {
        const P = L.pos[i];
        if (t === hero) {
          t.style.width = (L.cw * sc) + 'px'; t.style.height = (L.ch * sc) + 'px';
          t.style.margin = `${-L.ch * sc / 2}px 0 0 ${-L.cw * sc / 2}px`;
          t.style.borderRadius = `${(1 - e) * 0 + e * 14}px`;
          t.style.setProperty('--scrim', String(Math.max(0, 1 - z * 2.2)));
          t.classList.toggle('done', z > 0.98);
          t.style.transform = `translate3d(0,${((P.c % 2 ? -1 : 1) * extra * 26).toFixed(1)}px,0)`;
          return;
        }
        const k = clamp((z - 0.12 - P.d * 0.05) / 0.55, 0, 1), ek = ease(k);
        const drift = (P.c % 2 ? -1 : 1) * extra * 26;
        t.style.transform = `translate3d(${(P.dx * sc).toFixed(1)}px,${(P.dy * sc + drift).toFixed(1)}px,0) scale(${(0.82 + 0.18 * ek).toFixed(3)})`;
        t.style.opacity = ek.toFixed(3);
        t.style.pointerEvents = ek > 0.6 ? 'auto' : 'none';
      });
      title.style.opacity = String(Math.max(0, 1 - z * 3.2));
      title.style.transform = `translateY(${-z * 60}px)`;
    }
    layout(); render();
    addEventListener('resize', () => { layout(); render(); });
    new IntersectionObserver((en, o) => { if (!en[0].isIntersecting) return; o.disconnect();
      mos.querySelectorAll('img[data-src]').forEach(im => { im.src = im.dataset.src; im.removeAttribute('data-src'); });
    }, { rootMargin: '150% 0px' }).observe(sec);
    if (motion && typeof ScrollTrigger !== 'undefined') {
      let on = false;
      ScrollTrigger.create({ trigger: sec, pin: '.gal-pin', start: 'top top', end: () => '+=' + innerHeight * 1.9, onToggle: s => on = true,
        onUpdate: s => { zt = clamp(s.progress / 0.78, 0, 1); et = clamp((s.progress - 0.78) / 0.22, 0, 1); } });
      new IntersectionObserver(en => { on = en[0].isIntersecting; }, { rootMargin: '200px 0px' }).observe(sec);
      (function loop() {
        if (on && (Math.abs(zt - z) > 0.0004 || Math.abs(et - extra) > 0.0004)) {
          z += (zt - z) * 0.11; extra += (et - extra) * 0.11; render();
        }
        requestAnimationFrame(loop);
      })();
    } else { sec.classList.add('static'); z = 1; render(); }

    // lightbox with next and previous
    const lb = document.getElementById('lightbox');
    const img = lb.querySelector('img'), no = lb.querySelector('.no'), cap = lb.querySelector('.cap');
    let last = null, at = 0;
    const pad = i => String(i + 1).padStart(2, '0');
    function shown(i) {
      at = (i + plates.length) % plates.length; const t = plates[at];
      img.style.opacity = 0;
      const nx = new Image(); nx.onload = () => { img.src = t.dataset.full; img.alt = t.dataset.cap; img.style.opacity = 1; }; nx.src = t.dataset.full;
      no.textContent = `No. ${pad(at)} of ${plates.length}`; cap.textContent = t.dataset.cap;
    }
    const close = () => { lb.classList.remove('open'); if (SP.lenis) SP.lenis.start(); if (last) last.focus(); };
    plates.forEach((t, i) => t.addEventListener('click', () => {
      last = t; shown(i); lb.classList.add('open'); if (SP.lenis) SP.lenis.stop(); lb.querySelector('.lb-x').focus();
    }));
    lb.querySelector('.prev').addEventListener('click', e => { e.stopPropagation(); shown(at - 1); });
    lb.querySelector('.next').addEventListener('click', e => { e.stopPropagation(); shown(at + 1); });
    lb.addEventListener('click', e => { if (e.target === lb || e.target.closest('.lb-x')) close(); });
    let sx = null;
    lb.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', e => { if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) shown(at + (dx < 0 ? 1 : -1)); sx = null; });
    addEventListener('keydown', e => {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowRight') shown(at + 1);
      if (e.key === 'ArrowLeft') shown(at - 1);
    });
  }

  /* ---------- pointer tilt ---------- */
  function tilt(el, max) {
    if (!el || !SP.fine || reduce) return;
    const host = el.parentElement;
    host.addEventListener('pointermove', e => {
      const r = host.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      gsap.to(el, { rotateY: x * max, rotateX: -y * max, duration: 0.8, ease: 'power3.out', transformPerspective: 1200 });
    });
    host.addEventListener('pointerleave', () => gsap.to(el, { rotateY: 0, rotateX: 0, duration: 1.2, ease: 'expo.out' }));
  }

  /* ---------- visit: live status ---------- */
  function status() {
    const el = document.getElementById('status');
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { hour: 'numeric', minute: 'numeric', hourCycle: 'h23', timeZone: 'Asia/Kolkata' }).formatToParts(new Date()).map(x => [x.type, x.value]));
    const m = (+p.hour) * 60 + (+p.minute);
    const open = m >= 600 && m < 1290;   // winter hours: 10 am to 9:30 pm
    el.classList.toggle('closed', !open);
    el.querySelector('span').textContent = open ? 'Open now, until 9:30 pm' : 'Closed now, opens at 10 am';
  }

  const run = () => {
    if (!location.hash) { window.scrollTo(0, 0); if (SP.lenis) SP.lenis.scrollTo(0, { immediate: true }); }
    heroFold(); manifesto(); btb(); pour(); held(); ascending(); gallery(); status();
    tilt(document.getElementById('sheet'), 10); tilt(document.getElementById('tilt'), 8);
    SP.lazyVideos('#tilt video');
    start();
    if (window.ScrollTrigger) { ScrollTrigger.refresh(); addEventListener('load', () => ScrollTrigger.refresh()); }
  };
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(run); else run();
}
