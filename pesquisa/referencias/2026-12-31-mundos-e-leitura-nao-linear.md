# Mundos fictícios e leitura não linear na web

Data da pesquisa e de acesso a todas as fontes: 2026-12-31. Par deste arquivo: [usabilidade](2026-12-31-usabilidade.md).

## Pergunta

Que formas, fora do molde de wiki (menu por categoria, ficha, artigo), já serviram para apresentar um mundo fictício ou um corpo de textos muito interligados? Quais cabem num site estático, no celular e em textos curtos?

## Como ler este arquivo

- **A rede desta sessão não abriu páginas.** Duas tentativas de abrir sites (gwern.net e notes.andymatuschak.org) falharam por bloqueio de rede e uma no GitHub deu 404; não tentei outras. O que está em **Fonte** veio de resultados e resumos de busca sobre a página ligada, não da leitura integral dela. Nenhum site foi usado ao vivo, nem visto em celular.
- **Interpretação** é juízo meu: por que funciona, custo, e se cabe. Nenhuma nota de custo foi medida.
- "Cabe" considera HTML/CSS/JS sem servidor, celular, cerca de 147 páginas, muitas de uma linha, sem mapa e quase sem imagem.

## Conclusões

1. Os exemplos que mais fogem da wiki trocam a **porta de entrada**: em vez de categorias, uma árvore de parentesco (*Dark*), um rolo genealógico (Canterbury Roll) ou uma linha do tempo com zoom (*Heaven's Vault*).
2. A melhor resposta encontrada para páginas de uma linha é não tratá-las como páginas, e sim como **glosa** ao lado do texto que as cita (*Pentiment*, Tufte CSS, edições de glosas medievais).
3. Os sites premiados dependem de 3D e arte própria. Servem de lição de estrutura e ritmo, não de modelo técnico.
4. O que resolve "nomes demais" é **contexto**: mostrar só quem importa neste trecho (*Final Fantasy XVI*).

### Os 5 padrões mais promissores (interpretação)

| | Padrão | Referências | Por que serve | Condição |
| --- | --- | --- | --- | --- |
| 1 | **Rolo de linhagem como porta de entrada**: deuses, pactos e casas descem numa coluna única, e cada nome abre seu texto | *Dark*, Canterbury Roll | Parentesco e traição são o próprio enredo; rolagem vertical é natural no celular | Mostrar um ramo por vez; só relações que estão nos textos; versão em lista |
| 2 | **Glosa na margem**: a entrada de uma linha aparece junto da palavra que a cita | *Pentiment*, Tufte CSS, Bede de Viena | Aproveita os textos curtos e combina com o tom de crônica | No celular, abre abaixo do parágrafo; textos longos continuam com página própria |
| 3 | **Tempo com zoom**: era, acontecimento, momento | *Heaven's Vault*, LotrProject | Dá ordem sem exigir mapa nem imagem | Datas incertas ficam marcadas como incertas; não inventar cronologia |
| 4 | **"Quem está neste trecho"**: lista curta, por texto, das pessoas e lugares que importam ali | *FFXVI* Active Time Lore | Ataca o maior obstáculo do mundo: nomes próprios desconhecidos | Pode sair dos links existentes, com revisão humana da ordem |
| 5 | **Fio de leitura**: o texto seguinte abre abaixo do atual, na mesma coluna, e o caminho fica visível | Notas de Matuschak, Nutshell | Transforma cliques em narrativa contínua e lembra de onde se veio | Versão vertical é adaptação minha, sem teste; o botão Voltar e o endereço precisam funcionar |

Os 5 enganosos estão em [usabilidade](2026-12-31-usabilidade.md), com a evidência de cada um.

## 1. Lore e mundos

### *Dark* (Netflix), site oficial
- **Fonte:** a árvore das famílias é o centro da navegação. O leitor escolhe até que episódio assistiu, e isso filtra árvore e conteúdo para evitar revelações; a árvore cresce conforme se avança. Tipografia e transições seguem a série. [CommArts](https://www.commarts.com/webpicks/dark), [Creative Review](https://www.creativereview.co.uk/netflix-dark-website/).
- **Por que funciona:** o parentesco é o enredo, então navegar já é entender a história.
- **Custo:** médio; o trabalho está em registrar as relações com rigor.
- **Cabe?** Sim, sem os efeitos. **Celular:** só com um ramo por vez. **Textos curtos:** muito bem.
- **Atenção:** num site estático e público, "esconder até tal ponto" só poupa surpresa. O texto continua acessível no código; não serve para segredo de mestre.

### Quartermaester (Westeros)
- **Fonte:** mapa com controle deslizante de "revelações até aqui", por capítulo ou episódio, e trajetos de personagens. O controle vale só para o mapa; as páginas ligadas podem revelar mais. [Site](https://quartermaester.info/), [código](https://github.com/carpiediem/game-of-thrones-map).
- **Por que funciona:** um único controle responde "o que posso saber?".
- **Custo:** alto pelo mapa, baixo pelo controle. **Cabe?** O controle, sim; o mapa, não, pois não há mapa. **Celular e textos curtos:** o controle cabe bem.

### LotrProject (Terra-média)
- **Fonte:** árvore com 948 personagens, cada um com descrição curta e família. O site diz ter sido refeito em 2026 ligando árvore, mapas, linhas do tempo e estatísticas, de modo que se segue um personagem de uma vista à outra. [Sobre](https://lotrproject.com/about/). Escolher um evento da linha do tempo o localiza no mapa. [Gizmodo](https://gizmodo.com/interactive-lord-of-the-rings-timeline-shows-exactly-wh-5924185).
- **Por que funciona:** a mesma pessoa aparece em várias vistas, sem repetir texto.
- **Custo:** alto no conjunto; duas vistas já bastam. **Cabe?** Sim, só com linhagem e tempo. **Celular:** árvore desse porte inteira na tela, não. **Textos curtos:** sim.

### Mapa de Roshar (Stormlight, feito por fãs)
- **Fonte:** mapa e linha do tempo navegável, com resumos que levam à wiki Coppermind. [Site](https://roshar.17thshard.com/), [código](https://github.com/17thshard/roshar-map).
- **Por que funciona:** a vista bonita é a entrada; a leitura longa fica em outro lugar.
- **Custo:** alto, com arte própria. **Cabe?** A linha do tempo, sim; o mapa, não. **Celular:** não verificado. **Textos curtos:** sim, os resumos são curtos.

### League of Legends Universe e mapa de Runeterra
- **Fonte:** Universe se apresenta como arquivo multimídia do mundo, com biografias e regiões. [Universe](https://universe.leagueoflegends.com/). O mapa usa WebGL, a Riot o diz otimizado para computador e celular, e exige navegador compatível. [Riot](https://support.riotgames.com/en-us/league-of-legends/gameplay/explore-runeterra-faq). Clicar num lugar aproxima a câmera. [TweakTown](https://www.tweaktown.com/news/62613/riot-release-league-legends-interactive-lore-world-map/index.html).
- **Por que funciona:** muita ilustração e a proximidade gradual do mapa.
- **Custo:** muito alto. **Cabe?** Não. Sem as imagens, sobra um índice por categoria, justamente o que foi rejeitado.

### *The Witcher: Welcome to the Continent*
- **Fonte:** companheiro da série com mapa, linha do tempo e enciclopédia. A equipe recusou o caminho linear "de wiki" e fez uma câmera que circula um monólito, em WebGL. [Webby](https://www.webbyawards.com/crafted-with-code/netflix-the-witcher-welcome-to-the-continent/). Site do mês do Awwwards em março de 2022. [Awwwards](https://www.awwwards.com/media-monks-welcome-to-the-continent-wins-site-of-the-month-march-2022.html).
- **Por que funciona:** um objeto do mundo organiza tudo. Essa ideia é aproveitável sem 3D.
- **Custo:** muito alto. **Cabe?** A técnica, não; a ideia de um objeto central, sim. **Celular:** só há a afirmação de quem fez. **Textos curtos:** sim.

### *The Pendragon Cycle* e Aten7
- **Fonte:** o primeiro mostra história, heróis, mapas e linhagens com rolagem de efeito cinematográfico. [Awwwards](https://www.awwwards.com/sites/the-pendragon-cycle), [análise](https://webgpu.com/showcase/pendragon-cycle-webgl-cinematic-storytelling/). O segundo é um arquivo do mundo com linha do tempo, estações e alfabeto próprio. [Immersive Garden](https://immersive-g.com/projects/aten7), [Awwwards](https://www.awwwards.com/aten7-by-immersive-garden-wins-sotm-july-2023.html).
- **Por que funciona:** espetáculo e identidade forte. **Custo:** muito alto. **Cabe?** Não como técnica. Falta evidência de que sirvam para consultar um nome no meio de uma sessão. **Celular:** não verificado.

### Lore dentro de jogos
- ***Pentiment*. Fonte:** palavras sublinhadas abrem explicações; a vista recua, a tela vira página de manuscrito e a glosa surge na margem. [Gamer Rant](https://gamerant.com/beginner-tips-pentiment/), [Obsidian](https://x.com/obsidian/status/1588946868725325824). A letra muda conforme quem fala ([Save Game Vault](https://savegamevault.com/games/pentiment/)), e a crítica elogia esse uso. [TheGamer](https://www.thegamer.com/pentiment-review/). **Por que funciona:** a explicação pertence ao objeto medieval, não parece janela de sistema. **Custo:** baixo a médio. **Cabe?** Sim. **Celular:** glosa abaixo do parágrafo. **Textos curtos:** a melhor referência encontrada.
- ***Final Fantasy XVI*, Active Time Lore. Fonte:** pausar a cena mostra entradas curtas só do que importa naquele momento, atualizadas com a história. [Game Informer](https://gameinformer.com/opinion/2023/06/27/active-time-lore-is-the-best-part-of-final-fantasy-16), [guia](https://finalweapon.net/2023/06/16/final-fantasy-xvi-active-time-lore-usage-guide/). O recurso nasceu da confusão da própria equipe. [Kotaku](https://kotaku.com/final-fantasy-16-active-time-lore-story-ff16-ps5-1850465506). **Por que funciona:** corta a busca. **Custo:** baixo. **Cabe?** Sim, inclusive no celular e em textos curtos.
- ***Heaven's Vault*. Fonte:** linha do tempo que vai da história antiga aos momentos da protagonista, com zoom. [Kotaku](https://kotaku.com/heavens-vault-the-kotaku-review-1834082676), [Emily Short](https://emshort.blog/2019/07/23/heavens-vault-inkle/). **Por que funciona:** o mito e a vida de um personagem ficam na mesma régua. **Custo:** médio. **Cabe?** Sim, com níveis que se abrem na vertical. **Textos curtos:** muito bem.
- ***Fallen London*. Fonte:** narrativa em pequenos blocos independentes, liberados por condições. [Estudo sobre storylets](https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf). Um crítico atribui a coesão à prosa econômica, que deixa lacunas. [Giant Bomb](https://www.giantbomb.com/articles/guest-column-card-deck-narratives/1100-5474/). **Por que funciona:** o fragmento assume que é fragmento. **Custo:** baixo no visual, alto se houver regras de liberação. **Cabe?** O tom, sim; esconder textos dos amigos, não. **Celular:** blocos curtos cabem bem.

## 2. Leitura não linear

### Notas empilhadas (Andy Matuschak)
- **Fonte:** cada link abre a nota ao lado da anterior, em painéis que rolam na horizontal, e a pilha fica gravada no endereço (`stackedNotes`). [Reimplementação que descreve isso](https://github.com/vicentematus/stacked-tabs-andy-matuschak). Quem o imitou no Obsidian queria "ver por onde passou". [Autor do plugin](https://www.death.id.au/cv.05/). Há geradores estáticos do mesmo estilo. [garden](https://github.com/zoravur/garden).
- **Por que funciona:** guarda o contexto e o trajeto.
- **Custo:** médio; Voltar, foco e endereço dão trabalho. **Cabe?** No computador, sim. **Celular:** o comportamento do site original não foi verificado; painéis lado a lado não cabem. **Textos curtos:** muito bem.

### Gwern
- **Fonte:** prévias flutuantes no computador e uma versão própria para toque; trechos de outras páginas incluídos na atual; ligações de volta ao pé, recolhidas; notas laterais. [Código](https://github.com/gwern/gwern.net), [guia de estilo](https://gwern.net/style-guide), [design](https://gwern.net/design).
- **Por que funciona:** denso, para leitor dedicado. **Custo:** alto, com muito código. **Cabe?** Só partes: incluir trecho no lugar e "quem cita este texto". **Celular:** exigiu solução separada. **Textos curtos:** a prévia passa a ser o texto inteiro.

### Nutshell (Nicky Case)
- **Fonte:** o termo se abre no próprio lugar e empurra o texto; aceita um dentro do outro; o leitor fica na mesma página. [Site](https://ncase.me/nutshell/), [código](https://github.com/ncase/nutshell), [descrição](https://interfacelineage.com/nutshell).
- **Por que funciona:** nada cobre o que se lia. **Custo:** baixo. **Cabe?** Sim. **Celular:** coerente com coluna única, mas não vi teste. **Textos curtos:** ideal; com textos longos a página estoura. Sugiro no máximo um nível.

### *Neurocracy*
- **Fonte:** mistério contado por uma Wikipédia fictícia de 2049, com prévias e histórico de edição como parte da trama, publicada aos poucos. [Game Developer](https://www.gamedeveloper.com/design/neurocracy-using-wikipedia-as-an-interactive-narrative-device), [Vice](https://www.vice.com/en/article/neurocracy-is-a-murder-mystery-that-plays-like-a-wikipedia-binge/).
- **Por que funciona:** a forma de enciclopédia é ficção: importa quem escreveu e por que mudou.
- **Custo:** baixo no código, alto na escrita. **Cabe?** Como lição: cada texto pode ter uma voz do mundo. Isso exige texto novo do autor. **Celular:** não verificado.

### *Dicionário Kazar* (Milorad Pavić)
- **Fonte:** romance em três dicionários (cristão, islâmico e hebraico) que se citam e se sobrepõem, lido em qualquer ordem. [Wikipedia](https://en.wikipedia.org/wiki/Dictionary_of_the_Khazars).
- **Por que funciona:** ler a mesma pessoa em fontes que discordam vira o prazer do livro.
- **Custo:** baixo no código. **Cabe?** Só onde já existirem versões divergentes; não se deve fabricá-las. **Celular:** versões uma sob a outra. **Textos curtos:** muito bem.

### Edições comentadas: Joyce Project e Sefaria
- **Fonte:** o *Ulysses* anotado usa links coloridos, que podem ser desligados. [Projeto](https://www.joyceproject.com/info/j0-kJZUBeQi-aLQfQLNv), [tese](https://scholarworks.umt.edu/cgi/viewcontent.cgi?article=1510&context=etd). No Sefaria, tocar num trecho abre um painel com textos relacionados. [Guia](https://voices.sefaria.org/sheets/208437), [Wikipedia](https://en.wikipedia.org/wiki/Sefaria).
- **Por que funciona:** a ligação nasce de um trecho exato, não da página inteira.
- **Custo:** médio. **Cabe?** Sim. **Celular:** painel não verificado. **Textos curtos:** bem; desligar os links é um bom recurso para leitura corrida.

### *Fish*, ensaio por toques (Robin Sloan)
- **Fonte:** cada toque traz a próxima tela; não há como voltar. [Autor](https://www.robinsloan.com/fish/), [Poynter](https://www.poynter.org/reporting-editing/2012/the-tap-essay-explained-how-a-unique-story-form-blends-old-techniques-and-new-technology/).
- **Por que funciona:** ritmo solene e peso em cada frase. **Custo:** baixo. **Cabe?** Só como abertura curta e pulável, com volta. Para consulta, atrapalha. **Celular:** nasceu nele. **Textos curtos:** ideal.

### Twine
- **Fonte:** as buscas trouxeram bibliotecas de blocos narrativos para Twine/SugarCube, não estudos de orientação do leitor. [TinyQBN](https://joshuagrams.github.io/tiny-qbn/).
- **Interpretação:** é ferramenta de autoria. Não vi ganho em trocar por ela a montagem atual do site.

## 3. Edição e forma

### Glosa medieval
- **Fonte:** na *Glossa ordinaria*, o texto fica no centro e o comentário em volta e entre as linhas. [Notre Dame](https://sites.nd.edu/manuscript-studies/tag/glossa-ordinaria/), [Dartmouth](https://journeys.dartmouth.edu/wasteparchment/tag/glossa-ordinaria/). Títulos corridos, divisões e índices cresceram com um modo de ler que consulta. [Resenha de Parkes](https://www.academia.edu/3704513/A_Review_of_The_Influence_of_Concepts_of_Ordinatio_and_Compilatio_on_the_Development_of_the_Book_by_M_B_Parkes).
- **Na web:** o Bede de Viena põe glosas em colunas próprias e permite ocultá-las. [Edição](https://gams.uni-graz.at/o:glossvibe.bvi/sdef:TEI/get?mode=about). Kuhry defende que se acompanhe texto e glosa juntos com facilidade. [Artigo](https://journals.openedition.org/jtei/3544).
- **Por que funciona:** hierarquia visível sem caixa nem menu. **Custo:** baixo. **Cabe?** Sim. **Celular:** a margem some; precisa de alternativa. **Textos curtos:** ideal.

### Tufte CSS
- **Fonte:** notas na margem em tela larga; em tela estreita ficam ocultas até o toque. [Tufte CSS](https://edwardtufte.github.io/tufte-css/). Funciona sem JavaScript, mas notas longas podem se sobrepor e blocos como listas dão problema. [Gwern sobre notas laterais](https://gwern.net/sidenote).
- **Por que funciona:** solução pronta e leve. **Custo:** muito baixo. **Cabe?** Sim, no celular também. **Textos curtos:** sim; longos, não.

### Rolo de Canterbury
- **Fonte:** genealogia manuscrita do século XV que vai de Noé a Eduardo IV, passando por Bruto, mítico. A edição digital liga transcrição e tradução à imagem, que fica à esquerda, com o texto à direita. [Edição](https://canterburyroll.canterbury.ac.nz/), [resenha](https://muse.jhu.edu/pub/1/article/773048/pdf).
- **Por que funciona:** mito e história descem pelo mesmo fio. **Custo:** médio. **Cabe?** Sim: um rolo é uma página que rola. A versão só com texto é ideia minha. **Celular:** uma coluna. **Textos curtos:** nasceu deles.

### Tapeçaria de Bayeux e *Mappa Mundi* de Hereford
- **Fonte:** a tapeçaria é um panorama contínuo com zoom. [Museu](https://www.bayeuxmuseum.com/en/the-bayeux-tapestry/discover-the-bayeux-tapestry/explore-online/). O mapa medieval se explora por pontos e por temas, como mitos, feras e povos. [Hereford](https://www.themappamundi.co.uk/mappa-mundi/).
- **Por que funciona:** a imagem original é o percurso. **Custo:** alto. **Cabe?** Não sem imagem. **Celular:** não verificado. Em Hereford, note que um mapa pode organizar significado, não distância: caminho possível se um dia houver ilustração.

### Livros de RPG
- ***Mörk Borg*. Fonte:** ouro em projeto gráfico no ENNIE de 2020. [Wikipedia](https://en.wikipedia.org/wiki/2020_ENnie_Award_winners). Há elogio ao estilo e queixa de trechos difíceis de ler. [Boing Boing](https://boingboing.net/2022/03/17/mork-borg-the-metal-af-old-school-style-rpg.html), [análise](https://odinhusk.substack.com/p/what-makes-mork-borg-cool). **Por que funciona:** a página tem a voz do mundo. **Custo:** alto por página. **Cabe?** Em aberturas, não no corpo do texto. O tom agressivo também não é o de crônica solene.
- ***Ultraviolet Grasslands*. Fonte:** arte muito elogiada, organização com opiniões divididas; uma crítica diz que descrições em parágrafos corridos dificultam achar a informação. [The Alexandrian](https://thealexandrian.net/wordpress/44830/roleplaying-games/review-ultraviolet-grasslands), [Molten Sulfur](https://moltensulfur.com/post/the-hidden-treasure-of-bahadur-shah-ultraviolet-grasslands-review/). **Lição:** beleza não substitui achar as coisas. **Cabe?** O percurso por pontos, sim, em lista vertical.

## Um arranjo possível (interpretação)

Abrir com uma frase do mundo e o rolo das linhagens. Tocar um nome abre o texto, com glosas no lugar para as entradas de uma linha e "quem está neste trecho" ao pé. A linha das eras é a segunda porta. Busca e índice alfabético ficam sempre à mão, discretos. Convém testar em celular antes de fechar.

## O que não foi verificado

- Nenhum site foi aberto ou usado; se cada um continua no ar também não foi confirmado (*Dark* e *The Witcher* em especial).
- Peso, velocidade e acessibilidade dos sites premiados. O que há são afirmações de quem os fez.
- Como as notas de Matuschak, o painel do Sefaria, o Nutshell e o Neurocracy se comportam no celular.
- Um texto de terceiros, que o resumo da busca não identificou, diz que as notas laterais de Gwern não aparecem no celular; isso contraria a descrição do próprio site. Não resolvido.
- Buscas sem resultado útil: Ishtar Collective (interface), *17776*, *Arcadia* de Iain Pears, *Heart: The City Beneath*, *Book of Hours*, *80 Days*, Infinite Ulysses, Digital Dante, *Caves of Qud*, Quartz. *The Nosam Chronicles* apareceu só como citação do Awwwards.
- Sites oficiais de autores de fantasia: não achei exemplo que servisse; o de Roshar é de fãs.
- Os textos de Tëthia não foram lidos nesta pesquisa. Se há parentesco e datas suficientes para os padrões 1 e 3 é pergunta para a pasta `comparacao/`.
