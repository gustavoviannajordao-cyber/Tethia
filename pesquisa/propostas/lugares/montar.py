"""Monta o protótipo: python3 montar.py [saida.html]. Usa os textos de conteudo/."""
import sys, re, json, html
from pathlib import Path
AQUI = Path(__file__).resolve().parent; RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ)); import montar as W
M = W.Montador(); P = M.p; s = W.slug
for p in P.values(): p['html'] = M.corpo(p)
# Tempo conferido página a página. Quem não está aqui não ganha rótulo: o texto não diz.
ANTES = 'Dorika,Elandra,Elpízio,Fellos,Horphos,Schiëlla,Sekmeth,Thalorian,Tëchnos,Zöh,Ágrios,Êstratos,Era Mitológica,Rowan Fatewill,Elariel,Santos,Panteão Luminoso,Panteão Temido'.split(',')
DEPOIS = 'Escolhidos,Disputa pela coroa de Blestemyr,Guerra Civil de Wynnia,Primeira Era,Ritual da volta de Hëllia,Profeta Sekmeth,Sophie Hëllia,Feyla Hëllia,Jeremias,Ryland,10 Magos Santos,Alexander Blackblood,Dener Coldgrave,Edward Alabaster,Jackov Blackblood,Jade Moonlight,Melissa Coldgrave,Nathaliya Moonlight,Sebastian Icepearl,Vidal Jadespell,Vladmir Blackblood,William Paleriver,Casselia'.split(',')
AMBOS = 'Sunfyre,Magia,Demônios,Pathys,Hëllia,Makravios,Continente Negro,Pacto Celestial,Casselious,Richard Fatewill,Robert Fatewill,Margareth Fatewill,Rosemary Fatewill,Kevyn Sunfyre,Rosalind Willpriet,Oswin Woodbine,Cassandra Hawkeye,Dollores Schiëlla,Nicholas Wintersbane,Tayland Lee,William Spring,Protetores das Terras de Êstratos,Foundrock,Grão-Ducado dos Fatewill,Domínio dos Firewoods,Ignosi,Terras de Êstratos,Wynnia,Alkahira,Kyrarchia,Paradai,Gapísia,Blestemyr,Blackblood,Fatewill,Alvorhant Keep,Floresta do Fim,Tëthia,Deuses,Nações,Relíquia Divina,Espada dourada ÊstratosFatewill,Vampiros'.split(',')
for n in ANTES + DEPOIS + AMBOS: assert n in P, n
def lado(p): n = p['nome']; return 'antes' if n in ANTES else 'depois' if n in DEPOIS else 'ambos' if n in AMBOS else 'sem'
Q = {'antes': 'Antes do pacto', 'depois': 'Depois do pacto', 'ambos': 'Antes e depois do pacto', 'sem': ''}
CRONICA = ['Era Mitológica', 'Êstratos', 'Zöh', 'Pacto Celestial', 'Primeira Era', 'Pathys', 'Hëllia']
TRAMA = ['Paradai', 'Alkahira', 'Kyrarchia', 'Blackblood', 'Sunfyre', 'Kevyn Sunfyre', 'William Paleriver', 'Dollores Schiëlla']
PASSOS = ['Ritual da volta de Hëllia']
FECHO = ['Feudo dos Willpriet', 'Jackpot', 'Melodessa', 'Sparkridge', 'Alice Firewood', 'Berrin Willpriet', 'Cedric Elpyr', 'Richard Fatewill', 'Robert Fatewill', 'Rosalind Willpriet']
# Glosas em que a primeira frase não bastava. Só dizem o que está em conteudo/.
G = {
'Alquimia': 'Tem como deus Elpízio. Em Ignosi, Melodessa e Eireneia a praticam de formas diferentes.',
'Anjos': 'Os anjos conhecidos são as duas filhas de Hëllia: Feyla e Sophie.',
'Humanos': 'Não têm um único criador. Três deuses deram origem a eles: Êstratos, Schiëlla e Fellos.',
'Imortalidade': 'Pode ser de três tipos: a dos deuses, a dos elfos e a dos filhos de Tëchnos.',
'Zöh': 'Deusa da vida, filha de Thalorian e Elandra e esposa de Êstratos. Foi levada do mundo com o pacto.',
'Pacto Celestial': 'O acordo que encerrou a Era Mitológica e levou embora quase todos os deuses. No lugar deles ficaram os Escolhidos.',
'Foundrock': 'Cidade de Ignosi, fundada por Êstratos e Zöh. Depois do pacto, foi herdada por Richard Fatewill.',
'William Paleriver': 'Nobre de Wynnia que fingia ser aliado do país. Na verdade, servia a Hëllia.',
'Elpízio': 'Deus da esperança e da alquimia, filho de Êstratos e Zöh. Foi morto por Sekmeth e Dorika 10 anos antes do pacto.',
'Dorika': 'Deus do Panteão Temido e criador dos Uruks. Foi morto por Êstratos 10 anos antes do pacto.',
'Blackblood': 'Casa nobre de Wynnia que traiu o país e servia a Hëllia. Vladmir foi o único sobrevivente.',
'Dollores Schiëlla': 'Lolla, semideusa, filha de Schiëlla e Casselious. Hoje está presa em Blestemyr.',
'Wynnia': 'Ilha ao lado das Terras de Êstratos, ligada à deusa da magia, Schiëlla. Com o pacto, ela deixou como Escolhidos os 10 Magos Santos.',
'Terras de Êstratos': 'Nação no extremo norte de Orthos. Os quatro protetores disputam quem é o herdeiro de Êstratos.',
'Alkahira': 'Foi a terra de Elpízio, até ser tomada por Dorika e Sekmeth. Hoje é governada pela Profeta Sekmeth.',
'Kyrarchia': 'Foi o país de Ágrios. Hoje é governada por Feyla Hëllia, que derrotou o Escolhido dele.',
'Paradai': 'Ilha próxima de Alkahira, país de Tëchnos. É governada oficialmente por Jeremias, que a controla ao lado de Sophie Hëllia.',
'Melissa Coldgrave': 'Filha de Dener Coldgrave, assumiu o lugar do pai entre os 10 Magos Santos.',
'Alexander Blackblood': 'Foi um dos 10 Magos Santos e servia a Hëllia. Foi morto por Nathaliya Moonlight.',
'Dener Coldgrave': 'Foi um dos 10 Magos Santos. Desmascarado como traidor, morreu na Guerra Civil de Wynnia.',
'Nathaliya Moonlight': 'Foi um dos 10 Magos Santos e traiu o próprio país para servir a Hëllia, que a ressuscitou.',
'Hëllia': 'Deusa do Panteão Temido e criadora de Blestemyr. Ficou no mundo sem corpo e agora está para nascer como filha de Vladmir Blackblood e Jade Moonlight.',
'Edran Marrick': 'Barão que governa Brightwoods, de postura ereta e olhar severo.',
'Ignosi': 'A Terra do Leste, governada por Richard Fatewill, o Protetor da Primavera.',
'Pagísia': 'A Terra do Norte, governada por Nicholas Wintersbane, o Protetor do Inverno.',
'Eósia': 'A Terra do Sul, governada por William Spring, o Protetor do Verão.',
'Áuria': 'A Terra do Oeste, governada por Tayland Lee, o Protetor do Outono.',
}
TIPO = {'cidades': 'cidade cidades feudo vila', 'paises': 'país países', 'deuses': 'deus deusa deuses', 'personagens': 'personagem personagens', 'casas': 'casa casas família', 'racas': 'raça raças povo', 'regioes': 'região regiões', 'magias': 'magia magias', 'continentes': 'continente continentes', 'lugares': 'lugar lugares', 'eras': 'era eras história'}
FRACAS = set('Coldgrave,Moonlight,Sunfyre,Campeverde,Gapísia,Montanhas Infinitas,Orthos,Posthomos,Thornbury,Leafall,Riverbath,Rivershore,Summerby,Feudo dos Draketail,Feudo dos Spring,Jade Moonlight,Vladmir Blackblood,Okhios,Relíquia Divina'.split(','))
VERBO = {'casado': 'casado com', 'casada': 'casada com', 'mãe': 'mãe de', 'pai': 'pai de', 'avô': 'avô de', 'avó': 'avó de', 'melhor amiga': 'melhor amiga de', 'rival/amigo': 'rival e amigo de', 'apaixonado': 'apaixonado por', 'melhores amigos': 'melhor amigo de', 'amigo': 'amigo de', 'amiga': 'amiga de', 'criou': 'criou', 'irmã': 'irmã de', 'antítese': 'antítese de', 'aliada': 'aliada de', 'aliado': 'aliado de', 'matou': 'matou', 'mestre': 'mestre de', 'filha': 'filha de'}
def limpo(h): return re.sub(r' ([,.;:])', r'\1', re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h)))).strip()
def frases(h): return re.split(r'(?<=[.!?])\s+(?=\u0001?[A-ZÁÉÊÍÓÚÂÔ])', limpo(h))
q = json.loads((RAIZ/'conteudo/Conceitos/Relação dos deuses.canvas').read_text(encoding='utf8'))
por = {s(n): n for n in P} | {'lolla': 'Dollores Schiëlla'}
ident = {n['id']: por[s(n['text'])] for n in q['nodes']}
rel = {}
for e in q['edges']:
    a, b, r = ident[e['fromNode']], ident[e['toNode']], e['label'].lower()
    if (a, b, r) == ('Schiëlla', 'Casselious', 'criou'): continue  # contradiz a página dele; aguarda o autor
    rel.setdefault(a, []).append([s(a), VERBO[r], s(b)])
CORPO = {}
for n, p in P.items():
    h = re.sub(r'href="([^"#]+)\.html"', lambda m: f'href="#{"contagem" if m[1]=="linha-do-tempo" else m[1]}"', p['html'])
    CORPO[n] = re.sub(r'<p>Figura:.*?</p>', '', h, flags=re.S)
SOLTA = re.compile(r'(O clone dela|Para isso|Que,|Sendo|Do qual|Os dois|Com ela|Onde)\b|Que,')
def citacoes(n):
    """As frases em que os outros textos falam desta página."""
    k, r = s(n), []
    for x in M.citada[n]:
        if x == 'Linha do Tempo': continue
        f = ''
        for bl in re.findall(r'<(?:p|li)>(.*?)</(?:p|li)>', CORPO[x], re.S):
            m = re.search(r'<a [^>]*href="#' + re.escape(k) + r'"[^>]*>(.*?)</a>', bl, re.S)
            if m:
                marc = bl.replace(m[0], '\u0001' + limpo(m[1]) + '\u0002', 1)
                f = next(z for z in frases(marc) if '\u0001' in z); break
        puro = f.replace('\u0001', '').replace('\u0002', '')
        if f.endswith(':') or len(puro.split()) < 4 or puro.startswith('Sophie Hëllia: ') or SOLTA.match(puro): f = ''  # não se sustenta sozinha
        r.append([s(x), f, len(P[x]['corpo'])])
    r.sort(key=lambda z: (not z[1], -z[2])); return [z[:2] for z in r]
D = {}
for n, p in P.items():
    if n == 'Linha do Tempo': continue
    h = CORPO[n]; puro = limpo(re.sub(r'<h\d.*?</h\d>', '', h, flags=re.S)); fr = frases(re.sub(r'<h\d.*?</h\d>|<table.*?</table>|<ul>.*?</ul>', '', h, flags=re.S))
    v = 'passos' if n in PASSOS else 'cronica' if n in CRONICA else 'trama' if n in TRAMA else 'fecho' if n in FECHO else 'curto' if len(puro.split()) <= 34 and not re.search('<h2|<table|<ul|<ol', h) else 'comum'
    if n in FECHO:  # a frase com que o autor fecha retratos e lugares
        i = h.rindex('<p>'); j = h.index('</p>', i); par = h[i+3:j]
        c = [m.end() for m in re.finditer(r'[.!?]\s+(?=[A-ZÁÉÊÍÓÚÂÔ<])', par)]
        corte = c[-1] if c else 0; h = h[:i] + (f'<p>{par[:corte]}</p>' if corte else '') + f'<p class="ultima">{par[corte:]}</p>' + h[j+4:]
        assert limpo(h.replace('</p><p class="ultima">', '</p> <p class="ultima">')) == limpo(CORPO[n]), n
    fi = [[a, re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', lambda m: m[2] or m[1], str(b))] for a, b in (p.get('ficha') or {}).items()]
    fi = [x for x in fi if any(len(w) > 3 and w not in s(puro) for w in s(x[1]).split('-')) or x[0] == 'Governa' and 'govern' not in s(puro) or s(x[0]) == 'titulo' and s(x[1]) not in s(puro)]
    E_ = [e for l in rel.values() for e in l if s(n) in (e[0], e[2])]; meus = {e[2] for e in E_ if e[0] == s(n)}
    r = [e for e in E_ if e[0] == s(n) or e[0] not in meus]
    cid = [s(x) for x in P if P[x]['categoria'] == 'cidades' and f'[[{n}]]' in str((P[x].get('ficha') or {}).get('Região'))]
    D[s(n)] = dict(n=n, a=' '.join(p.get('aliases', [])), g=G.get(n) or ' '.join(fr[:2 if n in FRACAS else 1]), h=h, l=lado(p), q=Q[lado(p)], v=v, k=TIPO.get(p['categoria'], p['categoria']), o=p['origem'] == 'montada', f=fi, r=r, b=citacoes(n), c=cid)
D['relacao-dos-deuses'] = dict(n='Relação dos deuses', a='quadro laços família', g='Quem criou, casou, matou ou ensinou quem.', h=''.join(f'<p><a href="#{s(a)}">{a}</a>: ' + ', '.join(f'{v} <a href="#{k}">{D[k]["n"]}</a>' for _, v, k in l) + '.</p>' for a, l in rel.items()) + '<p><a href="#okhios">Okhios</a>: ainda sem ligação.</p>', l='sem', q='', v='comum', k='conceitos', o=False, f=[], r=[], b=[], c=[])
for d in D.values(): d['h'] = d['h'].replace('href="#relacoes"', 'href="#relacao-dos-deuses"')
t = (AQUI/'base.html').read_text(encoding='utf8')
def lk(m):
    assert m[1] in P, m[1]; return f'<a href="#{s(m[1])}">{m[2] or m[1]}</a>'
t = re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', lk, t)
t = t.replace('/*DADOS*/', json.dumps(D, ensure_ascii=False).replace('</', '<\\/'))
t = re.sub(r'(<div class="antes">\s*<h2.*?</h2>)', r'\1<span class="oc">Antes do pacto:</span>', t, flags=re.S)
t = re.sub(r'<div class="depois( vago)?">', r'<div class="depois\1"><span class="oc">Depois do pacto:</span>', t)
Path(sys.argv[1] if len(sys.argv) > 1 else AQUI/'prototipo.html').write_text(t, encoding='utf8'); print(len(D), 'textos', len(t)//1024, 'KB')
