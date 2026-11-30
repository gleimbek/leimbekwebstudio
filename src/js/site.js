// Leimbek Web Studio: menú en celular, estudio en vivo de la portada y botones para compartir.
(function () {
  const lang = document.documentElement.lang.startsWith('en') ? 'en' : 'es';
  const T = {
    es: { copied: 'Enlace copiado', shareText: 'Mira a quién le puedes pedir tu sitio web: Leimbek Web Studio' },
    en: { copied: 'Link copied', shareText: 'Here is who can build your website: Leimbek Web Studio' },
  }[lang];

  // Menú del celular
  const menuBtn = document.querySelector('.menu-btn');
  const nav = document.querySelector('.nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', (e) => {
      if (e.target.closest('a')) { nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Aviso breve
  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.setAttribute('role', 'status');
  document.body.append(toast);
  const say = (msg) => { toast.textContent = msg; toast.classList.add('on'); setTimeout(() => toast.classList.remove('on'), 2200); };

  // Compartir: cada botón arma su enlace con la dirección de esta página
  const url = location.origin + location.pathname;
  const text = T.shareText;
  const links = {
    whatsapp: `https://wa.me/?text=${encodeURIComponent(text + ' ' + url)}`,
    facebook: `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`,
    linkedin: `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(url)}`,
    x: `https://twitter.com/intent/tweet?text=${encodeURIComponent(text)}&url=${encodeURIComponent(url)}`,
  };
  document.querySelectorAll('[data-share]').forEach((el) => {
    const kind = el.dataset.share;
    if (links[kind]) { el.href = links[kind]; return; }
    if (kind === 'copy') {
      el.addEventListener('click', async () => {
        try { await navigator.clipboard.writeText(url); say(T.copied); } catch (e) { prompt('', url); }
      });
    }
    if (kind === 'native') {
      if (!navigator.share) { el.hidden = true; return; }
      el.addEventListener('click', () => navigator.share({ title: document.title, text, url }).catch(() => {}));
    }
  });

  // Estudio en vivo: escribe el código de una página de ejemplo y muestra cada parte al terminarla
  const code = document.querySelector('.studio-code');
  const view = document.querySelector('.studio-view');
  if (!code || !view) return;
  const parts = JSON.parse(code.dataset.parts);
  const pieces = [...view.children];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  // Una sola pasada: así el resaltado de etiquetas no se mezcla con el de los textos entre comillas
  const paint = (s) => esc(s).replace(/(&lt;\/?[a-z0-9]+)|("[^"]*"?)/g,
    (m, tag, str) => (tag ? `<span class="tag">${tag}</span>` : `<span class="str">${str}</span>`));

  if (reduce) {
    code.innerHTML = paint(parts.join('\n'));
    pieces.forEach((p) => p.classList.add('on'));
    return;
  }
  let typed = '';
  let part = 0;
  let i = 0;
  const caret = '<span class="caret"></span>';
  function tick() {
    if (part >= parts.length) {
      setTimeout(() => { typed = ''; part = 0; i = 0; pieces.forEach((p) => p.classList.remove('on')); tick(); }, 5200);
      return;
    }
    const chunk = parts[part];
    if (i < chunk.length) {
      typed += chunk[i++];
      code.innerHTML = paint(typed) + caret;
      setTimeout(tick, chunk[i - 1] === '\n' ? 90 : 22);
    } else {
      if (pieces[part]) pieces[part].classList.add('on');
      typed += '\n';
      part++;
      i = 0;
      setTimeout(tick, 380);
    }
  }
  // Empieza cuando la portada está a la vista
  new IntersectionObserver((entries, obs) => {
    if (entries[0].isIntersecting) { obs.disconnect(); tick(); }
  }).observe(code);
})();

// Formulario de contacto: arma el mensaje y lo abre en WhatsApp o en el correo (no se envía nada solo)
(function () {
  document.querySelectorAll('form.cform').forEach((form) => {
    const cfg = JSON.parse(form.dataset.cfg);
    form.addEventListener('submit', (ev) => {
      ev.preventDefault();
      const d = new FormData(form);
      const lines = [cfg.intro, '', `${cfg.l_name}: ${d.get('name')}`];
      if (d.get('business')) lines.push(`${cfg.l_business}: ${d.get('business')}`);
      lines.push(`${cfg.l_type}: ${d.get('type')}`, `${cfg.l_budget}: ${d.get('budget')}`, '', `${cfg.l_msg}: ${d.get('msg')}`);
      const text = lines.join('\n');
      const via = ev.submitter && ev.submitter.value;
      if (via === 'mail') {
        location.href = `mailto:${cfg.email}?subject=${encodeURIComponent(cfg.subject)}&body=${encodeURIComponent(text)}`;
      } else {
        window.open(`https://wa.me/${cfg.wa}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
      }
    });
  });
})();
