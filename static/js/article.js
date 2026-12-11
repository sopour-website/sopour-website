/* reading progress line for notes in The Read */
{
  const bar = document.getElementById('progress');
  const art = document.querySelector('.article');
  const tick = () => {
    const r = art.getBoundingClientRect();
    const p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight)));
    bar.style.transform = `scaleX(${p})`;
  };
  addEventListener('scroll', tick, { passive: true });
  tick();
}
