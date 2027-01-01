# LegendKeeper: como se navega e se lê

Pesquisa de 31/12/2026. Todas as fontes foram consultadas nessa data.

## Pergunta

Como o leitor se move e lê no LegendKeeper (LK), por que isso não parece wiki de fã, o que os usuários acham e o que serve a um site estático, só de leitura, sem mapa e muito lido no celular?

## Limite do método (leia antes)

**Nenhuma página foi aberta e nenhuma tela foi vista.** A rede da sessão bloqueou legendkeeper.com e alternativeto.net. O material veio do buscador, que devolve resumos e trechos das páginas. Por isso:

- O que está marcado **[Fonte]** é o que o buscador relatou da página citada, não uma leitura direta dela.
- O que está marcado **[Interpretação]** é nosso.
- Nada aqui descreve cores, fontes, espaçamento ou proporções reais. Antes de copiar algo visual, alguém precisa olhar o [projeto de exemplo][exemplo] num navegador.
- O buscador às vezes junta várias páginas num só resumo. Em dois casos a página exata foi deduzida por nós: o trilho do sumário (atribuído à 0.14) e o filtro da árvore por nome ou `#etiqueta` (atribuído à ajuda de busca).
- Várias fontes têm quatro anos ou mais. A interface foi refeita na versão 0.19 (24/06/2026), então detalhes anteriores podem ter mudado. A versão é indicada quando importa.

## Conclusões

1. **O gesto central é espiar sem sair do lugar.** Clicar num pino abre a página num painel ao lado do mapa. Passar o mouse sobre um link mostra uma prévia. O leitor só troca de página se quiser.
2. **A mesma coisa pode ter várias formas.** Um elemento pode reunir abas de texto, mapa e quadro. Isso veio de um problema real: separar mapa e página obrigava a criar dois itens para cada ideia.
3. **O mapa é um índice com lugar, não uma ilustração.** Sem mapa desenhado, o que se aproveita é a função: uma superfície do mundo em que se toca para abrir textos.
4. **O LK não é o oposto de uma wiki.** Tem árvore lateral, páginas, links, etiquetas e, desde 2026, caixa de ficha. Copiar sua estrutura de página nos levaria de volta ao que o dono rejeitou.
5. **O celular é o ponto fraco.** A leitura pública nasceu para funcionar nele, mas não achamos descrição da navegação em tela pequena nem prova de que seja boa. Não serve de modelo ali.
6. **Elogia-se a leveza; critica-se o custo e a falta de aplicativo.** A base independente é pequena.

## 1. Navegação e leitura, interação por interação

| Interação | O que o leitor vê e faz [Fonte] | Estado |
|---|---|---|
| Pino no mapa | Um clique abre a página num painel lateral, sem sair do mapa ([ajuda][peek]). Duplo clique ou shift+clique vai à página ([0.12][v012]). | O primeiro é ajuda atual; o segundo é de versão antiga |
| Painel de espiada | Tem abas e também mostra mapas e quadros ([0.12][v012]). A largura é ajustável ([0.12.0.1][v0121]). Mostra a barra lateral da página ([0.19][v019]). | Evoluiu entre versões |
| Mapas aninhados | Um mapa leva a outro, do continente à cripta; os marcos levam a páginas ([início][home]). | Atual |
| Zoom | Rótulos, regiões e camadas aparecem ou somem conforme a aproximação ([ferramenta de mapa][mapa], [Map Tools 2][mapa2]). | Atual |
| Regiões e caminhos | Áreas e linhas com rótulo; caminhos também podem levar a uma página ([ferramenta de mapa][mapa]). | Atual |
| Lista de itens do mapa | Fica num painel lateral. Clicar num nome desloca o mapa até o ponto ([0.7][v07]); a lista se filtra por tipo e etiqueta ([Map Tools 2][mapa2]). | Filtro é recente |
| Prévia de link | Pousar o cursor sobre um link mostra a página de destino ([ajuda][mencao]). A 0.14 encurtou a espera, pôs borda e impediu que a prévia cobrisse o texto ([0.14][v014]). | Atual |
| Links automáticos | O editor sinaliza de leve nomes de páginas existentes, e o autor confirma. `/autolink` varre a página toda ([LK 101][lk101], [ajuda][ajuda]). | Recurso de autor; o leitor vê só o link pronto |
| Abas de página | Dividem um assunto em partes, como lore, estatísticas e notas do mestre. Uma aba pode ser ocultada dos jogadores ([ajuda][abas]). | Atual |
| Sumário | Páginas com títulos ganham sumário automático ([ajuda][sumario]), num trilho no alto à direita ([0.14][v014]). | Atual; posição pode ter mudado |
| Árvore lateral | Mostra os elementos do projeto num só diretório ([0.12][v012]) e se filtra por nome ou `#etiqueta` ([ajuda][busca]). | Atual |
| Atalhos laterais | Páginas fixadas acima da árvore. Clicar numa **foca a árvore naquela parte do mundo** ([ajuda][atalhos]). | Atual |
| Busca | ⌘K ou Ctrl+K busca no mundo todo e salta para a página ([ajuda][busca]). Projetos públicos têm busca de texto integral desde a 0.19 ([0.19][v019]). | Atual |
| Retroligações | Lista as páginas que citam a atual e leva direto à aba da citação ([0.15.2.1][v0152]). Também aparece ao público desde a 0.19 ([0.19][v019]). | Atual |
| Índices | Blocos listam subpáginas ou páginas de uma etiqueta, com prévia nos links ([0.13.4.2][v0134]). | Atual |
| Quadros | Superfície livre com cartões de página, setas e notas, usada para árvores genealógicas e relações. Um cartão pode levar a outro quadro ([anúncio][quadros]). Se for grande o bastante, **mostra o próprio texto da página** ([ajuda][cartaotexto]). | Atual |
| Linha do tempo | Três vistas: lista ou crônica (sequência e ligação), Gantt (séculos, sobreposição, zoom de eras a dias) e calendário (dias) ([guia][tempo], [ajuda][tempoajuda]). Há grupos filtráveis, calendário próprio com eras e evento ligado a página. | Atual |
| Texto do evento | O guia técnico diz que o evento não tem descrição longa: o relato fica numa página ligada a ele ([guia de estilo][estilo]). A página de recursos fala em descrição formatada ([recursos][recursos]). | **Fontes divergem** |

### Segredos e visão do jogador

- **[Fonte]** Esconde-se uma página inteira ([ajuda][ocultar]), uma aba ([ajuda][abas]), um trecho ([ajuda][segredo]) ou um pino. A névoa cobre o mapa e seus itens até o mestre revelar ([Map Tools 2][mapa2]).
- **[Fonte]** A 0.19.0.1 corrigiu páginas ocultas que apareciam em índices e prévias ([changelog][v0191]).
- **[Interpretação]** Num site estático, "oculto" por CSS ou JavaScript continua legível no código. Segredo não pode ser publicado, nem no índice de busca. A falha do LK mostra que prévias e índices são o lugar típico do vazamento.

### Projetos públicos

- **[Fonte]** O autor liga "Public project" e copia o link. Quem recebe lê sem conta; o oculto continua oculto ([ajuda][publico]).
- **[Fonte]** A leitura pública surgiu na 0.13 num cliente novo, só de leitura, feito para celular e computador ([anúncio][multiverso]). Na 0.19 passou a usar a mesma interface do autor ([0.19][v019]).
- **[Interpretação]** O leitor recebe a ferramenta do autor sem os botões de edição. O nosso site pode ser melhor por ser feito só para quem lê.

## 2. Por que parece diferente de uma wiki de fã

### O que as fontes dizem

- A empresa define o produto como sem anúncios, sem formulários pesados e com escrita sem distração ([construção de mundos][mundos], [comparação com World Anvil][wa]).
- A equipe observou que nem usuários experientes entendiam que havia vários mapas, aninháveis e ligados a páginas. Quis juntar tudo numa árvore e depois adotou abas por elemento ([UX unificada][ux]).
- A própria empresa reconhece o problema da "página em branco": a limpeza esconde o que a ferramenta faz. Criou projetos de exemplo por isso ([exemplos][exemplos]).
- A caixa de ficha chegou na 0.19.1 ([changelog][v0191b]). Por padrão flutua à direita com 40% da largura ([referência][infobox]). O guia recomenda pôr nela o que se consulta de relance e deixar o texto longo no corpo ([guia de estilo][estilo]).

### Interpretação

| Aspecto | Wiki de fã | LK |
|---|---|---|
| Entrada | Portal com categorias | Um lugar do mundo: mapa, quadro ou página |
| Unidade | Artigo | Elemento com várias formas (texto, mapa, quadro) |
| Movimento | Troca de página a cada link | Espiada ao lado; o contexto permanece |
| Organização | Categorias por tipo | Aninhamento: isto fica dentro daquilo |
| Mapa e texto | Mapa como figura no artigo | Mapa como superfície; o texto surge dela |
| Moldura | Menus, caixas, anúncios, rodapés | Pouca, e recolhível |

A diferença está no **comportamento**, não na aparência da página. Trocar cores e fontes de um artigo com menu e ficha não a reproduz. Isso explica por que três propostas visuais diferentes podem ter parecido iguais ao dono.

## 3. O que os usuários dizem

### Elogios

- Fácil desde o começo e intuitivo; bons mapas com pinos ([Dungeon Goblin, anotações][dg1]). Modelos próprios e revelação gradual de pinos ([Dungeon Goblin, resenha de 2021][dg2]).
- "Sleek, fast, and gets out of the way"; uma pessoa valoriza deixar os jogadores passearem pelo mundo ([depoimentos][reviews]). **São escolhidos pela empresa.**
- Um mestre conta que os jogadores gostaram de ver um pino novo surgir no mapa já aberto ([West Marches][west], blog oficial).
- Comparativos destacam editor agradável e convidados sem custo ([Saga20][saga], [StormScape][storm]). **As duas empresas vendem produtos no mesmo mercado.**

### Críticas

- Falta aplicativo para celular ([Dungeon Goblin][dg1]). A resenha de 2021 também pedia busca simples e ícones mais claros ([resenha][dg2]); a busca atual pode ter resolvido parte disso.
- Não há plano gratuito para criar; custa US$ 9 por mês ou US$ 90 por ano ([Saga20][saga]). Isso não afeta nosso caso.
- Comunidade pequena e operação de uma só pessoa ([StormScape][storm]).
- O Sugggest mostra 3,8/5 em 29 avaliações, com queixas de lentidão, travamento e interface confusa ([Sugggest][sug]). **Confiabilidade baixa:** agregador sem autoria verificável, que lista falta de modo offline, contra o que a empresa e o Saga20 afirmam.

### Celular

- **[Fonte]** O FAQ diz que o site ainda não foi feito para celular ([FAQ][faq]), mas é antigo. A leitura pública por celular veio depois ([0.13][v013]).
- **[Fonte]** A 0.14.0.7 trocou o "muro" que barrava celulares no aplicativo principal por um aviso mais claro ([changelog][v0147]).
- **[Fonte]** O plano para a versão 1.0 ainda listava suporte a celular para a maioria das telas ([rumo à 1.0][v1]).
- **Não achamos** relato de jogador lendo no celular após a 0.19.
- **[Interpretação]** Prévia ao pousar o cursor, duplo clique e painel lateral largo dependem de mouse e tela grande. Precisam de equivalente de toque.

## 4. Mundos feitos no LK

Vimos descrições, não os mundos.

| Mundo | O que há de útil |
|---|---|
| [Corvus Canticum's Natural History][exemplos] (oficial) | **O mais próximo do nosso caso.** Enciclopédia de plantas fantásticas inspirada em Plínio, o Velho, com arte em domínio público. Usa o atlas para algo que não é geografia. A forma nasce de um objeto do mundo: um livro antigo. |
| [Questing in Selenia][exemplos] (oficial) | Semente de campanha que reúne cenário, mapas e aventura no mesmo projeto. |
| [Campanha West Marches de DMRawlings][west] | Sete pastas: introdução, recursos, locais, habitantes, personagens, códice e área do mestre. Os locais seguem o espaço: mapa, hexágono, ponto de interesse. Páginas incompletas levam uma etiqueta de esboço. |
| Evrus, Quest in Brinusk e Jewel Cities of Talavaar ([início][home]) | Vitrine da comunidade. Não confirmamos se são públicos nem como são por dentro. |

## 5. O que levar para Tëthia

Tudo nesta seção é interpretação.

### Serve a um site estático

1. **Espiada ao tocar.** Um nome citado abre um cartão com a primeira frase e "ir à página". No computador, painel ao lado; no celular, folha que sobe de baixo. Fechar devolve ao mesmo ponto. O texto da prévia é gerado na montagem do site. Sem JavaScript, o link comum funciona.
2. **Uma superfície do mundo como entrada.** Não um mapa falso: um quadro de relações, uma linha das eras ou outra forma tirada do texto. Tocar num ponto abre a leitura sem sair dela.
3. **Eras como caminho.** A vista de crônica cabe bem no celular porque é vertical. O evento fica curto e leva à página. A vista Gantt pede tela larga.
4. **Foco numa parte do mundo.** Ao entrar num país ou casa, a navegação mostra só o que o cerca, em vez das 147 páginas.
5. **"Quem fala disto".** Retroligações calculadas na montagem, de preferência com a frase da citação. A frase é adição nossa; não a vimos no LK.
6. **Páginas curtas lidas em sequência ou abertas no lugar.** Como o cartão grande do quadro, que mostra o próprio texto.
7. **Busca acessível de qualquer ponto**, com botão visível no celular. O índice vai pronto num arquivo.
8. **Links automáticos na montagem, com revisão humana.** Marcar tudo gera ruído e erros com nomes repetidos.

### Não faz sentido aqui

- Permissões, névoa, revelar ao vivo, colaboração, conversa, histórico, dados e modelos: dependem de editor, conta ou servidor.
- Atlas, zoom por camada, regiões e caminhos: dependem de mapa desenhado. Inventar um criaria geografia que o autor não escreveu.
- Quadro infinito de arrastar no celular: disputa o gesto com a rolagem. Uma versão fixa ou em lista é mais segura.
- Calendário por dia: só com datas nesse nível no texto original.
- Árvore lateral completa e caixa de ficha: existem no LK, mas repetem o que o dono rejeitou.
- Abas em páginas curtas: escondem pouco texto atrás de mais um toque.

### Recomendação

Tomar do LK a regra **"o leitor nunca perde o lugar"** e não a tela dele. A lição de Corvus Canticum completa: a forma deve vir de algo que exista em Tëthia e do modo de narrar do autor. Qual forma é essa depende da comparação com os textos, que esta pesquisa não fez.

## O que não foi verificado

- Aparência real de qualquer tela, inclusive no computador.
- Leitura pública no celular depois da 0.19: menu, painel, prévia ao toque, mapas e quadros.
- O que o jogador vê primeiro ao abrir um projeto público, e se há trilha de localização, "anterior/próxima" ou histórico.
- Se duplo clique no pino e largura ajustável continuam após a reforma da 0.19.
- Se a prévia por cursor funciona igual na visão pública. Só há indício na correção da 0.19.0.1.
- Se links públicos podem apontar para uma página isolada e se buscadores os indexam. Um [texto antigo][multiverso] e a [0.13][v013] divergem sobre a indexação.
- Reddit: o buscador não tem acesso. Não há aqui opinião vinda de lá.
- Vídeos: achamos só descrições, como [este comparativo de 2026][video]. Não vimos o conteúdo.
- Mundos públicos da comunidade: nenhum foi aberto.

**Próximo passo sugerido:** abrir o [projeto de exemplo][exemplo] e a página de Corvus Canticum num celular e num computador, por dez minutos, e corrigir este arquivo.

## Fontes

Acesso em 31/12/2026, sempre por resumo ou trecho do buscador.

**Oficiais:** [início][home] · [recursos][recursos] · [ajuda][ajuda] · [LK 101][lk101] · [espiar do mapa][peek] · [menções][mencao] · [abas][abas] · [sumário][sumario] · [busca][busca] · [atalhos][atalhos] · [ocultar páginas][ocultar] · [segredos][segredo] · [projeto público][publico] · [texto no quadro][cartaotexto] · [linha do tempo, ajuda][tempoajuda] · [linha do tempo, guia][tempo] · [mapa novo][mapa] · [Map Tools 2][mapa2] · [quadros][quadros] · [mundos públicos][multiverso] · [UX unificada][ux] · [construção de mundos][mundos] · [contra World Anvil][wa] · [exemplos][exemplos] · [projeto de exemplo][exemplo] · [West Marches][west] · [depoimentos][reviews] · [FAQ][faq] · [rumo à 1.0][v1] · [guia de estilo][estilo] · [referência da ficha][infobox]

**Changelog:** [0.7][v07] · [0.12][v012] · [0.12.0.1][v0121] · [0.13][v013] · [0.13.4.2][v0134] · [0.14][v014] · [0.14.0.7][v0147] · [0.15.2.1][v0152] · [0.19][v019] · [0.19.0.1][v0191] · [0.19.1][v0191b]

**Terceiros:** [Dungeon Goblin, anotações][dg1] · [Dungeon Goblin, resenha][dg2] · [Saga20][saga] · [StormScape][storm] · [Sugggest][sug] · [vídeo comparativo][video]

[home]: https://www.legendkeeper.com/
[recursos]: https://www.legendkeeper.com/features/
[ajuda]: https://www.legendkeeper.com/help/
[lk101]: https://www.legendkeeper.com/legendkeeper-101-the-basics-beyond/
[peek]: https://www.legendkeeper.com/help/how-to-preview-a-page-from-a-map-in-legendkeeper/
[mencao]: https://www.legendkeeper.com/help/how-to-link-pages-with-mentions-in-legendkeeper/
[abas]: https://www.legendkeeper.com/help/how-to-use-page-tabs-in-legendkeeper/
[sumario]: https://www.legendkeeper.com/help/how-to-use-the-table-of-contents-in-legendkeeper/
[busca]: https://www.legendkeeper.com/help/how-to-search-your-world-in-legendkeeper/
[atalhos]: https://www.legendkeeper.com/help/how-to-add-sidebar-shortcuts-in-legendkeeper/
[ocultar]: https://www.legendkeeper.com/help/how-to-hide-pages-from-players-in-legendkeeper/
[segredo]: https://www.legendkeeper.com/help/how-to-add-gm-only-secrets-to-a-page-in-legendkeeper/
[publico]: https://www.legendkeeper.com/help/how-to-make-a-legendkeeper-project-public/
[cartaotexto]: https://www.legendkeeper.com/help/how-to-show-a-page-s-text-on-a-board-in-legendkeeper/
[tempoajuda]: https://www.legendkeeper.com/help/how-to-use-the-timeline-view-in-legendkeeper/
[tempo]: https://www.legendkeeper.com/how-to-use-legendkeepers-timeline-feature/
[mapa]: https://www.legendkeeper.com/the-new-legendkeeper-map-tool-is-here/
[mapa2]: https://www.legendkeeper.com/map-tools-vol-2/
[quadros]: https://www.legendkeeper.com/boards-announcement/
[multiverso]: https://www.legendkeeper.com/open-the-gates-of-the-multiverse/
[ux]: https://www.legendkeeper.com/progress-on-the-new-unified-ux/
[mundos]: https://www.legendkeeper.com/features-worldbuilding/
[wa]: https://www.legendkeeper.com/world-anvil-alternative/
[exemplos]: https://www.legendkeeper.com/example-projects/
[exemplo]: https://www.legendkeeper.com/example-project/
[west]: https://www.legendkeeper.com/how-to-run-a-west-marches-campaign/
[reviews]: https://www.legendkeeper.com/reviews/
[faq]: https://www.legendkeeper.com/faq/
[v1]: https://www.legendkeeper.com/dev-update-the-road-to-1-0/
[estilo]: https://www.legendkeeper.com/developers/style/
[infobox]: https://www.legendkeeper.com/developers/sdk/functions/blocks.infobox.html
[v07]: https://www.legendkeeper.com/changelog/legendkeeper-0-7-0-0-fates/
[v012]: https://www.legendkeeper.com/changelog/legendkeeper-0-12-0-0/
[v0121]: https://www.legendkeeper.com/legendkeeper-0-12-0-1/
[v013]: https://www.legendkeeper.com/changelog/legendkeeper-0-13-0-0/
[v0134]: https://www.legendkeeper.com/changelog/legendkeeper-0-13-4-2/
[v014]: https://www.legendkeeper.com/changelog/legendkeeper-0-14-0-0/
[v0147]: https://www.legendkeeper.com/changelog/legendkeeper-0-14-0-7/
[v0152]: https://www.legendkeeper.com/changelog/legendkeeper-0-15-2-1/
[v019]: https://www.legendkeeper.com/changelog/legendkeeper-0-19-0-0-2/
[v0191]: https://www.legendkeeper.com/changelog/legendkeeper-0-19-0-1/
[v0191b]: https://www.legendkeeper.com/changelog/legendkeeper-0-19-1/
[dg1]: https://dungeongoblin.com/blog/dndnoteapps
[dg2]: https://dungeongoblin.com/blog/legendkeeper2021review
[saga]: https://saga20.com/blog/world-anvil-vs-kanka-vs-legendkeeper/
[storm]: https://stormscape.app/blog/world-anvil-vs-legendkeeper-vs-kanka-vs-stormscape
[sug]: https://sugggest.com/software/legendkeeper
[video]: https://www.youtube.com/watch?v=AtGnZpOr5a8
