#!/usr/bin/env python3
"""Monta o site da wiki de Tëthia: lê conteudo/ e grava em docs/.

Uso: pip install markdown pyyaml && python3 montar.py
"""
import html, json, math, random, re, shutil, unicodedata
from pathlib import Path
import markdown, yaml

AQUI = Path(__file__).resolve().parent
CONTEUDO, ASSETS, SAIDA = AQUI / 'conteudo', AQUI / 'assets', AQUI / 'docs'

# categoria: (nome da seção, descrição curta)
SECOES = {
    'mundos': 'Mundo', 'eras': 'Eras', 'deuses': 'Deuses', 'entidades': 'Entidades',
    'personagens': 'Personagens', 'casas': 'Casas', 'paises': 'Países', 'continentes': 'Continentes',
    'regioes': 'Regiões de Êstratos', 'cidades': 'Cidades de Êstratos', 'lugares': 'Lugares',
    'racas': 'Raças', 'magias': 'Magias', 'conceitos': 'Conceitos',
}
# Palavras comuns demais para virar link sozinhas quando o autor não as ligou.
SEM_LINK_AUTOMATICO = {
    'Panteão', 'Santos', 'Deuses', 'Magia', 'Raças', 'Nações', 'Escolhidos', 'Imortalidade', 'Pós-vida', 'Firewood', 'Fatewill',
    'Moonlight', 'Blackblood', 'Coldgrave', 'Alabaster', 'Sunfyre', 'Midnight', 'Humanos', 'Estratianos',
    'Noon', 'Êstratos',  # Êstratos às vezes é o deus, às vezes o país
}
QUADRO = 'Relação dos deuses'


def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def ordem(t):
    return slug(t)


def ler():
    paginas = {}
    for arq in sorted(CONTEUDO.rglob('*.md')):
        t = arq.read_text(encoding='utf8')
        _, cab, corpo = t.split('---\n', 2)
        p = yaml.safe_load(cab)
        nome = unicodedata.normalize('NFC', arq.stem)
        if nome in paginas:
            raise SystemExit(f'Nome repetido: {nome}')
        p.update(nome=nome, pasta=arq.parent.name, corpo=corpo, url=slug(nome) + '.html')
        paginas[nome] = p
    urls = [p['url'] for p in paginas.values()]
    if len(set(urls)) != len(urls):
        raise SystemExit('Dois nomes geram o mesmo endereço')
    return paginas


class Montador:
    def __init__(self):
        self.p = ler()
        self.citada = {n: set() for n in self.p}
        self.faltam_imagens, self.quebrados = [], []
        nomes = [n for n in self.p if n not in SEM_LINK_AUTOMATICO]
        self.auto = re.compile(r'(?<![\w\[|])(' + '|'.join(re.escape(n) for n in sorted(self.p, key=len, reverse=True)) + r')(?![\w\]|])')
        self.nomes_auto = set(nomes)

    def link(self, alvo, texto, de):
        alvo = alvo.split('/')[-1].strip().removesuffix('.canvas')
        if alvo == QUADRO:
            return f'<a href="relacoes.html">{html.escape(texto or alvo)}</a>'
        if alvo not in self.p:
            self.quebrados.append((de, alvo))
            return html.escape(texto or alvo)
        q = self.p[alvo]
        if alvo != de:
            self.citada[alvo].add(de)
        else:
            return html.escape(texto or alvo)
        return f'<a href="{q["url"]}" data-cat="{q["categoria"]}">{html.escape(texto or alvo)}</a>'

    def wikilinks(self, t, de):
        return re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', lambda m: self.link(m[1], m[2], de), t)

    def ligar_mencoes(self, t, de):
        """Liga a primeira menção de cada página que o autor citou sem colchetes."""
        ja = {a.split('/')[-1].strip() for a in re.findall(r'\[\[([^\]|]+)', t)} | {de}

        def troca(m):
            n = m[1]
            if n in ja or n not in self.nomes_auto:
                return n
            ja.add(n)
            return f'[[{n}]]'
        partes = re.split(r'(\[\[[^\]]*\]\]|^#+ .*$)', t, flags=re.M)
        return ''.join(x if i % 2 else self.auto.sub(troca, x) for i, x in enumerate(partes))

    def corpo(self, p):
        t = re.sub(r'\A(\s*#[^\s#]+[ \t]*(?:\n|\Z))+', '', p['corpo'])

        def imagem(m):
            arq = CONTEUDO / 'imagens' / m[1]
            if arq.exists():
                return f'<img src="imagens/{html.escape(arq.name)}" alt="{html.escape(p["nome"])}" loading="lazy">'
            self.faltam_imagens.append((p['nome'], m[1]))
            return '\0'
        t = re.sub(r'!\[\[([^\]]+)\]\]', imagem, t)
        t = re.sub(r'^>?\s*\0[ \t]*$', '', t, flags=re.M)
        # No Obsidian cada quebra de linha já é um parágrafo.
        linhas, saida = t.strip().split('\n'), []
        for i, l in enumerate(linhas):
            saida.append(l)
            prox = linhas[i + 1] if i + 1 < len(linhas) else ''
            bloco = re.compile(r'\s*([-*>|#]|\d+\.\s|$)')
            if not bloco.match(l) and prox.strip():
                saida.append('')
        t = self.ligar_mencoes('\n'.join(saida), p['nome'])
        # Barras de apelido em links quebrariam tabelas, então os links viram HTML antes.
        t = self.wikilinks(t, p['nome'])
        h = markdown.markdown(t, extensions=['tables', 'sane_lists', 'toc'], extension_configs={'toc': {'slugify': lambda v, s: slug(v)}})
        return h.replace('<table>', '<div class="tabela" tabindex="0"><table>').replace('</table>', '</table></div>')

    def moldura(self, titulo, miolo, cat='', classe='', trilha='', descricao='', scripts=''):
        menu = ''.join(f'<a href="{self.url_secao(c)}" data-cat="{c}"{" aria-current=true" if c == cat else ""}>{n}</a>' for c, n in SECOES.items())
        menu += '<a href="linha-do-tempo.html">Linha do tempo</a><a href="relacoes.html">Relação dos deuses</a><a href="mapa.html">Mapa da wiki</a>'
        cab = f'{html.escape(titulo)} · Tëthia' if titulo != 'Tëthia' else 'Wiki de Tëthia'
        return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{cab}</title>
<meta name="description" content="{html.escape(descricao, quote=True)}">
<link rel="stylesheet" href="assets/base.css">
<link rel="stylesheet" href="assets/tema.css" id="tema">
<link rel="stylesheet" href="assets/wiki.css">
</head>
<body{f' class="{classe}"' if classe else ''}{f' data-cat="{cat}"' if cat else ''}>
<header class="topo"><a class="marca" href="index.html">Tëthia</a>
<form class="busca" role="search"><input type="search" id="q" placeholder="Buscar na wiki" aria-label="Buscar na wiki" autocomplete="off"><ul id="resultados" class="resultados" hidden></ul></form>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menu</button></header>
<div class="corpo">
<nav class="menu" id="menu" aria-label="Seções">{menu}</nav>
<main class="pagina">{trilha}{miolo}</main>
</div>
<footer class="rodape">Ano 13 da Primeira Era</footer>
<script src="assets/indice.js"></script>
<script src="assets/wiki.js"></script>{scripts}
</body>
</html>
'''

    def url_secao(self, c):
        so = [p for p in self.p.values() if p['categoria'] == c]
        return so[0]['url'] if len(so) == 1 else f'secao-{c}.html'

    def trilha(self, cat, nome=None):
        t = '<p class="trilha"><a href="index.html">Tëthia</a>'
        if nome and self.url_secao(cat).startswith('secao'):
            t += f' <span>/</span> <a href="{self.url_secao(cat)}">{SECOES[cat]}</a>'
        return t + '</p>'

    def resumo(self, h, n=150):
        m = re.search(r'<(p|li)>(.*?)</\1>', h, re.S)
        t = html.unescape(re.sub(r'<[^>]+>', '', m[2] if m else '')).strip()
        t = re.sub(r'\s+', ' ', t)
        return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'

    def grava(self, nome, t):
        (SAIDA / nome).write_text(t, encoding='utf8')

    def montar(self):
        shutil.rmtree(SAIDA, ignore_errors=True)
        SAIDA.mkdir()
        shutil.copytree(ASSETS, SAIDA / 'assets')
        if (CONTEUDO / 'imagens').is_dir():
            shutil.copytree(CONTEUDO / 'imagens', SAIDA / 'imagens')
        (SAIDA / '.nojekyll').touch()
        # Primeira passada: corpo e fichas, para conhecer todas as citações.
        for p in self.p.values():
            p['html'] = self.corpo(p)
            p['ficha_html'] = ''
            if p.get('ficha'):
                dl = ''.join(f'<dt>{html.escape(k)}</dt><dd>{self.wikilinks(str(v), p["nome"])}</dd>' for k, v in p['ficha'].items())
                p['ficha_html'] = f'<aside class="ficha" aria-label="Ficha"><p class="ficha-titulo">{html.escape(p["nome"])}</p><dl>{dl}</dl></aside>'
            p['resumo'] = self.resumo(p['html'])
        for p in self.p.values():
            cit = sorted(self.citada[p['nome']], key=ordem)
            citada = ''
            if cit:
                citada = '<section class="citada"><h2>Citada em</h2><ul>' + ''.join(f'<li><a href="{self.p[c]["url"]}" data-cat="{self.p[c]["categoria"]}">{html.escape(c)}</a></li>' for c in cit) + '</ul></section>'
            aviso = '<p class="aviso">Esta página reúne o que outras páginas da wiki contam. O texto próprio dela ainda não foi escrito.</p>' if p['origem'] == 'montada' else ''
            miolo = f'<h1>{html.escape(p["nome"])}</h1>{p["ficha_html"]}<div class="texto">{p["html"]}</div>{aviso}{citada}'
            self.grava(p['url'], self.moldura(p['nome'], miolo, p['categoria'], trilha=self.trilha(p['categoria'], p['nome']), descricao=p['resumo']))
        for c, nome in SECOES.items():
            if not self.url_secao(c).startswith('secao'):
                continue
            grupos = {}
            for p in sorted((p for p in self.p.values() if p['categoria'] == c), key=lambda p: ordem(p['nome'])):
                grupos.setdefault(p['pasta'], []).append(p)
            miolo = f'<h1>{nome}</h1>'
            for g in sorted(grupos, key=lambda g: (g.startswith('Outros'), ordem(g))):
                if len(grupos) > 1:
                    miolo += f'<h2>{html.escape(g.replace("Personagens de ", ""))}</h2>'
                miolo += '<ul class="indice">' + ''.join(f'<li><a data-cat="{c}" href="{p["url"]}">{html.escape(p["nome"])}</a><p>{html.escape(p["resumo"])}</p></li>' for p in grupos[g]) + '</ul>'
            self.grava(f'secao-{c}.html', self.moldura(nome, miolo, c, trilha=self.trilha(c), descricao=f'{nome} de Tëthia'))
        self.capa()
        self.relacoes()
        self.mapa()
        indice = [{'n': p['nome'], 'u': p['url'], 'c': p['categoria'], 's': SECOES[p['categoria']], 'a': p.get('aliases', []),
                   't': re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p['html']))).strip()} for p in self.p.values()]
        (SAIDA / 'assets' / 'indice.js').write_text('const INDICE=' + json.dumps(indice, ensure_ascii=False).replace('</', '<\\/') + ';\n', encoding='utf8')
        print(f'{len(self.p)} páginas. {sum(map(len, self.citada.values()))} ligações.')
        for t, l in (('Links sem página', self.quebrados), ('Imagens que faltam em conteudo/imagens', self.faltam_imagens)):
            if l:
                print(f'{t}: ' + '; '.join(f'{a} -> {b}' for a, b in l))

    def capa(self):
        t = self.p['Tëthia']
        cont = {c: sum(p['categoria'] == c for p in self.p.values()) for c in SECOES}
        abre = re.search(r'<p>(.*?)</p>', t['html'], re.S)[1]
        sec = ''.join(f'<a class="secao" href="{self.url_secao(c)}" data-cat="{c}"><h2>{n}</h2><p>{cont[c]} páginas</p></a>' for c, n in SECOES.items() if cont[c] > 1)
        sec += '<a class="secao" href="linha-do-tempo.html" data-cat="eras"><h2>Linha do tempo</h2><p>Da descida dos deuses ao ano 13</p></a>'
        sec += '<a class="secao" href="relacoes.html" data-cat="deuses"><h2>Relação dos deuses</h2><p>Família, alianças e mortes</p></a>'
        sec += '<a class="secao" href="mapa.html" data-cat="mundos"><h2>Mapa da wiki</h2><p>Tudo o que se liga a tudo</p></a>'
        self.grava('index.html', self.moldura('Tëthia', f'<section class="abertura"><h1>Tëthia</h1><p>{abre}</p></section><section class="secoes">{sec}</section>', classe='capa', descricao=t['resumo']))

    def grafo(self, nos, arestas, rotulo, larg, alt, r=7):
        """nos: {id: (x, y, nome, categoria, url)}; arestas: [(a, b, texto)]"""
        s = f'<div class="grafo" tabindex="0"><svg viewBox="0 0 {larg:.0f} {alt:.0f}" width="{larg:.0f}" height="{alt:.0f}" role="img" aria-label="{rotulo}"><g class="arestas">'
        for a, b, _ in arestas:
            s += f'<line data-a="{a}" data-b="{b}" x1="{nos[a][0]:.0f}" y1="{nos[a][1]:.0f}" x2="{nos[b][0]:.0f}" y2="{nos[b][1]:.0f}"/>'
        s += '</g><g class="nos">'
        for i, (x, y, n, c, u) in nos.items():
            s += f'<a href="{u}" data-id="{i}" data-cat="{c}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}"/><text x="{x:.0f}" y="{y - r - 5:.0f}">{html.escape(n)}</text></a>'
        return s + '</g></svg></div>'

    def relacoes(self):
        q = json.loads((CONTEUDO / f'Conceitos/{QUADRO}.canvas').read_text(encoding='utf8'))
        por = {slug(n): n for n in self.p} | {'lolla': 'Dollores Schiëlla'}
        nos = {}
        mx, my = min(n['x'] for n in q['nodes']), min(n['y'] for n in q['nodes'])
        for n in q['nodes']:
            p = self.p[por[slug(n['text'])]]
            nos[n['id']] = ((n['x'] - mx) * .55 + 70, (n['y'] - my) * .55 + 40, p['nome'], p['categoria'], p['url'])
        ar = [(e['fromNode'], e['toNode'], e['label']) for e in q['edges']]
        larg, alt = max(v[0] for v in nos.values()) + 90, max(v[1] for v in nos.values()) + 40
        lista = ''
        for i in sorted(nos, key=lambda i: ordem(nos[i][2])):
            meus = [(t, nos[b]) for a, b, t in ar if a == i]
            if meus:
                a = nos[i]
                lista += f'<li><a href="{a[4]}" data-cat="{a[3]}">{html.escape(a[2])}</a><ul>' + ''.join(f'<li>{html.escape(t.lower())}: <a href="{b[4]}" data-cat="{b[3]}">{html.escape(b[2])}</a></li>' for t, b in meus) + '</ul></li>'
        miolo = f'<h1>{QUADRO}</h1><p>Toque em um nome para abrir a página. No computador, passe o mouse para destacar as ligações.</p>{self.grafo(nos, ar, "Quadro de relações entre os deuses", larg, alt)}<h2>Uma a uma</h2><p>Cada linha diz o que o primeiro nome é ou fez em relação ao segundo.</p><ul class="relacoes">{lista}</ul>'
        self.grava('relacoes.html', self.moldura(QUADRO, miolo, 'deuses', trilha=self.trilha('deuses'), descricao='Família, alianças, rivalidades e mortes entre os deuses de Tëthia'))

    def mapa(self):
        ids = sorted(self.p, key=ordem)
        k = {n: i for i, n in enumerate(ids)}
        ar = sorted({tuple(sorted((k[a], k[b]))) for b, cs in self.citada.items() for a in cs})
        rnd = random.Random(13)
        pos = [[rnd.uniform(0, 1), rnd.uniform(0, 1)] for _ in ids]
        kk, temp = .82 / math.sqrt(len(ids)), .1
        for _ in range(350):
            d = [[0, 0] for _ in ids]
            for i in range(len(ids)):
                for j in range(i):
                    dx, dy = pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]
                    q = dx * dx + dy * dy + 1e-9
                    f = kk * kk / q
                    d[i][0] += dx * f; d[i][1] += dy * f; d[j][0] -= dx * f; d[j][1] -= dy * f
            for a, b in ar:
                dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
                f = math.hypot(dx, dy) / kk * .35
                d[a][0] -= dx * f; d[a][1] -= dy * f; d[b][0] += dx * f; d[b][1] += dy * f
            for i, (dx, dy) in enumerate(d):
                dx -= (pos[i][0] - .5) * .9; dy -= (pos[i][1] - .5) * .9
                m = math.hypot(dx, dy) + 1e-9
                pos[i][0] += dx / m * min(m, temp); pos[i][1] += dy / m * min(m, temp)
            temp = max(temp * .985, .001)
        L, A = 1700, 1500
        xs, ys = [p[0] for p in pos], [p[1] for p in pos]
        nos = {i: ((pos[i][0] - min(xs)) / (max(xs) - min(xs)) * (L - 200) + 100, (pos[i][1] - min(ys)) / (max(ys) - min(ys)) * (A - 80) + 50, n, self.p[n]['categoria'], self.p[n]['url']) for i, n in enumerate(ids)}
        self.grava('mapa.html', self.moldura('Mapa da wiki', f'<h1>Mapa da wiki</h1><p>Cada ponto é uma página, e cada linha, uma citação. Arraste para explorar e toque em um nome para abrir.</p>{self.grafo(nos, [(a, b, "") for a, b in ar], "Mapa das ligações entre as páginas", L, A, 6)}', 'mundos', trilha=self.trilha('mundos'), descricao='Todas as páginas da wiki e suas ligações'))


if __name__ == '__main__':
    Montador().montar()
