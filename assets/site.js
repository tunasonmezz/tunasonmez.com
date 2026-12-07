/* tunasonmez.com · hafif animasyonlar (hareket azaltma tercihine saygılı) */
{
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = document.createElement('style');
  css.textContent = `
  .js-r{opacity:0;transform:translateY(18px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
  .js-r.in{opacity:1;transform:none}
  .js-w{display:inline-block;opacity:0;transform:translateY(.35em);transition:opacity .55s ease,transform .55s cubic-bezier(.2,.7,.2,1)}
  .js-w.in{opacity:1;transform:none}
  .cur-dot,.cur-ring{position:fixed;left:0;top:0;pointer-events:none;z-index:99;border-radius:50%;transform:translate(-50%,-50%)}
  .cur-dot{width:7px;height:7px;background:#0b7a52}
  .cur-ring{width:34px;height:34px;border:1px solid rgba(11,122,82,.45);transition:width .2s ease,height .2s ease,background .2s ease}
  .cur-ring.big{width:56px;height:56px;background:rgba(11,122,82,.08)}
  @keyframes blink{50%{opacity:0}}`;
  document.head.appendChild(css);

  if (!still) {
    /* başlık: kelime kelime */
    const h = document.querySelector('.hero h1, .page-head h1');
    if (h) {
      let i = 0;
      const wrap = node => {
        [...node.childNodes].forEach(n => {
          if (n.nodeType === 3) {
            const frag = document.createDocumentFragment();
            n.textContent.split(/(\s+)/).forEach(part => {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
              const s = document.createElement('span');
              s.className = 'js-w'; s.textContent = part; s.style.transitionDelay = (i++ * 60) + 'ms';
              frag.appendChild(s);
            });
            n.replaceWith(frag);
          } else if (n.nodeType === 1) wrap(n);
        });
      };
      wrap(h);
      requestAnimationFrame(() => requestAnimationFrame(() => h.querySelectorAll('.js-w').forEach(w => w.classList.add('in'))));
    }

    /* kaydırınca beliren bloklar */
    const targets = document.querySelectorAll('.section h2, .section-head, .card, .prow, .do li, .job, .two .item, .story h2, .story h3, .story figure, .side > div, .toolset > div, .about .photo, .facts, .closing h2, .clist li, .flow li');
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    targets.forEach((t, k) => {
      if (t.getBoundingClientRect().top < innerHeight * .92) return;
      t.classList.add('js-r');
      const sib = t.parentElement ? [...t.parentElement.children].indexOf(t) : 0;
      t.style.transitionDelay = Math.min(sib, 4) * 80 + 'ms';
      io.observe(t);
    });

    /* sayaçlar */
    const fmt = (v, dec) => v.toLocaleString('tr-TR', { minimumFractionDigits: dec, maximumFractionDigits: dec });
    const counters = document.querySelectorAll('.stats strong, #ciro, .rows .v');
    const cio = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      cio.unobserve(e.target);
      const el = e.target, txt = el.textContent;
      const m = txt.match(/^([^\d]*)(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?(.*)$/);
      if (!m || /–/.test(txt) || /şube/.test(txt)) return;
      const dec = m[3] ? m[3].length : 0;
      const target = parseFloat(m[2].replace(/\./g, '') + (dec ? '.' + m[3] : ''));
      const t0 = performance.now(), dur = 1100;
      const step = now => {
        const p = Math.min(1, (now - t0) / dur), ease = 1 - Math.pow(1 - p, 3);
        el.textContent = m[1] + fmt(target * ease, dec) + m[4];
        if (p < 1) requestAnimationFrame(step); else el.textContent = txt;
      };
      requestAnimationFrame(step);
    }), { threshold: .6 });
    counters.forEach(c => cio.observe(c));

    /* çizgi grafiği çizilerek gelsin */
    const sl = document.getElementById('sl');
    if (sl) {
      sl.style.clipPath = 'inset(0 100% 0 0)';
      sl.getBoundingClientRect();
      sl.style.transition = 'clip-path 1.4s cubic-bezier(.4,0,.2,1) .3s';
      requestAnimationFrame(() => { sl.style.clipPath = 'inset(0 0 0 0)'; });
    }

    /* imleç: yalnız fareli ekranlarda */
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      const dot = document.createElement('div'), ring = document.createElement('div');
      dot.className = 'cur-dot'; ring.className = 'cur-ring';
      document.body.append(ring, dot);
      let x = innerWidth / 2, y = innerHeight / 2, rx = x, ry = y, shown = false;
      dot.style.opacity = ring.style.opacity = 0;
      addEventListener('mousemove', e => {
        x = e.clientX; y = e.clientY;
        if (!shown) { shown = true; dot.style.opacity = ring.style.opacity = 1; rx = x; ry = y; }
        dot.style.transform = `translate(${x}px,${y}px) translate(-50%,-50%)`;
        ring.classList.toggle('big', !!e.target.closest('a,button'));
      });
      document.addEventListener('mouseleave', () => { dot.style.opacity = ring.style.opacity = 0; shown = false; });
      const loop = () => { rx += (x - rx) * .16; ry += (y - ry) * .16; ring.style.transform = `translate(${rx}px,${ry}px) translate(-50%,-50%)`; requestAnimationFrame(loop); };
      loop();
    }
  }
}
