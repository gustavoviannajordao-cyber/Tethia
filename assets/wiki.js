{
  const $ = (s, r = document) => r.querySelector(s);
  const norma = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const q = $('#q'), lista = $('#resultados');
  const base = INDICE.map(p => ({ ...p, nn: norma([p.n, ...p.a].join(' ')), tt: norma(p.t) }));
  // Uma letra a mais, a menos ou trocada, ou duas invertidas.
  const perto = (a, b) => {
    if (a.length < 4 || Math.abs(a.length - b.length) > 1) return false;
    let i = 0;
    while (i < a.length && a[i] === b[i]) i++;
    if (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2)) return true;
    return a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i);
  };
  const cria = (tag, texto) => Object.assign(document.createElement(tag), { textContent: texto });
  function trecho(p, termo) {
    const i = p.tt.indexOf(termo);
    if (i < 0 || p.nn.includes(termo)) return p.r;
    const a = i < 50 ? 0 : p.t.indexOf(' ', i - 50) + 1, z = p.t.indexOf(' ', i + termo.length + 70);
    return (a ? '… ' : '') + p.t.slice(a, z < 0 ? undefined : z) + (z < 0 ? '' : ' …');
  }
  function buscar() {
    const termo = norma(q.value.trim());
    lista.replaceChildren();
    lista.hidden = termo.length < 2;
    if (lista.hidden) return;
    const palavras = termo.split(/\s+/);
    const achados = base.map(p => {
      let pontos = p.tt.includes(termo) ? 3 : 0;
      for (const w of palavras) {
        if (p.nn.startsWith(w)) pontos += 20; else if (p.nn.split(' ').some(x => x.startsWith(w))) pontos += 14; else if (p.nn.includes(w)) pontos += 10;
        else if (p.tt.includes(w)) pontos += 1; else if (perto(w, norma(p.n))) pontos += 12; else if (p.nn.split(' ').some(x => perto(w, x))) pontos += 8; else return null;
      }
      return { p, pontos };
    }).filter(Boolean).sort((a, b) => b.pontos - a.pontos || a.p.n.localeCompare(b.p.n, 'pt')).slice(0, 12);
    for (const { p } of achados) {
      const li = document.createElement('li'), a = document.createElement('a');
      a.href = p.u;
      a.append(cria('strong', p.n), cria('small', p.s), cria('span', trecho(p, termo)));
      li.append(a); lista.append(li);
    }
    if (!achados.length) lista.append(Object.assign(cria('li', 'Nada encontrado'), { className: 'vazio' }));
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

  // Com o mouse parado sobre um nome, mostra quem é.
  const porUrl = new Map(INDICE.map(p => [p.u, p]));
  let caixa = null, espera = 0;
  const fecha = () => { clearTimeout(espera); caixa?.remove(); caixa = null; };
  function espia(a) {
    fecha();
    const p = porUrl.get(a.getAttribute('href'));
    if (!p) return;
    caixa = document.createElement('aside');
    caixa.className = 'espiada';
    caixa.append(cria('strong', p.n), cria('small', p.s), cria('p', p.r));
    document.body.append(caixa);
    const r = a.getBoundingClientRect(), h = caixa.offsetHeight;
    caixa.style.left = Math.max(12, Math.min(r.left, document.documentElement.clientWidth - 345)) + scrollX + 'px';
    caixa.style.top = (r.bottom + h + 14 < innerHeight ? r.bottom + 8 : r.top - h - 8) + scrollY + 'px';
  }
  const nome = e => e.target.closest?.('.texto a, .ficha a, .lacos a');
  document.addEventListener('pointerover', e => { const a = nome(e); if (a && e.pointerType === 'mouse') { clearTimeout(espera); espera = setTimeout(espia, 300, a); } });
  document.addEventListener('pointerout', e => { if (nome(e)) fecha(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') fecha(); });
  document.addEventListener('click', fecha);

  function prepara() {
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
    // No computador a ficha aparece inteira.
    if (innerWidth > 820) for (const d of document.querySelectorAll('.resto')) d.open = true;
  }
  prepara();
}
