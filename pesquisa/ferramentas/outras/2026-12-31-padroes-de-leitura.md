# Outras ferramentas: padrões de leitura para lore interligado

Pesquisa de 31/12/2026. Todas as fontes foram acessadas nessa data. O World Anvil tem arquivo próprio em `../world-anvil/`; o LegendKeeper, em `../legendkeeper/`.

## Pergunta

Que padrões de leitura distintivos existem em Kanka, Campfire, Obsidian Publish, Quartz, Chronica, Foundry, Amsel, Alkemion e afins? Quais resolvem "quem é esse mesmo?", "o que acontecia nessa época?", "por onde começo?" e "o que meu personagem saberia?"? E o que faz um site desses parecer genérico?

## Limite desta pesquisa

A rede da sessão bloqueia quase todos os sites. Cada fonte leva uma marca:

- **[lido]**: documentação oficial ou código lido direto no GitHub (Kanka, Quartz, parte do Obsidian Publish).
- **[trecho]**: só o resumo ou trecho devolvido pela busca.
- **[interpretação]**: conclusão minha.

Nenhuma tela foi vista.

## Conclusões

1. **Passar o mouse não resolve no celular.** O Quartz simplesmente esconde a prévia em tela estreita [lido, 3]. Tëthia precisa de um gesto de toque.
2. **A prévia por toque ajuda, mas não é milagre.** A Wikipédia testou uma folha inferior ao tocar no link, no site móvel, e **decidiu não lançar**: a retenção não mudou. Os aplicativos deles têm o recurso e a recepção é positiva [trecho, 8]. [interpretação] Em Tëthia o objetivo é entender uma frase sem se perder, não reter leitor; vale usar, com o link para a página sempre a um toque.
3. **Revelar conforme o avanço já existe em produtos reais.** Campfire libera extras por capítulo; wikis sem spoiler filtram pelo ponto em que o leitor está. É o padrão mais próximo de "o que meu personagem saberia?".
4. **Grafo global é enfeite; vizinhança é útil.** Usuários do Obsidian dizem que o global perde utilidade quando cresce e que o local ainda serve [trecho, 14]. Para o leitor, melhor ainda é a vizinhança escrita: "criou", "traiu", "é filho de". [interpretação]
5. **Nenhuma ferramenta pesquisada tem a narração como eixo.** Todas partem do verbete ou do painel. É o espaço aberto para Tëthia ser original. [interpretação]

## Padrões por ferramenta

### Kanka
- **Explorador de mapa em tela cheia.** Tocar no marcador abre um painel com descrição e prévia do verbete; a legenda é pesquisável e leva ao lugar sem procurar no mapa [lido, 1].
- **Página de conexões.** Ligações escritas à mão mais "relacionados" automáticos; o mapa visual é pago [lido, 1]. Na teia geral, clicar num verbete mostra a prévia sem sair da página [lido, 1].
- **Texto próprio para a dica do link**, no lugar do começo cortado do verbete [lido, 1].
- Linha do tempo em eras, declaradamente macro: "the broad strokes of an empire's history" [lido, 1].
- Plano grátis mostra anúncios; campanha premium os remove até para visitantes [lido, 1].

### Obsidian Publish
- **Páginas empilhadas:** os links abrem em painéis horizontais, como folhas sobre a mesa [trecho, 2]. O dono do site liga ou desliga isso, e também prévia, grafo, sumário e "quem cita esta página" [lido, 2].
- A busca dá preferência a nome, apelidos e títulos, depois ao texto [lido, 2]. Bom para nomes com trema e grafias alternativas.
- Ligação com as notas deslizantes de Andy Matuschak: a graça é ver de onde se veio [trecho, 13].

### Quartz (estático, sem servidor, o caso técnico mais próximo do nosso)
- **Grafo local** de um passo, e os nós **já visitados mudam de cor** [lido, 3].
- **Prévia rolável** do texto inteiro; escondida abaixo de 800 px [lido, 3].
- **Quem cita esta página**, com prévia [lido, 3].
- **Modo leitura**, que esconde as laterais [lido, 3].
- Busca que roda no navegador [lido, 3].
- [interpretação] A disposição padrão, árvore de pastas à esquerda, texto no meio, grafo à direita, é tão reconhecível quanto a do Fandom. Aproveitar os mecanismos, não a cara.

### Campfire
- **Extras por capítulo:** o autor escolhe em que capítulo cada personagem ou mapa se revela, e o leitor os desbloqueia lendo [trecho, 4]. A história conduz; o verbete acompanha.

### Chronica
- **Pequena linha do tempo dentro de cada perfil:** o personagem, lugar ou missão mostra só os acontecimentos ligados a ele [trecho, 5].

### Foundry
- **Marcador que abre uma página do diário**, e "ir ao marcador" no sentido inverso, do texto para o mapa [trecho, 6].
- **Saber que existe sem poder abrir:** com permissão limitada, o jogador vê o nome e a posição, mas não o conteúdo [trecho, 6].

### Alkemion Studio
- Quadro visual de nós, para **escrever** aventuras [trecho, 7]. Não achei modo de leitura. Pouco a aproveitar.

### Amsel Suite
- O mestre envia uma página da enciclopédia (Lore) aos jogadores por outro aplicativo (Scry) durante a sessão [trecho, 9]. O equivalente estático é um link curto e bom de mandar no grupo. [interpretação]

### Realm Works
- Caderno compartilhado que contém só o que já foi revelado aos jogadores [trecho, 10].

### Fora do RPG
- **Kindle X-Ray:** tocar num nome e ver quem é, com as menções no livro. Uma resenha alerta que as barras de aparição podem entregar quando alguém sai de cena [trecho, 11].
- **Wikis sem spoiler** (Without Spoilers, Thulr, SpoilerSafe.wiki): o leitor diz até onde leu e o resto some [trecho, 12].
- **Mapa narrado por rolagem** (ArcGIS StoryMaps, Mapbox): mapa fixo e texto que avança. No modelo do Mapbox, o texto se centraliza abaixo de 750 px. A Esri avisa que alguns formatos de mapa ficam difíceis em tela pequena [trecho, 15].

## Que padrão resolve o quê

Tudo nesta tabela é [interpretação] apoiada nos padrões acima.

| Pergunta do leitor | Padrão recomendado | Como fica no celular e sem servidor |
|---|---|---|
| **Quem é esse mesmo?** | Uma linha escrita para isso (Kanka, World Anvil), não o começo cortado do texto. De preferência relacional: "irmã de X; fechou o portão". | Toque abre folha inferior com a linha e "ler inteiro". Toque longo ou nova aba continuam normais. O HTML mantém o link comum. |
| **O que acontecia nessa época?** | Era como **lugar de leitura**: quem vivia, quem reinava, o que se contava. Mais a pequena linha do tempo no perfil (Chronica). | Lista vertical por era. Nada de faixa horizontal com zoom. |
| **Por onde começo?** | Uma única porta: um trecho narrado do mundo, cujos nomes já são caminhos. Depois, no máximo três trilhas. | Primeira tela com texto, não com grade de cartões. |
| **O que meu personagem saberia?** | Filtrar por ponto de vista ("sou de tal país, de tal casa") ou separar "o que se conta" de "o que se sabe". | Escolha guardada no aparelho. **Não esconde nada de verdade:** o arquivo é público. Segredo de mestre fica fora do repositório. |
| **De onde eu vim?** | Trilha do que foi lido e marca de visitado (Quartz, páginas empilhadas). | Uma linha "você veio de…". Painéis lado a lado só no computador. |

A coluna do personagem exige que cada página diga quem saberia aquilo. Se o texto de Tëthia não traz essa informação, ela teria de ser escrita pelo dono, nunca deduzida pelo site.

## O que faz um site desses parecer genérico

Lista de [interpretação], salvo onde há fonte.

1. **Abrir por tipo de coisa** (Personagens, Lugares, Deuses). É a organização do autor, e serve igual para qualquer mundo.
2. **Mesma moldura para tudo.** Um deus, uma guerra e uma casa saem com a mesma ficha.
3. **Ficha antes da história.** Altura e afiliação aparecem antes do motivo para se importar.
4. **Identidade só na pele.** Pergaminho, fonte gótica e dourado sobre a mesma grade. Teste útil: trocar os nomes; se o layout ainda servir para outro mundo, falta ideia.
5. **Mostrar todos os instrumentos ao mesmo tempo:** árvore, sumário, grafo, etiquetas, relacionados.
6. **Grafo global como atração de capa.**
7. **"Veja também" sem motivo.** Um link sem dizer a relação não ajuda a escolher.
8. **Muitos caminhos na entrada.** A própria World Anvil avisa que opção demais faz o leitor não escolher nenhuma [trecho, 16].
9. **Páginas vazias ou de uma linha com moldura de página cheia.** Com 147 páginas curtas, o risco é alto: várias ficariam melhor lidas em sequência.
10. **Recurso que só existe com mouse.**

## O que não foi verificado

- Aparência e uso real de qualquer dessas ferramentas.
- Leitura no celular em Kanka, Campfire, Chronica e Foundry. Páginas empilhadas no celular: não achei informação.
- Amsel Lore: linha do tempo, relações e visão do jogador. Alkemion: se o que é compartilhado é só leitura.
- Obsidian Publish esconder trechos: um pedido de janeiro de 2025 indica que não havia; não sei se mudou.
- Se Obsidian Portal segue ativo: um usuário diz que não, mas o blog publicou em 2026.
- Motivos detalhados da decisão da Wikipédia: a página não foi aberta. O teste foi com leitores anônimos por cerca de um mês, público bem diferente de um grupo de RPG.
- Não encontrei pesquisa com números sobre como jogadores leem wikis de campanha.

## Fontes

Acesso em 31/12/2026.

1. Kanka, documentação oficial [lido no [repositório](https://github.com/owlchester/kanka-docs)]: [mapa](https://github.com/owlchester/kanka-docs/blob/main/docs/entries/maps/explore.md), [conexões](https://github.com/owlchester/kanka-docs/blob/main/docs/features/connections.md), [relações](https://github.com/owlchester/kanka-docs/blob/main/docs/features/relations.md), [personagens (texto da dica)](https://github.com/owlchester/kanka-docs/blob/main/docs/entries/characters.md), [linhas do tempo](https://github.com/owlchester/kanka-docs/blob/main/docs/entries/timelines.md), [anúncios](https://github.com/owlchester/kanka-docs/blob/main/docs/articles/ads.md)
2. Obsidian Publish: [página do produto](https://obsidian.md/publish) [trecho]; [opções do site](https://github.com/obsidianmd/obsidian-help/blob/master/en/Obsidian%20Publish/Manage%20sites.md) e [limitações](https://github.com/obsidianmd/obsidian-help/blob/master/en/Obsidian%20Publish/Publish%20limitations.md) [lido]
3. Quartz 4 [lido]: [grafo](https://github.com/jackyzha0/quartz/blob/v4/docs/features/graph%20view.md), [prévias](https://github.com/jackyzha0/quartz/blob/v4/docs/features/popover%20previews.md), [estilo que as esconde no celular](https://github.com/jackyzha0/quartz/blob/v4/quartz/components/styles/popover.scss), [larguras](https://github.com/jackyzha0/quartz/blob/v4/docs/layout.md), [citações](https://github.com/jackyzha0/quartz/blob/v4/docs/features/backlinks.md), [modo leitura](https://github.com/jackyzha0/quartz/blob/v4/docs/features/reader%20mode.md), [busca](https://github.com/jackyzha0/quartz/blob/v4/docs/features/full-text%20search.md)
4. Campfire: [aplicativo de leitura](https://campfirewriting.com/reading-app) e [ficha na App Store](https://apps.apple.com/us/app/id6474176825) [trecho]
5. [Chronica, recursos](https://chronica.ventures/features) [trecho]
6. Foundry: [diário](https://foundryvtt.com/article/journal/) e [notas de mapa](https://foundryvtt.com/article/map-notes/) [trecho]
7. Alkemion Studio: [diretório Tabletopy](https://tools.tabletopy.com/alkemion) e [relato dos autores](https://therpgsite.com/pen-paper-roleplaying-games-rpgs-discussion/my-son-and-i-built-alkemion-studio-a-free-brainstorming-and-writing-application) [trecho]
8. [Wikimedia, Mobile page previews](https://www.mediawiki.org/wiki/Readers/Reader_Growth/Mobile_page_previews) [trecho]. Para o computador, [testes de 2016](https://www.mediawiki.org/wiki/Page_Previews/2016_A/B_Tests) apontaram mais páginas consultadas por sessão com a prévia ligada [trecho]
9. [Amsel Suite, capítulo II](https://www.backerkit.com/c/projects/ollam-technologies/amsel-suite-chapter-ii) [trecho]
10. [Realm Works, prévia no Gnome Stew](https://gnomestew.com/sneak-peek-realm-works/) [trecho]
11. Kindle X-Ray: [Wikipédia](https://en.wikipedia.org/wiki/X-Ray_(Amazon)) e [Android Authority](https://www.androidauthority.com/kindle-fictional-dictionaries-3603234/) [trecho; a busca não deixou claro qual das resenhas traz o alerta sobre spoiler]
12. [Thulr](https://thulr.co/about), [SpoilerSafe.wiki](https://spoilersafe.wiki/) [trecho]. "Without Spoilers" apareceu citado na busca, sem link próprio
13. [Fórum do Obsidian, painéis deslizantes](https://forum.obsidian.md/t/sliding-panes-andy-matuschak-mode-plugin/7652) e [texto do autor do plugin](https://forge.death.id.au/death.au/deathau.weblog.lol/blame/branch/main/weblog/CV.%20Portfolio/CV.05%20sliding-panes.md) [trecho]
14. [Fórum do Obsidian, para que serve o grafo](https://forum.obsidian.md/t/whats-the-point-of-the-graph-view-how-are-you-using-it/71316) [trecho]; há quem [defenda o grafo](https://forum.obsidian.md/t/you-all-say-the-graph-is-useless-let-me-show-you-how-to-use-it/116738)
15. [Mapbox, mapa narrado](https://www.mapbox.com/blog/how-to-build-a-scrollytelling-map) e [Esri, StoryMaps](https://www.esri.com/arcgis-blog/products/arcgis-storymaps/mapping/choreograph-your-maps-with-arcgis-storymaps) [trecho]
16. [World Anvil, dicas de página inicial](https://blog.worldanvil.com/worldanvil/tutorials/pro-tips/5-tips-to-create-the-best-world-anvil-homepage/) [trecho]
