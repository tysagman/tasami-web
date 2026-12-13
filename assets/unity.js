// Unity bölümü: yayın geri sayımı ve önce/sonra karşılaştırma kaydırıcısı.
(() => {
  const cd = document.querySelector('.cd[data-launch]');
  if (cd) {
    const end = Date.parse(cd.dataset.launch);
    const el = k => cd.querySelector(`[data-cd="${k}"]`);
    const pad = n => String(n).padStart(2, '0');
    const tick = () => {
      const ms = end - Date.now();
      if (!(ms > 0)) {
        cd.classList.add('live');
        cd.querySelector('.cd-t').textContent = cd.dataset.live;
        return;
      }
      const s = Math.floor(ms / 1000);
      el('d').textContent = pad(Math.floor(s / 86400));
      el('h').textContent = pad(Math.floor(s / 3600) % 24);
      el('m').textContent = pad(Math.floor(s / 60) % 60);
      el('s').textContent = pad(s % 60);
      setTimeout(tick, 1000 - (Date.now() % 1000));
    };
    tick();
  }

  document.querySelectorAll('.cmp').forEach(c => {
    const r = c.querySelector('.cmp-r');
    const set = v => { c.style.setProperty('--x', v + '%'); };
    r.addEventListener('input', () => set(r.value));
    // ekrana ilk girişte kısa bir tanıtım hareketi
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      new IntersectionObserver(([e], o) => {
        if (!e.isIntersecting) return;
        o.disconnect();
        const t0 = performance.now();
        const anim = t => {
          if (r.dataset.touched) return;
          const k = Math.min(1, (t - t0) / 2200);
          const v = 50 + Math.sin(k * Math.PI * 2) * 28 * (1 - k);
          set(v); r.value = v;
          if (k < 1) requestAnimationFrame(anim);
        };
        requestAnimationFrame(anim);
      }, { threshold: 0.5 }).observe(c);
    }
    ['pointerdown', 'keydown', 'touchstart'].forEach(ev => r.addEventListener(ev, () => { r.dataset.touched = 1; }, { passive: true }));
  });

  // kartlarda imleci izleyen ışık
  document.querySelectorAll('.u-card').forEach(k => k.addEventListener('pointermove', e => {
    const b = k.getBoundingClientRect();
    k.style.setProperty('--mx', ((e.clientX - b.left) / b.width * 100) + '%');
    k.style.setProperty('--my', ((e.clientY - b.top) / b.height * 100) + '%');
  }));
})();
