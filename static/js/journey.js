(function () {
  const chs = [...document.querySelectorAll('.ch')];
  const ys = [...document.querySelectorAll('#jy-num span')];
  const placeEl = document.getElementById('jy-place');
  const places = (placeEl.dataset.places || '').split('|');
  let cur = -1;
  const set = i => {
    if (i === cur) return; cur = i;
    ys.forEach((y, j) => y.classList.toggle('on', j === i));
    placeEl.innerHTML = places[i] || '';
  };
  set(0);
  const io = new IntersectionObserver(en => en.forEach(e => { if (e.isIntersecting) e.target.classList.add('in'); }), { rootMargin: '0px 0px -12% 0px' });
  chs.forEach(c => io.observe(c));
  const pick = () => {
    const mid = innerHeight * 0.55; let best = 0, bd = 1e9;
    chs.forEach((c, i) => { const r = c.getBoundingClientRect(); const d = Math.abs((r.top + r.height / 2) - mid); if (d < bd) { bd = d; best = i; } });
    set(best);
  };
  addEventListener('scroll', pick, { passive: true }); addEventListener('resize', pick); pick();
})();
