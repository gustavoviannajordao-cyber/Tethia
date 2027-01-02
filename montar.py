#!/usr/bin/env python3
"""Monta o site da wiki de Tëthia: lê conteudo/ e grava em docs/.

Uso: pip install markdown pyyaml && python3 montar.py
"""
import html, json, re, shutil, unicodedata
from pathlib import Path
import markdown, yaml
import apresentacao as A

AQUI = Path(__file__).resolve().parent
CONTEUDO, ASSETS, SAIDA = AQUI / 'conteudo', AQUI / 'assets', AQUI / 'docs'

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
        onde = arq.relative_to(AQUI)
        try:
            vazio, cab, corpo = t.split('---\n', 2)
            p = yaml.safe_load(cab)
        except (ValueError, yaml.YAMLError) as e:
            raise SystemExit(f'{onde}: o cabeçalho entre --- falta ou tem erro ({e})')
        if vazio.strip() or not isinstance(p, dict):
            raise SystemExit(f'{onde}: o arquivo precisa começar com o cabeçalho entre ---')
        if p.get('categoria') not in A.TIPO:
            raise SystemExit(f'{onde}: categoria "{p.get("categoria")}" não existe. Use uma destas: {", ".join(A.TIPO)}')
        if p.get('origem') not in ('autor', 'montada'):
            raise SystemExit(f'{onde}: origem deve ser "autor" ou "montada"')
        if not isinstance(p.get('ficha') or {}, dict):
            raise SystemExit(f'{onde}: a ficha precisa ter linhas no formato "Campo: valor"')
        ap = p.get('aliases') or []
        p['aliases'] = [str(x) for x in (ap if isinstance(ap, list) else [ap])]
        p['ficha'] = p.get('ficha') or {}
        nome = unicodedata.normalize('NFC', arq.stem)
        if nome in paginas:
            raise SystemExit(f'Nome repetido: {nome}')
        p.update(nome=nome, pasta=arq.parent.name, corpo=corpo, url=slug(nome) + '.html')
        paginas[nome] = p
    urls = [p['url'] for p in paginas.values()]
    if len(set(urls)) != len(urls):
        raise SystemExit('Dois nomes geram o mesmo endereço')
    for n in ('Tëthia', 'Panteão Luminoso', 'Panteão Temido', 'Linha do Tempo'):
        if n not in paginas:
            raise SystemExit(f'Falta a página "{n}", que os capítulos usam')
    return paginas


class Montador:
    def __init__(self):
        self.p = ler()
        self.citada = {n: set() for n in self.p}
        self.faltam_imagens, self.quebrados, self.arquivos = [], [], {}
        self.historia = [n for n in A.HISTORIA if n in self.p]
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
            arq = CONTEUDO / 'imagens' / m[1].split('|')[0].strip()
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

    def moldura(self, titulo, miolo, cap='', vista='mundo', classe='', descricao='', quadro=''):
        """A página inteira: cabeçalho, abertura ilustrada e a folha de pergaminho."""
        menu = ''.join(f'<a href="secao-{c}.html"{" aria-current=true" if c == cap else ""}>{n}</a>' for c, n in A.CAPITULOS.items())
        cab = f'{html.escape(titulo)} · Tëthia' if titulo != 'Tëthia' else 'Tëthia, a wiki'
        return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{cab}</title>
<meta name="description" content="{html.escape(descricao, quote=True)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,700;1,400&family=Almendra:wght@700&display=swap">
<link rel="stylesheet" href="assets/livro.css">
<noscript><style>.busca {{ display: none; }}</style></noscript>
</head>
<body>
<a class="pula" href="#texto">Ir para o texto</a>
<header class="topo"><a class="marca" href="index.html">Tëthia</a><nav aria-label="Capítulos">{menu}</nav>
<form class="busca" role="search"><input type="search" id="q" placeholder="Buscar na wiki" aria-label="Buscar na wiki" autocomplete="off"><ul id="resultados" class="resultados" hidden></ul></form></header>
<div id="tela" class="{classe}">
<div class="abertura"><img src="assets/vistas/{vista}.webp" alt="" style="object-position:50% {A.ALTURA[vista]}%"></div>
<main class="folha" id="texto">{miolo}<figure class="legenda"><img src="assets/vistas/{vista}-p.webp" alt="" loading="lazy"><figcaption>{html.escape(A.LEGENDA[vista])}</figcaption></figure></main>{quadro}
</div>
<footer class="rodape">Ano 13 da Primeira Era</footer>
<script src="assets/indice.js"></script>
<script src="assets/wiki.js"></script>
</body>
</html>
'''

    def resumo(self, h, n=150):
        m = re.search(r'<(p|li)>(.*?)</\1>', h, re.S)
        t = html.unescape(re.sub(r'<[^>]+>', '', m[2] if m else '')).strip()
        t = re.sub(r'\s+', ' ', t)
        return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'

    def grava(self, nome, t):
        self.arquivos[nome] = t  # vai para o disco só quando tudo deu certo

    # Apresentação: o que cada página mostra além do texto.

    def vista(self, n, fundo=0):
        """A ilustração da página: a dela, ou a da região, do país ou da pasta."""
        if n in A.VISTA:
            return A.VISTA[n]
        p = self.p[n]
        f = p.get('ficha') or {}
        for c in ('Região', 'País', 'Casa', 'Governa', 'Senhor da cidade'):
            for a in re.findall(r'\[\[([^\]|]+)', str(f.get(c, ''))):
                a = a.split('/')[-1]
                if fundo < 3 and a in self.p and a != n:
                    v = self.vista(a, fundo + 1)
                    if v != 'mundo':
                        return v
        return A.VISTA_DA_PASTA.get(p['pasta'], 'mundo')

    def capitulo(self, p):
        return A.CAPITULO_DA_PAGINA.get(p['nome']) or A.CAPITULO_DA_CATEGORIA[p['categoria']]

    def grupo(self, p):
        """Em que lista a página aparece dentro do capítulo."""
        n, c, cap = p['nome'], p['categoria'], self.capitulo(p)
        if n in A.GRUPO_DA_PAGINA:
            return A.GRUPO_DA_PAGINA[n]
        if c == 'cidades':
            m = re.match(r'\[\[([^\]|]+)', str(p['ficha'].get('Região', '')))
            reg = m[1] if m else p['ficha'].get('Região')
            return f'Cidades e feudos de {reg}' if reg else 'Cidades e feudos sem região informada'
        if c == 'personagens':
            return 'Personagens de ' + p['pasta'].split(' de ')[1] if ' de ' in p['pasta'] else 'Outros personagens'
        if c == 'conceitos':
            return {'deuses': 'Panteões e fé', 'gente': 'Ordens e grupos'}.get(cap, 'Relíquias e saberes')
        return A.GRUPO.get(c, 'Deuses')

    def tempo(self, n):
        return 'antes do pacto' if n in A.ANTES else 'depois do pacto' if n in A.DEPOIS else 'antes e depois do pacto' if n in A.AMBOS else ''

    def simbolo(self, n):
        d = A.SIMBOLO.get(slug(n))
        return f'<svg class="simbolo" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="40"/><circle class="aro" cx="42" cy="42" r="35.5"/><g transform="translate(13.5,13.5) scale(.89)">{d}</g></svg>' if d else ''

    def a(self, n, texto=None):
        return f'<a href="{self.p[n]["url"]}">{html.escape(texto or n)}</a>'

    def ficha(self, p):
        """O bloco lateral. No celular, o que passa de quatro linhas fica recolhido."""
        n, f, simbolo = p['nome'], list((p.get('ficha') or {}).items()), self.simbolo(p['nome'])
        if p.get('retrato'):
            arq = CONTEUDO / 'imagens' / str(p['retrato'])
            if arq.exists():
                simbolo = f'<img class="retrato" src="imagens/{html.escape(arq.name)}" alt="Retrato de {html.escape(n)}">'
            else:
                self.faltam_imagens.append((n, p['retrato']))
        if not f and not simbolo:
            return ''
        if p['categoria'] in ('deuses', 'entidades'):
            f.sort(key=lambda x: A.ORDEM_DA_FICHA.index(x[0]) if x[0] in A.ORDEM_DA_FICHA else 9)
        corte = 4 if len(f) > 5 else len(f)
        linhas = [f'<div><dt>{html.escape(k)}</dt><dd>{self.wikilinks(str(v), n)}</dd></div>' for k, v in f]
        resto = f'<details class="resto"><summary>Ver a ficha inteira</summary><dl>{"".join(linhas[corte:])}</dl></details>' if linhas[corte:] else ''
        return f'<aside class="ficha" aria-label="Ficha">{simbolo}<p class="ficha-nome">{html.escape(n)}</p><dl>{"".join(linhas[:corte])}</dl>{resto}</aside>'

    def lacos(self):
        """Os laços do quadro dos deuses, por página: {nome: [(de, verbo, para)]}"""
        q = json.loads((CONTEUDO / f'Conceitos/{QUADRO}.canvas').read_text(encoding='utf8'))
        por = {slug(n): n for n in self.p} | {'lolla': 'Dollores Schiëlla', 'rebecca': 'Rebecca Midnight'}
        for n in q['nodes']:
            if slug(n['text']) not in por:
                raise SystemExit(f'Quadro {QUADRO}: "{n["text"]}" não tem página')
        nos = {n['id']: por[slug(n['text'])] for n in q['nodes']}
        todos = []
        for e in q['edges']:
            a, b, v = nos[e['fromNode']], nos[e['toNode']], e['label'].lower()
            if v not in A.VERBO:
                raise SystemExit(f'Quadro {QUADRO}: falta o laço "{v}" em VERBO, no apresentacao.py')
            todos.append((a, A.LACO_EXPLICADO.get((a, b, v), A.VERBO[v]), b))
        r = {}
        for n in {x for e in todos for x in (e[0], e[2])}:
            meus = {e[2] for e in todos if e[0] == n}
            r[n] = [e for e in todos if e[0] == n or e[2] == n and e[0] not in meus]
        return r

    def citacoes(self, n):
        """As frases em que os outros textos falam desta página: [(página, frase ou '')]"""
        limpo = lambda h: re.sub(r' ([,.;:])', r'\1', re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h)))).strip()
        solta = re.compile(r'(O clone dela|Para isso|Que,|Sendo|Do qual|Os dois|Com ela|Onde)\b|Que,')
        r = []
        for x in self.citada[n] - {'Linha do Tempo'}:
            f = ''
            for bl in re.findall(r'<(?:p|li)>(.*?)</(?:p|li)>', self.p[x]['html'], re.S):
                m = re.search(r'<a [^>]*href="' + re.escape(self.p[n]['url']) + r'"[^>]*>(.*?)</a>', bl, re.S)
                if m:
                    t = limpo(bl.replace(m[0], '\1' + limpo(m[1]) + '\2', 1))
                    f = next(z for z in re.split(r'(?<=[.!?])\s+(?=\x01?[A-ZÁÉÊÍÓÚÂÔ])', t) if '\1' in z)
                    break
            puro = f.replace('\1', '').replace('\2', '')
            if f.endswith(':') or len(puro.split()) < 4 or puro.startswith('Sophie Hëllia: ') or solta.match(puro):
                f = ''  # não se sustenta sozinha
            r.append((x, html.escape(f).replace('\1', '<b>').replace('\2', '</b>')))
        return sorted(r, key=lambda z: (not z[1], -len(self.p[z[0]]['corpo']), ordem(z[0])))

    def lista(self, nomes):
        return '<ul class="lista">' + ''.join(f'<li><a href="{self.p[n]["url"]}"><strong>{html.escape(n)}</strong><span>{html.escape(self.p[n]["resumo"])}</span></a></li>' for n in nomes) + '</ul>'

    def quadros(self, itens, classe=''):
        """itens: [(endereço, vista, nome)]"""
        return f'<div class="quadros {classe}">' + ''.join(f'<a href="{u}"><img src="assets/vistas/{v}-p.webp" alt="" loading="lazy"><strong>{html.escape(n)}</strong></a>' for u, v, n in itens) + '</div>'

    def medalhas(self, nomes):
        dom = lambda n: html.escape(str((self.p[n].get('ficha') or {}).get('Domínio', '')))
        return '<div class="medalhas">' + ''.join(f'<a href="{self.p[n]["url"]}">{self.simbolo(n)}<strong>{html.escape(n)}</strong><span>{dom(n)}</span></a>' for n in nomes) + '</div>'

    def ganchos(self, nomes):
        return '<div class="ganchos">' + ''.join(f'<a href="{self.p[n]["url"]}"><img src="assets/vistas/{self.vista(n)}-p.webp" alt="" loading="lazy"><div><strong>{html.escape(n)}</strong><span>{html.escape(self.p[n]["resumo"])}</span></div></a>' for n in nomes) + '</div>'

    def pagina(self, p, lacos):
        n, cap, tempo = p['nome'], self.capitulo(p), self.tempo(p['nome'])
        ficha = self.ficha(p)
        h = f'<p class="trilha"><a href="secao-{cap}.html">{A.CAPITULOS[cap]}</a></p><h1>{html.escape(n)}</h1><p class="tipo">{"Grupo" if n == "10 Magos Santos" else A.TIPO[p["categoria"]]}{", " + tempo if tempo else ""}</p>'
        h += f'<div class="{"duas" if ficha else "uma"}"><div class="coluna"><div class="texto">{p["html"]}</div>'
        if p['origem'] == 'montada':
            h += '<p class="aviso">Reunido a partir de outros textos da wiki. O texto próprio ainda não foi escrito.</p>'
        cidades = [x for x in self.p if self.p[x]['categoria'] == 'cidades' and re.search(r'\[\[' + re.escape(n) + r'[\]|]', str(self.p[x]['ficha'].get('Região')))]
        if cidades:
            h += '<h2>Cidades e feudos</h2>' + self.lista(sorted(cidades, key=ordem))
        if n in lacos:
            h += '<h2>Laços</h2><ul class="lacos">' + ''.join(f'<li>{v} {self.a(b)}</li>' if a == n else f'<li>{self.a(a)} {v if v.startswith(("criou", "matou")) else "é " + v} {html.escape(n)}</li>' for a, v, b in lacos[n]) + '</ul>'
        cit = self.citacoes(n)
        ditas, secas = [c for c in cit if c[1]], [c for c in cit if not c[1]]
        if ditas:
            li = [f'<li>{self.a(x)}<p>{f}</p></li>' for x, f in ditas]
            h += '<h2>O que os outros textos dizem</h2><ul class="ditos">' + ''.join(li[:3]) + '</ul>'
            if li[3:]:
                h += f'<details><summary>Mais {len(li) - 3}</summary><ul class="ditos">{"".join(li[3:])}</ul></details>'
        if secas:
            h += f'<p>{"Citado também em" if ditas else "Citado em"} {", ".join(self.a(x) for x, _ in secas)}.</p>'
        if n in self.historia:
            i = self.historia.index(n)
            viz = [(r, c, self.historia[k]) for r, c, k in (('Anterior', 'ant', i - 1), ('Próximo', 'prox', i + 1)) if 0 <= k < len(self.historia)]
            h += '<nav class="passo" aria-label="A história em ordem">' + ''.join(f'<a class="{c}" href="{self.p[x]["url"]}"><small>{r}</small>{html.escape(x)}</a>' for r, c, x in viz) + '</nav>'
        h += f'</div>{ficha}</div>'
        self.grava(p['url'], self.moldura(n, h, cap, self.vista(n), descricao=p['resumo']))

    def secao(self, cap):
        nome = A.CAPITULOS[cap]
        aqui = sorted((p for p in self.p.values() if self.capitulo(p) == cap), key=lambda p: ordem(p['nome']))
        h = f'<h1>{nome}</h1>'
        if cap == 'deuses':
            do = lambda t: [p['nome'] for p in aqui if p['categoria'] == 'deuses' and t in str(p['ficha'].get('Panteão') or '-')]
            h += f'<h2>{self.a("Panteão Luminoso")}</h2>{self.medalhas(do("Luminoso"))}<h2>{self.a("Panteão Temido")}</h2>{self.medalhas(do("Temido") + [p["nome"] for p in aqui if p["categoria"] == "entidades"])}'
            if do('-'):
                h += f'<h2>Sem panteão informado</h2>{self.medalhas(do("-"))}'
            h += '<p class="aviso">Os símbolos são provisórios.</p>'
            h += f'<h2>Panteões e fé</h2>{self.lista(p["nome"] for p in aqui if p["categoria"] not in ("deuses", "entidades"))}<p><a href="relacoes.html">Ver o quadro de relações dos deuses</a></p>'
        elif cap == 'historia':
            h += f'<p>Do tempo dos deuses até o ano 13 da Primeira Era. Para ver só as datas, abra a {self.a("Linha do Tempo", "linha do tempo")}.</p>{self.ganchos(self.historia)}'
            fora = [p['nome'] for p in aqui if p['nome'] not in self.historia + ['Linha do Tempo']]
            h += f'<h2>Outras páginas</h2>{self.lista(fora)}' if fora else ''
        else:
            grupos = {}
            for p in aqui:
                grupos.setdefault(self.grupo(p), []).append(p['nome'])
            pos = lambda g: (A.ORDEM_DOS_GRUPOS.index(g) if g in A.ORDEM_DOS_GRUPOS else 99, g.startswith('Outros'), ordem(g))
            for g in sorted(grupos, key=pos):
                ns = grupos[g]
                if g == 'Países' or g.startswith('Regiões'):
                    h += f'<h2>{g}</h2>' + self.quadros([(self.p[n]['url'], self.vista(n), n) for n in ns])
                elif cap == 'magia':
                    h += f'<h2>{g}</h2>{self.lista(ns)}'
                else:
                    vs = [self.vista(n) for n in ns]
                    h += f'<details class="grupo"><summary><img src="assets/vistas/{A.VISTA_DO_GRUPO.get(g) or max(sorted(set(vs)), key=vs.count)}-p.webp" alt=""><span>{html.escape(g)}</span><small>{len(ns)}</small></summary>{self.lista(ns)}</details>'
        self.grava(f'secao-{cap}.html', self.moldura(nome, h, cap, A.VISTA_DO_CAPITULO[cap], descricao=f'{nome} de Tëthia'))

    def montar(self):
        # Primeira passada: corpo e fichas, para conhecer todas as citações.
        for p in self.p.values():
            p['html'] = self.corpo(p)
            if any(n == p['nome'] for n, _ in self.faltam_imagens):  # legenda sem a figura
                p['html'] = re.sub(r'<p>Figura:.*?</p>', '', p['html'], flags=re.S)
            self.ficha(p)
            p['resumo'] = A.RESUMO.get(p['nome']) or self.resumo(p['html'])
        lacos = self.lacos()
        for p in self.p.values():
            self.pagina(p, lacos)
        for c in A.CAPITULOS:
            self.secao(c)
        self.capa()
        self.relacoes()
        indice = [{'n': p['nome'], 'u': p['url'], 's': A.TIPO[p['categoria']], 'a': p.get('aliases', []), 'r': p['resumo'],
                   't': re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p['html']))).strip()} for p in self.p.values()]
        shutil.rmtree(SAIDA, ignore_errors=True)
        SAIDA.mkdir()
        shutil.copytree(ASSETS, SAIDA / 'assets')
        if (CONTEUDO / 'imagens').is_dir():
            shutil.copytree(CONTEUDO / 'imagens', SAIDA / 'imagens')
        (SAIDA / '.nojekyll').touch()
        for nome, pagina in self.arquivos.items():
            (SAIDA / nome).write_text(pagina, encoding='utf8')
        (SAIDA / 'assets' / 'indice.js').write_text('const INDICE=' + json.dumps(indice, ensure_ascii=False).replace('</', '<\\/') + ';\n', encoding='utf8')
        print(f'{len(self.p)} páginas. {sum(map(len, self.citada.values()))} ligações.')
        sobra = [n for n in [*A.ANTES, *A.DEPOIS, *A.AMBOS, *A.RESUMO, *A.VISTA, *A.CAPITULO_DA_PAGINA, *A.HISTORIA, *A.COMECO] if n not in self.p]
        for t, l in (('Links sem página', self.quebrados), ('Imagens que faltam em conteudo/imagens', self.faltam_imagens), ('Nomes em apresentacao.py sem página', [('apresentacao.py', n) for n in sobra])):
            if l:
                print(f'{t}: ' + '; '.join(f'{a} -> {b}' for a, b in l))

    def capa(self):
        t = self.p['Tëthia']
        reinos = sorted((n for n in self.p if self.p[n]['categoria'] == 'paises'), key=ordem)
        h = f'<h1>Tëthia</h1><p class="tipo">Mundo de RPG de mesa</p><div class="texto">{t["html"]}</div><h2>Por onde começar</h2>{self.ganchos(n for n in A.COMECO if n in self.p)}'
        h += '<h2>Capítulos</h2>' + self.quadros([(f'secao-{c}.html', A.VISTA_DO_CAPITULO[c], n) for c, n in A.CAPITULOS.items()], 'cinco')
        h += '<h2>Reinos</h2>' + self.quadros([(self.p[n]['url'], self.vista(n), n) for n in reinos])
        self.grava('index.html', self.moldura('Tëthia', h, '', 'mundo', classe='capa', descricao=t['resumo']))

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
        por = {slug(n): n for n in self.p} | {'lolla': 'Dollores Schiëlla', 'rebecca': 'Rebecca Midnight'}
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
                lista += f'<li><a href="{a[4]}" data-cat="{a[3]}">{html.escape(a[2])}</a><ul>' + ''.join(f'<li>{html.escape(A.LACO_EXPLICADO.get((a[2], b[2], t.lower()), t.lower()))}: <a href="{b[4]}" data-cat="{b[3]}">{html.escape(b[2])}</a></li>' for t, b in meus) + '</ul></li>'
        miolo = f'<h1>{QUADRO}</h1><p>Toque em um nome para abrir a página. No computador, passe o mouse para destacar as ligações.</p>{self.grafo(nos, ar, "Quadro de relações entre os deuses", larg, alt)}<h2>Uma a uma</h2><p>Cada linha diz o que o primeiro nome é ou fez em relação ao segundo.</p><ul class="relacoes">{lista}</ul>'
        miolo = f'<p class="trilha"><a href="secao-deuses.html">Deuses</a></p>' + miolo
        self.grava('relacoes.html', self.moldura(QUADRO, miolo, 'deuses', 'ceus', descricao='Família, alianças, rivalidades e mortes entre os deuses de Tëthia'))


if __name__ == '__main__':
    Montador().montar()
