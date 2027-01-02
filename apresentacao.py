"""Como cada página aparece no site: capítulo, vista, símbolo, tempo e resumo.

Aqui só entra o que os textos de conteudo/ dizem. Uma página nova funciona sem ser citada aqui.
"""
# Tempo conferido página a página. Quem não está aqui não ganha rótulo: o texto não diz.
ANTES = 'Dorika,Elandra,Elpízio,Fellos,Horphos,Schiëlla,Sekmeth,Thalorian,Tëchnos,Zöh,Ágrios,Êstratos,Era Mitológica,Rowan Fatewill,Santos,Panteão Luminoso,Panteão Temido'.split(',')
DEPOIS = 'Escolhidos,Disputa pela coroa de Blestemyr,Guerra Civil de Wynnia,Primeira Era,Ritual da volta de Hëllia,Profeta Sekmeth,Sophie Hëllia,Feyla Hëllia,Jeremias,Ryland,10 Magos Santos,Alexander Blackblood,Dener Coldgrave,Edward Alabaster,Jackov Blackblood,Jade Moonlight,Melissa Coldgrave,Nathaliya Moonlight,Sebastian Icepearl,Vidal Jadespell,Vladmir Blackblood,William Paleriver,Casselia'.split(',')
AMBOS = 'Sunfyre,Magia,Demônios,Pathys,Hëllia,Makravios,Continente Negro,Casselious,Richard Fatewill,Robert Fatewill,Margareth Fatewill,Rosemary Fatewill,Kevyn Sunfyre,Rosalind Willpriet,Oswin Woodbine,Cassandra Hawkeye,Dollores Schiëlla,Nicholas Wintersbane,Tayland Lee,William Spring,Protetores das Terras de Êstratos,Foundrock,Grão-Ducado dos Fatewill,Domínio dos Firewoods,Ignosi,Terras de Êstratos,Wynnia,Alkahira,Kyrarchia,Paradai,Gapísia,Blestemyr,Blackblood,Fatewill,Alvorhant Keep,Floresta do Fim,Tëthia,Deuses,Nações,Relíquia Divina,Espada dourada ÊstratosFatewill,Vampiros'.split(',')

# Resumos escritos à mão, para quando a primeira frase da página não basta.
RESUMO = {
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

# A vista (assets/vistas/) de cada página. Quem não está aqui herda a da região, do país ou da pasta.
VISTA = {k: v for v, l in {
 'mundo': 'Tëthia,Orthos,Nações,Linha do Tempo,Raças,Humanos,Primeira Era,Santos,Midnight,Rockslide,Okhios,Bênção Divina,Pós-vida',
 'foundrock': 'Foundrock,Alvorhant Keep,Êstratos,Vanguarda de Êstratos,Espada dourada ÊstratosFatewill,Relíquia Divina,Richard Fatewill,Margareth Fatewill,Rosemary Fatewill,Fatewill,Estratianos',
 'eosia': 'Halflings,Eósia,William Spring,George Draketail', 'melodessa': 'Melodessa,Fadas',
 'floresta': 'Floresta do Fim,Makravios,Era Mitológica,Rowan Fatewill',
 'negro': 'Continente Negro,Demônios,Panteão Temido',
 'uranos': 'Uranos,Thalorian,Elandra,Zöh,Elfos,Igreja de Zöh,Imortalidade,Magia Vital',
 'montanhas': 'Montanhas Infinitas,Horphos,Anões', 'wynnia': 'Wynnia,Schiëlla,Awakening,10 Magos Santos,Rebecca Midnight',
 'escola': 'Casselia,Casselious,Magia', 'fortaleza': 'William Paleriver,Guerra Civil de Wynnia',
 'blestemyr': 'Blestemyr,Hëllia,Vampiros,Ritual da volta de Hëllia,Disputa pela coroa de Blestemyr,Dollores Schiëlla,Vladmir Blackblood,Jade Moonlight,Sophie Hëllia,Anjos,Blackblood',
 'paradai': 'Paradai,Tëchnos,Gnomos,Yumiko,Ryland', 'alkahira': 'Alkahira,Posthomos,Elpízio,Elariel,Sekmeth,Khenras,Dorika,Uruks,Profeta Sekmeth',
 'kyrarchia': 'Kyrarchia,Ágrios,Minotauros,Feyla Hëllia', 'gapisia': 'Gapísia,Pathys,Maturar', 'campeverde': 'Campeverde,Fellos',
 'inverno': 'Pagísia,Nicholas Wintersbane', 'outono': 'Áuria,Tayland Lee', 'ignosi': 'Terras de Êstratos,Ignosi,Noon,Alaric Noon,Protetores das Terras de Êstratos,Alquimia',
 'ceus': 'Pacto Celestial,Deuses,Panteão,Panteão Luminoso,Escolhidos'}.items() for k in l.split(',')}
VISTA_DA_PASTA = {'Personagens de Wynnia': 'wynnia', 'Personagens de Paradai': 'paradai', 'Personagens de Blestemyr': 'blestemyr', 'Personagens de Alkahira': 'alkahira', 'Personagens de Kyrarchia': 'kyrarchia', 'Personagens de Êstratos': 'ignosi'}
VISTA_DO_GRUPO = {'Povos': 'mundo', 'Outros personagens': 'ceus'}
VISTA_DO_CAPITULO = {'deuses': 'ceus', 'lugares': 'mundo', 'gente': 'ignosi', 'magia': 'escola', 'historia': 'floresta'}

# Legenda de cada vista. Avisa quando o desenho mostra o que o texto não descreve.
LEGENDA = {
    'mundo': 'Tëthia em uma só vista: o palácio sobre a montanha, as ilhas de Uranos, os dragões de Eósia. Não é um mapa.',
    'ignosi': 'Ignosi, a Terra do Leste: bétulas, pinheiros, riachos de degelo e campânulas.',
    'foundrock': 'Foundrock, erguida sobre uma imponente montanha. O desenho do palácio é imaginado.',
    'eosia': 'Eósia, a Terra do Sul: gramíneas douradas, árvores frutíferas e dragões sobre as planícies.',
    'melodessa': 'Melodessa à noite, com suas lanternas encantadas e as fadas da região. A torre é imaginada.',
    'floresta': 'A Floresta do Fim, na batalha entre Êstratos e Makravios. As figuras são imaginadas.',
    'uranos': 'As ilhas flutuantes de Uranos. As construções são imaginadas.',
    'montanhas': 'As Montanhas Infinitas, que cruzam o continente de Orthos.',
    'wynnia': 'A ilha de Wynnia e dez luzes, uma por Mago Santo. A torre é imaginada.',
    'fortaleza': 'A fortaleza de gelo no extremo norte, onde William Paleriver criou os clones.',
    'blestemyr': 'Blestemyr e a cúpula em que Dollores Schiëlla está presa. O resto é imaginado.',
    'negro': 'O Continente Negro e o selo que prendeu Makravios. A paisagem é imaginada.',
    'paradai': 'A ilha de Paradai, país da tecnomagia. As construções são imaginadas.',
    'alkahira': 'Alkahira. Paisagem imaginada: o texto ainda não a descreve.',
    'kyrarchia': 'Kyrarchia. Paisagem imaginada: o texto ainda não a descreve.',
    'gapisia': 'Gapísia, país da deusa da agricultura. Paisagem imaginada.',
    'campeverde': 'Campeverde. Paisagem imaginada a partir do nome.',
    'ceus': 'A partida dos deuses com o Pacto Celestial, imaginada.',
    'escola': 'Casselia, a escola de magia de Wynnia. O prédio é imaginado.',
    'inverno': 'Pagísia, a Terra do Norte, do Protetor do Inverno. Paisagem imaginada.',
    'outono': 'Áuria, a Terra do Oeste, do Protetor do Outono. Paisagem imaginada.',
}
# Altura, em %, da parte da vista que aparece na abertura da página.
ALTURA = {'uranos': 3, 'blestemyr': 22, 'negro': 88, 'melodessa': 78, 'wynnia': 11, 'foundrock': 12, 'paradai': 36, 'gapisia': 78, 'campeverde': 78, 'kyrarchia': 27, 'fortaleza': 35, 'alkahira': 42, 'montanhas': 50, 'inverno': 60, 'outono': 72, 'eosia': 22, 'ceus': 35, 'escola': 17, 'ignosi': 3, 'floresta': 15, 'mundo': 14}

# Capítulos do menu.
CAPITULOS = {'deuses': 'Deuses', 'lugares': 'Lugares', 'gente': 'Gente', 'magia': 'Magia', 'historia': 'História'}
CAPITULO_DA_CATEGORIA = {'deuses': 'deuses', 'entidades': 'deuses', 'paises': 'lugares', 'regioes': 'lugares', 'cidades': 'lugares', 'lugares': 'lugares', 'continentes': 'lugares', 'mundos': 'lugares', 'personagens': 'gente', 'casas': 'gente', 'racas': 'gente', 'magias': 'magia', 'eras': 'historia', 'conceitos': 'magia'}
CAPITULO_DA_PAGINA = {'Pacto Celestial': 'historia', 'Deuses': 'deuses', 'Panteão': 'deuses', 'Panteão Luminoso': 'deuses', 'Panteão Temido': 'deuses', 'Igreja de Zöh': 'deuses', 'Santos': 'deuses', 'Nações': 'lugares', 'Raças': 'gente', 'Anjos': 'gente', 'Estratianos': 'gente', 'Escolhidos': 'gente', 'Protetores das Terras de Êstratos': 'gente', 'Vanguarda de Êstratos': 'gente', '10 Magos Santos': 'gente'}
TIPO = {'deuses': 'Divindade', 'entidades': 'Entidade', 'paises': 'País', 'regioes': 'Região', 'cidades': 'Cidade ou feudo', 'lugares': 'Lugar', 'continentes': 'Continente', 'mundos': 'Mundo', 'personagens': 'Personagem', 'casas': 'Casa nobre', 'racas': 'Povo', 'magias': 'Magia', 'eras': 'História', 'conceitos': 'Conceito'}
GRUPO = {'personagens': 'Personagens', 'casas': 'Casas nobres', 'racas': 'Povos', 'paises': 'Países', 'regioes': 'Regiões das Terras de Êstratos', 'lugares': 'Outros lugares', 'continentes': 'Mundo e continentes', 'mundos': 'Mundo e continentes', 'magias': 'Magia', 'eras': 'História'}
GRUPO_DA_PAGINA = {'Nações': 'Mundo e continentes', 'Raças': 'Povos', '10 Magos Santos': 'Ordens e grupos'}
ORDEM_DOS_GRUPOS = ['Países', 'Regiões das Terras de Êstratos', 'Mundo e continentes', 'Povos', 'Ordens e grupos', 'Casas nobres', 'Magia']
ORDEM_DA_FICHA = ['Domínio', 'Panteão', 'País', 'Criou', 'Situação']
# A história em ordem, com anterior e próximo.
HISTORIA = ['Era Mitológica', 'Floresta do Fim', 'Pacto Celestial', 'Primeira Era', 'Guerra Civil de Wynnia', 'Ritual da volta de Hëllia', 'Disputa pela coroa de Blestemyr']
COMECO = ['Pacto Celestial', 'Êstratos', 'Wynnia', 'Hëllia']

# Verbo de cada laço do quadro "Relação dos deuses".
VERBO = {'casado': 'casado com', 'casada': 'casada com', 'mãe': 'mãe de', 'pai': 'pai de', 'avô': 'avô de', 'avó': 'avó de', 'melhor amiga': 'melhor amiga de', 'rival/amigo': 'rival e amigo de', 'apaixonado': 'apaixonado por', 'melhores amigos': 'melhor amigo de', 'amigo': 'amigo de', 'amiga': 'amiga de', 'criou': 'criou', 'irmã': 'irmã de', 'antítese': 'antítese de', 'aliada': 'aliada de', 'aliado': 'aliado de', 'matou': 'matou', 'mestre': 'mestre de', 'filha': 'filha de'}

# Laços que o quadro resume e o autor explicou: Casselious nasceu em Wynnia, entre os descendentes dos primeiros humanos de Schiëlla.
LACO_EXPLICADO = {('Schiëlla', 'Casselious', 'criou'): 'criou os antepassados de'}

# Símbolos provisórios, até o autor definir os de cada um.
SIMBOLO = {
    'estratos': '<path d="M32 6l4 8v26h-8V14zM20 40h24v4H20zM30 44h4v10h-4zM28 54h8v4h-8z"/>',
    'zoh': '<path d="M32 8C14 20 14 40 31 50V58h2V50C50 40 50 20 32 8zM31 24l2 0v22h-2z" fill-rule="evenodd"/>',
    'schiella': '<path d="M32 5l6 19 20 0-16 12 6 19-16-12-16 12 6-19L6 24h20z"/>',
    'fellos': '<path d="M32 56C6 38 8 14 22 14c6 0 9 4 10 8 1-4 4-8 10-8 14 0 16 24-10 42z"/>',
    'pathys': '<path d="M31 58V24h2v34zM32 6q8 8 0 18q-8-10 0-18zM31 32q-12 0-14-12 12 0 14 12zM33 32q12 0 14-12-12 0-14 12zM31 46q-12 0-14-12 12 0 14 12zM33 46q12 0 14-12-12 0-14 12z"/>',
    'horphos': '<path d="M4 52L24 14l10 18 7-10 19 30z"/>',
    'technos': '<path fill-rule="evenodd" d="M28 6h8l2 8 7 3 7-4 5 6-4 7 2 6 8 2v7l-9 2-3 6 4 7-6 5-7-4-6 3-2 6h-8l-2-7-7-3-7 4-5-6 4-7-2-6-7-2v-7l8-2 3-7-4-7 6-5 7 4 6-3zM32 23a10 10 0 1 0 .1 0z"/>',
    'elpizio': '<path d="M26 6h12v4h-2v14l14 26q2 8-6 8H20q-8 0-6-8l14-26V10h-2z"/>',
    'thalorian': '<path d="M8 28q24-14 48 0l-10 10-4 10-6-2-4 12-6-12-6 2-4-10zM24 8h16v4H24z"/>',
    'elandra': '<path d="M8 32q24-14 48 0l-10 8-4 8-6-2-4 12-6-12-6 2-4-8zM32 4l3 8 8 1-6 4 2 7-7-4-7 4 2-7-6-4 8-1z"/>',
    'hellia': '<path d="M32 6C40 22 50 30 50 42a18 18 0 0 1-36 0C14 30 24 22 32 6z"/>',
    'sekmeth': '<path d="M8 50L6 18l14 14L32 10l12 22 14-14-2 32z"/>',
    'dorika': '<path fill-rule="evenodd" d="M32 6c-16 0-24 10-24 22 0 8 4 12 10 15v9h28v-9c6-3 10-7 10-15C56 16 48 6 32 6zM22 24a6 6 0 1 0 .1 0zM42 24a6 6 0 1 0 .1 0zM32 36l4 7h-8z"/>',
    'agrios': '<path d="M6 10c0 16 8 20 14 21l4 19 8 8 8-8 4-19c6-1 14-5 14-21-5 9-10 10-16 10H22C16 20 11 19 6 10z"/>',
    'makravios': '<path fill-rule="evenodd" d="M4 32q28-34 56 0-28 34-56 0zM32 20a12 12 0 1 0 .1 0zM32 22q5 10 0 20-5-10 0-20z"/>',
}
