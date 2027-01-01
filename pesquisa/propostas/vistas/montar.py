"""Monta o protótipo Vistas: python3 montar.py [saida.html]. Usa os textos de conteudo/."""
import sys, re, json
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent)); from dados import D, P, M, CORPO, s, limpo
# A vista de cada página. Quem não está aqui herda a da região, do país ou da pasta.
VISTA = {k: v for v, l in {
 'mundo': 'Tëthia,Orthos,Nações,Linha do Tempo,Raças,Humanos,Primeira Era,Santos,Midnight,Rockslide,Okhios,Bênção Divina,Pós-vida',
 'foundrock': 'Foundrock,Alvorhant Keep,Êstratos,Vanguarda de Êstratos,Espada dourada ÊstratosFatewill,Relíquia Divina,Richard Fatewill,Margareth Fatewill,Rosemary Fatewill,Fatewill,Estratianos',
 'eosia': 'Halflings,Eósia,William Spring,George Draketail', 'melodessa': 'Melodessa,Fadas',
 'floresta': 'Floresta do Fim,Makravios,Era Mitológica,Rowan Fatewill',
 'negro': 'Continente Negro,Demônios,Panteão Temido',
 'uranos': 'Uranos,Thalorian,Elandra,Zöh,Elfos,Igreja de Zöh,Imortalidade,Magia Vital',
 'montanhas': 'Montanhas Infinitas,Horphos,Anões', 'wynnia': 'Wynnia,Schiëlla,Awakening,10 Magos Santos,Rebecca',
 'escola': 'Casselia,Casselious,Magia', 'fortaleza': 'William Paleriver,Guerra Civil de Wynnia',
 'blestemyr': 'Blestemyr,Hëllia,Vampiros,Ritual da volta de Hëllia,Disputa pela coroa de Blestemyr,Dollores Schiëlla,Vladmir Blackblood,Jade Moonlight,Sophie Hëllia,Anjos,Blackblood',
 'paradai': 'Paradai,Tëchnos,Gnomos,Yumiko,Ryland', 'alkahira': 'Alkahira,Posthomos,Elpízio,Elariel,Sekmeth,Khenras,Dorika,Uruks,Profeta Sekmeth',
 'kyrarchia': 'Kyrarchia,Ágrios,Minotauros,Feyla Hëllia', 'gapisia': 'Gapísia,Pathys,Maturar', 'campeverde': 'Campeverde,Fellos',
 'inverno': 'Pagísia,Nicholas Wintersbane', 'outono': 'Áuria,Tayland Lee', 'ignosi': 'Terras de Êstratos,Ignosi,Noon,Alaric Noon,Protetores das Terras de Êstratos,Alquimia',
 'ceus': 'Pacto Celestial,Deuses,Panteão,Panteão Luminoso,Escolhidos'}.items() for k in l.split(',')}
for k in VISTA: assert k in P, k
PASTA = {'Personagens de Wynnia': 'wynnia', 'Personagens de Paradai': 'paradai', 'Personagens de Blestemyr': 'blestemyr', 'Personagens de Alkahira': 'alkahira', 'Personagens de Kyrarchia': 'kyrarchia', 'Personagens de Êstratos': 'ignosi'}
SECAO = {'deuses': 'deuses', 'entidades': 'deuses', 'paises': 'lugares', 'regioes': 'lugares', 'cidades': 'lugares', 'lugares': 'lugares', 'continentes': 'lugares', 'mundos': 'lugares', 'personagens': 'gente', 'casas': 'gente', 'racas': 'gente', 'magias': 'magia', 'eras': 'historia', 'conceitos': 'magia'}
OUTRA = {'Pacto Celestial': 'historia', 'Deuses': 'deuses', 'Panteão': 'deuses', 'Panteão Luminoso': 'deuses', 'Panteão Temido': 'deuses', 'Igreja de Zöh': 'deuses', 'Santos': 'deuses', 'Nações': 'lugares', 'Raças': 'gente', 'Anjos': 'gente', 'Estratianos': 'gente', 'Escolhidos': 'gente', 'Protetores das Terras de Êstratos': 'gente', 'Vanguarda de Êstratos': 'gente', '10 Magos Santos': 'gente'}
TIPO = {'deuses': 'Divindade', 'entidades': 'Entidade', 'paises': 'País', 'regioes': 'Região', 'cidades': 'Cidade ou feudo', 'lugares': 'Lugar', 'continentes': 'Continente', 'mundos': 'Mundo', 'personagens': 'Personagem', 'casas': 'Casa nobre', 'racas': 'Povo', 'magias': 'Magia', 'eras': 'História', 'conceitos': 'Conceito'}
GRUPO = {'personagens': 'Personagens', 'casas': 'Casas nobres', 'racas': 'Povos', 'paises': 'Países', 'regioes': 'Regiões das Terras de Êstratos', 'lugares': 'Outros lugares', 'continentes': 'Mundo e continentes', 'mundos': 'Mundo e continentes', 'magias': 'Magia', 'eras': 'História'}
def liga(t):
    def f(m):
        n = m[1].split('/')[-1]; assert n in P, n
        return f'<a href="#{s(n)}">{m[2] or n}</a>'
    return re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', f, str(t))
def vista(n, fundo=0):
    if n in VISTA: return VISTA[n]
    p = P[n]; f = p.get('ficha') or {}
    for c in ('Região', 'País', 'Casa', 'Governa', 'Senhor da cidade'):
        for a in re.findall(r'\[\[([^\]|]+)', str(f.get(c, ''))):
            a = a.split('/')[-1]
            if fundo < 3 and a in P and a != n:
                v = {'Eósia': 'eosia', 'Ignosi': 'ignosi'}.get(a) or vista(a, fundo + 1)
                if v != 'ceus': return v
    return {'Eósia': 'eosia', 'Ignosi': 'ignosi'}.get(n) or PASTA.get(p['pasta']) or ('ignosi' if p['pasta'] == 'Cidades de Êstratos' else 'ceus')
# A linha do tempo é página própria aqui.
h = re.sub(r'href="([^"#]+)\.html"', r'href="#\1"', P['Linha do Tempo']['html'])
D['linha-do-tempo'] = dict(n='Linha do tempo', a='cronologia datas', g='Os principais eventos conhecidos, contados a partir do pacto.', h=h, l='sem', q='', o=False, f=[], r=[], b=[], c=[])
ORDEM = ['Domínio', 'Panteão', 'País', 'Criou', 'Situação']  # o que aparece antes de abrir a ficha inteira
POR = {s(n): n for n in P}
for k, d in D.items():
    n = POR.get(k)
    p = P.get(n) or dict(categoria='conceitos', pasta='', ficha={})
    c = p['categoria']
    sec = 'deuses' if k == 'relacao-dos-deuses' else OUTRA.get(n) or SECAO[c]
    if c == 'cidades': reg = str((p.get('ficha') or {}).get('Região', '')).strip('[]'); g = f'Cidades e feudos de {reg}' if reg else 'Cidades e feudos sem região informada'
    elif c == 'personagens': g = ('Personagens de ' + p['pasta'].split(' de ')[1] if ' de ' in p['pasta'] else 'Outros personagens')
    elif sec == 'deuses' and c == 'conceitos': g = 'Panteões e fé'
    elif sec == 'gente' and c == 'conceitos': g = 'Ordens e grupos'
    elif sec == 'magia' and c == 'conceitos': g = 'Relíquias e saberes'
    else: g = GRUPO.get(c, 'Deuses')
    g = {'Nações': 'Mundo e continentes', 'Raças': 'Povos', '10 Magos Santos': 'Ordens e grupos'}.get(n, g)
    for x in ('v', 'k', 'f'): d.pop(x, None)
    d.update(s=sec, t='Grupo' if n == '10 Magos Santos' else TIPO[c], g2=g, v=vista(n) if n else 'ceus', f=[[a, liga(b)] for a, b in sorted((p.get('ficha') or {}).items(), key=lambda x: ORDEM.index(x[0]) if c in ('deuses', 'entidades') and x[0] in ORDEM else 9)])
    if c == 'deuses': d['p'] = 'temido' if 'Temido' in str(p['ficha'].get('Panteão')) else 'luminoso' if 'Luminoso' in str(p['ficha'].get('Panteão')) else 'outros'
t = (AQUI/'base.html').read_text(encoding='utf8')
t = t.replace('/*DADOS*/', json.dumps(D, ensure_ascii=False).replace('</', '<\\/')).replace('/*CENAS*/', (AQUI/'cenas.js').read_text(encoding='utf8').replace("if(typeof module!=='undefined')module.exports=Cena;", ''))
Path(sys.argv[1] if len(sys.argv) > 1 else AQUI/'prototipo.html').write_text(t, encoding='utf8'); print(len(D), 'textos', len(t)//1024, 'KB')
