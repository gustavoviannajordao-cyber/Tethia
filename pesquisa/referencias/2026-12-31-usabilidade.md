# Usabilidade de formas não lineares de leitura

Data da pesquisa e de acesso a todas as fontes: 2026-12-31. Par deste arquivo: [mundos e leitura não linear](2026-12-31-mundos-e-leitura-nao-linear.md).

## Pergunta

O que se sabe sobre prévias em toque, painéis empilhados no celular, grafos como navegação, rolagem narrativa e orientação ("onde estou")? Quais padrões são bonitos e ruins de usar?

## Como ler este arquivo

A rede da sessão impediu abrir as páginas. **Fonte** resume o que os resultados de busca trouxeram de cada página ligada; não li os artigos inteiros nem conferi tamanhos de amostra ou de efeito. **Interpretação** é juízo meu.

## Conclusões

1. **Prévia por toque não deve ser o comportamento padrão dos links no celular.** A Wikipédia testou em 2026 e desistiu.
2. **Um painel por vez.** A NN/g recomenda não empilhar folhas inferiores, e o botão Voltar precisa fechar o que se abriu.
3. **O grafo geral não serve de navegação.** Relações pequenas, ordenadas e com nome servem.
4. **Rolagem normal.** Alterar a velocidade ou prender a rolagem desorienta.
5. **Quem não conhece o mundo precisa de uma visão geral simples, em hierarquia, logo no começo.** É o achado mais útil para jogadores novos.
6. **Link visitado deve mudar de aparência.** É barato e ajuda a pessoa a saber por onde passou.

### Os 5 padrões mais enganosos

| | Padrão | Por que seduz | Por que falha | No lugar |
| --- | --- | --- | --- | --- |
| 1 | **Grafo geral de ligações** | Parece revelar o mundo inteiro | Com mais de 20 nós, perdeu para matriz na maioria das tarefas de um experimento; aqui seriam cerca de 147 | Linhagem ou vizinhança pequena, com o nome da relação |
| 2 | **Mundo em 3D/WebGL com câmera** | É o que ganha prêmio | Custo e arte fora do alcance; separa o leitor do texto (juízo meu, sem medição) | Um objeto organizador feito de texto e tipografia |
| 3 | **Prévia em todo link, no toque** | Funciona bem com mouse | No teste da Wikipédia, sem ganho de retorno e com menos artigos visitados | Link vai direto; glosa só para entrada de uma linha, com sinal próprio |
| 4 | **Painéis lado a lado, rolando na horizontal** | Mostra o caminho percorrido | Não cabem no celular; conteúdo na horizontal costuma passar despercebido | Fio vertical na mesma coluna |
| 5 | **Rolagem sequestrada e texto que surge aos poucos** | Dá solenidade | Desorienta; faz pensar que a página acabou | Rolagem normal, texto já presente, movimento opcional |

Também perigosos: tudo recolhido por padrão e tipografia expressiva no corpo do texto (ver *Mörk Borg* no arquivo par).

## 1. Prévias em toque

- **Fonte, celular na web:** a Wikimedia testou uma folha inferior ao tocar em link, com miniatura, primeiro parágrafo e opção de abrir, em seis Wikipédias, por cerca de um mês. Não houve mudança estatisticamente significativa na volta dos leitores, e estes interagiram com menos artigos; a equipe entendeu que preferiam ir direto e decidiu não lançar. [Página do projeto](https://www.mediawiki.org/wiki/Readers/Reader_Growth/Mobile_page_previews), [Tech News 2026/31](https://diff.wikimedia.org/2026/07/27/tech-news-2026-issue-31/).
- **Fonte, aplicativo:** no Android, em 2015, a prévia veio com 20% mais links clicados por página. No computador, caíram as páginas vistas, mas subiu o número de páginas distintas com que o leitor interage. [Page Previews](https://www.mediawiki.org/wiki/Page_Previews).
- **Fonte, passar o mouse:** quem usa toque ou teclado não alcança conteúdo que só aparece assim. [NN/g, menus](https://www.nngroup.com/articles/menu-design/).
- **Interpretação:** os resultados não se contradizem; aplicativo, mouse e web no celular são situações diferentes. O caso de Tëthia também difere: na Wikipédia a prévia é um degrau antes do artigo; numa entrada de uma linha, a glosa **é** o texto inteiro e poupa uma ida e volta. O teste não prova que isso funcione; vale experimentar com os amigos.

## 2. Painéis, folhas e botão Voltar

- **Fonte:** a NN/g recomenda não empilhar folhas inferiores, usá-las em interações curtas e aceitar o Voltar para fechá-las. [Folhas inferiores](https://www.nngroup.com/articles/bottom-sheet/).
- **Fonte:** as pessoas tomam uma camada em tela cheia por página nova e usam Voltar; muitas vezes acabam saindo da página que queriam. [Fechamento acidental](https://www.nngroup.com/articles/accidental-overlay-dismissal/).
- **Fonte:** na horizontal, mesmo indícios claros atraem pouco, e conteúdo pode ser ignorado no computador. [Rolagem horizontal](https://www.nngroup.com/articles/horizontal-scrolling/). Em telas de toque, carrosséis são pouco descobertos e obrigam a ver em sequência. [Carrosséis no celular](https://www.nngroup.com/articles/mobile-carousels/).
- **Fonte:** um usuário relatou que o plugin de painéis do Obsidian ficou inutilizável no celular. É um só relato, e o plugin se declara compatível. [Fórum](https://forum.obsidian.md/t/disable-plugin-for-mobile-only/22664), [catálogo](https://publish.obsidian.md/hub/02+-+Community+Expansions/02.05+All+Community+Expansions/Plugins/sliding-panes-obsidian).
- **Interpretação:** não achei estudo específico sobre notas empilhadas no celular. O juízo vem de padrões vizinhos.

## 3. Recolher e abrir

- **Fonte:** na Wikipédia móvel, leitores com seções abertas passaram mais tempo lendo e menos navegando; os autores não consideram isso conclusivo. [Meta-Wiki](https://meta.wikimedia.org/wiki/Research:Collapsed_vs_uncollapsed_section_view_on_mobile_web). Outro relatório da Wikimedia, de 2018, preferiu seções recolhidas. [Navegação na página](https://upload.wikimedia.org/wikipedia/commons/f/ff/Research_%26_Design_In-page_navigation.pdf).
- **Fonte:** texto recolhido pode sumir da busca do navegador. [Phabricator](https://phabricator.wikimedia.org/T216789). O atributo `hidden="until-found"` resolve em parte; o painel de recursos da web indica que falta o Safari, embora outra fonte diga o contrário. [Web features](https://web-platform-dx.github.io/web-features-explorer/features/hidden-until-found/), [Coywolf](https://coywolf.com/news/seo/details-disclosure-element-can-now-auto-expand-using-the-browsers-find-on-page-feature/).
- **Interpretação:** evidência dividida. Com textos curtos, deixar aberto é o mais simples.

## 4. Grafos de rede

- **Fonte:** num experimento controlado com sete tarefas, acima de 20 vértices a matriz superou o diagrama de nós e linhas na maioria delas. [Ghoniem, Fekete e Castagliola](https://www.semanticscholar.org/paper/A-Comparison-of-the-Readability-of-Graphs-Using-and-Ghoniem-Fekete/4effb869de6edd5e6e7e1ec476ab402fa9d28c55). Achar caminhos foi a exceção. [Palestra de Fekete](https://mozart.diei.unipg.it/gd/gd2014/data/uploads/gd2014-fekete-keynote.pdf).
- **Fonte:** numa rede de história da arte, a versão em camadas hierárquicas rendeu mais descobertas, menos esforço e mais preferência que o grafo comum. [DHQ](https://dhq-static.digitalhumanities.org/pdf/000604.pdf).
- **Fonte (opinião):** usuários do Obsidian se dividem; vários chamam o grafo geral de enfeite, e o local recebe mais elogios. [Fórum](https://forum.obsidian.md/t/whats-the-point-of-the-graph-view-how-are-you-using-it/71316), [defesa](https://www.eleanorkonik.com/its-not-just-a-pretty-gimmick-in-defense-of-obsidians-graph-view).
- **Fonte:** em genealogias com algumas centenas de pessoas as ferramentas existentes passam a ter problemas de uso. [Dissertação](https://erepo.uef.fi/server/api/core/bitstreams/d904d6bf-1899-443b-928f-d788c0b02c71/content).
- **Interpretação:** grafo mede bem relações, mas não diz qual importa. Uma linha com verbo ("traiu", "jurou a") informa mais que um traço. A matriz também não é boa porta de entrada para leitores; o estudo pesa contra o grafo, não a favor dela. Não achei estudo de grafo como navegação de site no celular.

## 5. Rolagem narrativa

- **Fonte:** em teste da NN/g, a maioria ficou ao menos um pouco desorientada quando o site tomou a rolagem; foi pior com texto a ler e para quem tinha uma tarefa. Foi mais tolerado quando revelava informação passo a passo. [Scrolljacking 101](https://www.nngroup.com/articles/scrolljacking-101/).
- **Fonte:** conteúdo que surge devagar levou pessoas a achar que não havia mais nada. [Scroll fading 101](https://www.nngroup.com/articles/scroll-fading-101/).
- **Fonte:** The Pudding manda planejar o celular desde o início: manter o efeito ou empilhar; diz que o ganho de interesse e compreensão é discutível. [Boas práticas](https://pudding.cool/process/responsive-scrollytelling/).
- **Fonte:** com 86 participantes, paralaxe foi mais divertida, sem diferença significativa em usabilidade percebida, e duas pessoas enjoaram. [Estudo](https://www.researchgate.net/publication/273440419_The_Effects_of_Parallax_Scrolling_on_User_Experience_in_Web_Design).
- **Fonte favorável:** um artigo de 2026 sobre políticas de privacidade viu mais engajamento e clareza percebida, com compreensão mais ou menos igual. [arXiv 2603.04367](https://arxiv.org/abs/2603.04367).
- **Interpretação:** serve para um prólogo ou grande acontecimento, não para consulta. Respeitar a preferência do sistema por menos movimento.

## 6. Orientação e "onde estou"

- **Fonte:** "onde estou?" é uma das perguntas básicas da navegação. [NN/g, menus](https://www.nngroup.com/articles/menu-design/). Trilhas no celular não devem quebrar em várias linhas nem ter alvos menores que 1 cm × 1 cm. [NN/g, trilhas](https://www.nngroup.com/articles/breadcrumbs/).
- **Fonte:** sem cor de link visitado, as pessoas se perdem mais e voltam às mesmas páginas sem querer. [NN/g, erros](https://www.nngroup.com/articles/top-10-mistakes-web-design/). A cor não deve ser o único sinal. [NN/g, links](https://www.nngroup.com/articles/guidelines-for-visualizing-links/).
- **Fonte:** panoramas ajudam sobretudo quem sabe pouco do assunto, com resultados mistos, e nesse grupo a forma hierárquica foi melhor que a de rede. [Blom e outros, 2018](https://onlinelibrary.wiley.com/doi/10.1111/jcal.12243). Ler o panorama no começo ajudou em hipertextos difíceis. [Salmerón e outros](https://www.researchgate.net/publication/220140164_Do_graphical_overviews_facilitate_or_hinder_comprehension_in_hypertext).
- **Fonte:** revisão de 38 estudos sobre carga cognitiva em hipertexto; segundo comentário posterior, os resultados foram ambíguos e a carga não cresce de forma direta com o número de links. [DeStefano e LeFevre](https://www.semanticscholar.org/paper/Cognitive-load-in-hypertext-reading:-A-review-DeStefano-LeFevre/200304b3639d5ac8382419099efda8a22b822bd1).
- **Interpretação:** muitos jogadores vão chegar por um link mandado no grupo, no meio do mundo. Cada texto precisa dizer, em uma linha, o que é, a que era ou linhagem pertence e para onde seguir. Isso pode ser uma frase de crônica, sem trilha nem menu.

## Regras para a proposta (interpretação)

1. Todo link tem endereço próprio e funciona sem JavaScript.
2. Uma coluna no celular; no máximo uma coisa aberta por cima do texto.
3. Glosa e link para texto longo têm sinais diferentes.
4. Voltar desfaz o último passo e devolve à mesma altura da página.
5. Busca e índice alfabético sempre alcançáveis, mesmo que discretos.
6. Panorama hierárquico na entrada; vizinhança pequena em cada texto.
7. Links visitados distintos.
8. Teste com três a cinco amigos no celular: "quem é Fulano?", "volte ao que lia", "o que veio antes?". O número é sugestão minha.

## O que não foi verificado

- Os artigos inteiros, amostras e tamanhos de efeito. A leitura de cada fonte vem de resumos.
- Os números do teste móvel da Wikimedia.
- Estudos diretos sobre notas empilhadas no celular, grafo como navegação de site no celular e expansão no lugar: não achei. O "fio" e a glosa são apostas razoáveis, não práticas comprovadas.
- Peso e acessibilidade de sites em WebGL: não achei medição.
- Suporte atual do Safari a `hidden="until-found"`: fontes em conflito.
- Quase toda a evidência é em inglês e sobre enciclopédias, comércio ou estudo, não sobre lore lido por prazer.
