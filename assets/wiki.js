{
  const $ = (s, r = document) => r.querySelector(s);
  const norma = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const btn = $('.menu-btn'), menu = $('#menu');
  btn.addEventListener('click', () => {
    const aberto = menu.classList.toggle('aberto');
    btn.setAttribute('aria-expanded', aberto);
  });

  const q = $('#q'), lista = $('#resultados');
  const base = INDICE.map(p => ({ ...p, nn: norma([p.n, ...p.a].join(' ')), tt: norma(p.t) }));
  function buscar() {
    const termo = norma(q.value.trim());
    lista.replaceChildren();
    lista.hidden = termo.length < 2;
    if (lista.hidden) return;
    const palavras = termo.split(/\s+/);
    const achados = base.map(p => {
      let pontos = 0;
      for (const w of palavras) {
        if (p.nn.startsWith(w)) pontos += 20; else if (p.nn.includes(w)) pontos += 10;
        else if (p.tt.includes(w)) pontos += 1; else return null;
      }
      return { p, pontos };
    }).filter(Boolean).sort((a, b) => b.pontos - a.pontos || a.p.n.localeCompare(b.p.n, 'pt')).slice(0, 12);
    for (const { p } of achados) {
      const li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('small');
      a.href = p.u; a.dataset.cat = p.c; a.textContent = p.n; s.textContent = p.s;
      a.append(' ', s); li.append(a); lista.append(li);
    }
    if (!achados.length) { const li = document.createElement('li'); li.className = 'vazio'; li.textContent = 'Nada encontrado'; lista.append(li); }
  }
  q.addEventListener('input', buscar);
  q.addEventListener('focus', buscar);
  $('.busca').addEventListener('submit', e => { e.preventDefault(); $('a', lista)?.click(); });
  document.addEventListener('click', e => { if (!e.target.closest('.busca')) lista.hidden = true; });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { lista.hidden = true; return; }
    if (e.key === '/' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); return; }
    if (!lista.hidden && /^Arrow(Up|Down)$/.test(e.key)) {
      const as = [...lista.querySelectorAll('a')], i = as.indexOf(document.activeElement);
      e.preventDefault(); as[(i + (e.key === 'ArrowDown' ? 1 : -1) + as.length) % as.length]?.focus();
    }
  });

  for (const g of document.querySelectorAll('.grafo')) {
    g.scrollLeft = (g.scrollWidth - g.clientWidth) / 2; g.scrollTop = (g.scrollHeight - g.clientHeight) / 2;
    const linhas = [...g.querySelectorAll('line')], nos = [...g.querySelectorAll('a')];
    const foco = id => {
      g.classList.toggle('com-foco', id != null);
      const viz = new Set([id]);
      for (const l of linhas) {
        const on = l.dataset.a === id || l.dataset.b === id;
        l.classList.toggle('on', on); if (on) { viz.add(l.dataset.a); viz.add(l.dataset.b); }
      }
      for (const n of nos) n.classList.toggle('on', viz.has(n.dataset.id));
    };
    for (const n of nos) {
      n.addEventListener('pointerenter', () => foco(n.dataset.id)); n.addEventListener('pointerleave', () => foco(null));
      n.addEventListener('focus', () => foco(n.dataset.id)); n.addEventListener('blur', () => foco(null));
    }
  }
}
