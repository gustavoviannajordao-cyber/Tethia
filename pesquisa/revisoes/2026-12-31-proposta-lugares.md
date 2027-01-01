# Revisão da proposta Lugares

Revisão independente de 31/12/2026 da [proposta](../propostas/2026-12-31-lugares.md), de `base.html` e de `montar.py`.

**Pergunta:** o protótipo é fiel aos textos, funciona no celular e só serve a Tëthia?

**Conclusão:** ainda não está pronto para mostrar como fiel. A entrada tem identidade própria, mas há erros de fato, o rótulo de tempo foi inventado em dezenas de páginas, e a página de leitura ainda é de wiki.

**[Texto]** é o que está em `conteudo/`. **[Medido]** saiu do Chromium. **[Juízo]** é interpretação. "Linha" é a de `base.html`, salvo indicação.

## Grave

### 1. O título da entrada é falso (linha 79)

"Os deuses se foram." [Texto] O pacto "tirou **quase todos** os Deuses do mundo" (`Eras/Primeira Era.md`). "Nem todos partiram": Pathys e Hëllia ficaram, Makravios estava preso, Elpízio e Dorika já tinham morrido (`Magias/Pacto Celestial.md`). A própria página mostra Pathys e Hëllia.

**Correção:** "Quase todos os deuses se foram. Cada lugar respondeu de um jeito."

### 2. O tempo de cada página é afirmado sem base (`montar.py`, linhas 9 a 14)

`lado()` decide pela categoria, não pelo texto, e o site mostra o resultado como fato ("Depois do pacto").

| Erro | Páginas | O que o texto diz |
| --- | --- | --- |
| Está em "depois", deve ser **ambos** | Richard, Robert, Margareth, Rosemary, Kevyn, Rosalind | Richard nasceu 30 anos antes do pacto e Robert é dois anos mais novo; Margareth casou antes; Rosemary "era uma jovem duquesa" quando Zöh a escolheu; Kevyn sobreviveu ao massacre do fim da era; Rosalind é "veterana das guerras" |
| Idem | Foundrock, Grão-Ducado dos Fatewill, Ignosi, Domínio dos Firewoods | "Fundada diretamente pelos deuses"; "por séculos"; Êstratos e Zöh moraram em Ignosi; "séculos de estudo" |
| Idem, por inferência forte | Nicholas, Tayland, William Spring, Protetores, Pagísia, Áuria, Eósia, Cassandra, Oswin, Dollores, Melodessa, Eireneia, Sparkridge | Êstratos deu relíquias a protetores e regiões que já existiam; Cassandra foi nomeada após a morte do antigo líder na batalha final; Oswin tem cerca de 61 anos; a mãe de Dollores deixou o mundo há 13; as cidades têm tradição antiga ou antigo líder |
| Está em "depois", mas é de **antes** ou sem data | Elariel, Yumiko, Maturar, Rebecca | Elariel é criação e esposa de Elpízio, morto 10 anos antes; Yumiko é criação de Tëchnos. Nada situa Maturar ou Rebecca depois |
| Está em "depois", mas **o texto não diz** | Okhios, Natsumi, Satou, Takase, Rockslide, Leafall, Summerby, Riverbath, Rivershore, Thornbury, Brightwoods, Jackpot, feudos Draketail, Spring e Willpriet, Edran, Cedric, Alaric, Berrin, George, Alice | Okhios: "Sua história ainda não foi contada". O resto descreve o presente, não a origem |
| Está em "antes", deve ser **ambos** | Makravios | "Seu selo nunca foi quebrado": continua lá. A entrada o põe abaixo da linha |
| Está em "ambos", mas só narra o **depois** | Casselia, Awakening, Anjos, Midnight, Coldgrave | Casselia foi deixada para depois do pacto; as outras só têm fatos da Primeira Era ou sem data |
| Está em "ambos", mas é de **antes** | Santos | Guerras da Era Mitológica |
| Está em "ambos" sem data no texto | Estratianos, Pós-vida, Alabaster, Moonlight, Posthomos, Alquimia, Anões, Khenras, Minotauros, Gnomos | Nada fala dos dois lados do pacto |

As demais não contradizem o texto. Sekmeth, Schiëlla, Zöh e Ágrios em "antes" são aceitáveis, embora contem o que deixaram.

**Correção:** trocar a regra por uma lista conferida, com um quarto estado `sem`: fundo neutro e nenhuma frase. O padrão deve ser `sem`, nunca `depois`.

### 3. Blestemyr conta um estado que já passou (linha 89)

"Ficou no mundo, mas sem corpo", numa página que promete "agora, no ano 13". [Texto] O ritual terminou: "Hëllia veio ao mundo como embrião" (`Magias/Ritual da volta de Hëllia.md`) e "está para nascer como filha" de Vladmir e Jade (`Deuses/Hëllia.md`).

**Correção:** "Ficou no mundo sem corpo. Agora está para nascer como filha de [[Vladmir Blackblood]] e [[Jade Moonlight]]. Nobres [[Vampiros|vampiros]] governam o país. Um torneio, a [[Disputa pela coroa de Blestemyr]], vai decidir o sucessor dela."

### 4. Natsumi foi posta depois do pacto (linha 87)

[Texto] Ela governou "depois que o país se fechou", o que segue a tomada de Alkahira. Nada diz de que lado do pacto. Também some quem "reinava em seu lugar, na maior parte do tempo": Satou e Takase (`Países/Paradai.md`).

**Correção:** "Antes deles, a Shogun [[Natsumi Oukanoiyama]] governou por muitos anos, mas quem mais reinava eram [[Satou Hideo]] e [[Takase Hideo]]. O texto não diz se isso começou antes do pacto."

### 5. No celular, a resposta aparece longe do toque (linha 128)

[Medido] Em Wynnia, a glosa abre depois dos dez. A 390 px, tocar em Sebastian a abre 409 px abaixo e o nome sai da tela; a 1280 px, 305 px. Nos quatro protetores, 248 e 368 px.

**Correção:** inserir a glosa logo após o item tocado, com `grid-column:1/-1`, e `grid-auto-flow:dense` em `.dez`. Em `.quatro`, pôr a glosa no centro ou logo abaixo do nome.

### 6. "Voltar" se quebra ao revisitar (linhas 112, 117, 118)

[Medido] Lugares → Ignosi → Melodessa → Ignosi abre Ignosi em 2335 px (celular) ou 1251 px, no meio do texto. O link passa a dizer "Voltar a Lugares" e Melodessa some da trilha. Além disso, depois do link "Voltar", o botão voltar do navegador leva de novo à página deixada.

**Correção:** guardar índice e rolagem em `history.state`. Link normal abre no topo. "Voltar a X" chama `history.back()`.

## Média

7. **Riscado sem explicação (linhas 83, 85, 86).** O mesmo risco cobre Elpízio (morto), Alexander e Dener (mortos), Nathaliya (ressuscitada, viva) e o Escolhido (derrotado). As glosas de Elpízio e Dener não dizem que morreram. **Correção:** palavra curta ao lado: "morto por Nathaliya", "morto como traidor", "traiu o país", "morto por Sekmeth e Dorika". Isso também resolve o leitor de tela.
8. **Vaga de Nathaliya vazia (linha 83).** Parece que ninguém a ocupa; o texto não diz. **Correção:** "Sucessor ainda não contado".
9. **Contagem: "Cerca de 2.800 anos" (linha 94)** parece a data dos panteões. [Texto] "Data incerta" (`Eras/Linha do Tempo.md`). **Correção:** usar "Data incerta" e apagar "Os textos não dizem quando".
10. **Contagem omite o torneio e as eras (linhas 100 a 102).** O torneio é do ano 13 (`Eras/Disputa pela coroa de Blestemyr.md`). **Correção:** acrescentar "Em Blestemyr, a [[Disputa pela coroa de Blestemyr]] está para começar" e, no pacto, "Acaba a [[Era Mitológica]] e começa a [[Primeira Era]]".
11. **"Êstratos não foi claro" (linha 80).** [Texto] "não foi **tão** claro". Falta também que Richard se proclamou sucessor (`Conceitos/Escolhidos.md`).
12. **O quadro de relações sumiu (`montar.py`, linha 28).** Deuses e Okhios apontam para "Relação dos deuses", e o link leva a Lugares. **Correção:** criar uma vista com as relações em texto.
13. **Laços só de um lado (`montar.py`, linhas 20 a 24).** Verbos e direções conferem com o quadro: 38 de 39, com a exclusão declarada de Schiëlla e Casselious. Mas Zöh só mostra "mãe de Elpízio", sem pais nem marido; Hëllia não mostra Sekmeth nem Casselious; Dollores, Yumiko e Elariel não mostram nada. **Correção:** gerar o inverso ("filha de", "morto por", "criada por"); não inverter "apaixonado por" como recíproco.
14. **A ficha caiu, e com ela fatos.** A página de Edran não diz mais que ele é barão nem que governa Brightwoods. Leafall, Summerby, Riverbath e Rivershore perderam "Senhor: ainda não definido". **Correção:** mostrar como frase o que só existe na ficha.
15. **Legenda sem imagem.** Êstratos exibe "Figura: O Deus Êstratos no jardim…" sem figura. Esconder até a imagem chegar.
16. **Vermelho sobre vermelho (linhas 11 e 56).** No bloco do pacto, em Contagem, o link aberto e o foco do teclado têm a cor do fundo, contraste 1:1. **Correção:** em `.grave`, foco escuro e `a.aberta` com fundo `#14090a` e texto `#f5e4e2`.
17. **Cidades são difíceis de achar.** [Medido] Melodessa custa 4 toques e cerca de 2.500 px de rolagem, e só para quem já sabe que fica em Ignosi. Buscar "cidade" dá zero resultados. **Correção:** busca também por glosa e categoria; em cada protetor, "8 cidades" ou os nomes delas.

### Glosas a trocar

| Problema | Páginas |
| --- | --- |
| Cortada ou sem sentido | Alquimia ("de formas diferentes: Os Firewood também"), Anjos ("as duas filhas de Hëllia: São os anjos"), Humanos (termina em "deram origem a eles:"), Imortalidade (anuncia três tipos e dá um, em 90 palavras) |
| Longa demais | Zöh |
| Engana ou esconde o principal | Pacto Celestial (não diz que levou os deuses, e é a linha do site), Foundrock (parece ainda governada pelos deuses), William Paleriver (para em "fingia ser aliado"), Elpízio e Dorika (não dizem que morreram), Blackblood (não diz que traíram), Dollores (não diz que está presa) |
| Não responde quem é ou quem governa | Wynnia, Terras de Êstratos, Alkahira, Kyrarchia, Paradai, Edran, Melissa (não diz que é Maga Santa) |

**Correção:** glosas revistas à mão para estas páginas, só com frases do texto.

## Leve

18. **Alvos de toque.** Pagísia, Áuria, Ignosi e Eósia têm 23 px de altura; Alexander, Dener e Nathaliya também, colados aos nomes de baixo. Dar `display:inline-block` e 44 px de altura, ou ao menos 24.
19. **Leitor de tela.** A árvore de acessibilidade não anuncia riscado, contorno nem posição na linha. "Sekmeth" aparece duas vezes igual. Os 11 lugares não têm título. **Correção:** `h2` em cada lugar, "Antes do pacto" e "Depois do pacto" em texto oculto, e o item 7.
20. **Teclado.** Tudo abre e a glosa vem em seguida, mas Esc não fecha e, ao abrir um texto, o foco cai no corpo da página. Focar o `h1`.
21. **Busca.** "Lolla" funciona; Enter não abre o resultado. "Thech" e "sophie helia" não acham nada.
22. **Nomes** tem 18.445 px no celular, cerca de 22 telas, sem atalho por letra.
23. **Contorno de Hëllia:** 3,57:1 no claro e 4,40:1 no vinho. Passa para letra grande, mas some onde cruza a linha da mesma cor.
24. **Letra grande.** A proposta diz "uma frase só"; o código usa até 60 palavras. Alexander, com três frases, vira cartaz.

## Identidade [juízo]

- **A entrada passa no teste da troca.** Pathys atravessando, as duas Sekmeth e os quatro pontos quebram com outros nomes.
- **A leitura não passa.** Título, texto, "Laços" e "Também aparece em" é a mesma moldura em 146 páginas. "Também aparece em" é o "páginas afluentes" de uma wiki. Troque os nomes e serve a qualquer mundo.
- **A narração quase não muda a forma.** A comparação achou ao menos cinco vozes; o código distingue só curto e longo. Crônica, retrato e trama ficam iguais.
- **Não se explicam sozinhos:** o contorno de Hëllia, a faixa grossa de Makravios (é o selo), o risco e as vagas de Wynnia. No celular, o "centro vazio" dos protetores desaparece: Tayland e Richard ficam lado a lado.
- **Três lugares seguidos com "Ainda não contado"** voltam a ser cartões iguais.

## O que passou

- Quem substituiu quem: Kevyn no lugar dos Blackblood, Melissa no de Dener, Feyla no do Escolhido.
- "Deixou dez", "Zöh escolheu com clareza", "Jeremias, oficialmente", e as frases de Gapísia, Alkahira, Kyrarchia e Continente Negro.
- Posições: Pagísia ao norte, Áuria a oeste, Ignosi a leste, Eósia ao sul.
- Datas da Contagem: 3.000, 200, 90, 30, 10 e 13.
- Quem governa Wynnia: respondido na entrada, sem toque. Quem é Lolla: Nomes, digitar, ler.
- Voltar três vezes pelo navegador, sem revisitar página, devolve o ponto certo.
- Contraste: texto 14,5 e 14,7; riscados 6,8 e 8,6; texto sobre vermelho 4,75. O texto de exemplo da busca, 3,99, fica abaixo de 4,5.
- Sem rolagem lateral na entrada a 320 e 640 px; nenhum erro de página nos percursos.
- O protótipo revisado é igual ao que `montar.py` gera hoje.

## Não verificado

- Aparelhos reais, Safari, Firefox, leitor de tela real e pessoas usando.
- Intenção do autor onde o texto cala: as datas "por inferência forte" precisam dele.
- As cinco vozes em cada página; só se comparou o que o código distingue.

## Fontes

Arquivos deste repositório, lidos em 31/12/2026: [`conteudo/`](../../conteudo/), [quadro](<../../conteudo/Conceitos/Relação dos deuses.canvas>), [proposta](../propostas/2026-12-31-lugares.md), [`base.html`](../propostas/lugares/base.html), [`montar.py`](../propostas/lugares/montar.py) e [comparação](../comparacao/2026-12-31-pesquisa-e-textos.md). Nenhuma fonte externa.

## Segunda conferência

Feita na virada de 31/12/2026 para 01/01/2027, sobre a versão corrigida. As linhas de código citadas acima são da primeira versão.

**Conclusão:** os erros graves da entrada foram corrigidos e nenhum texto do autor se perdeu. Ainda há erros no que foi criado agora: frases soltas que enganam, passos que não são passos e três glosas.

### Itens 1 a 24

| Situação | Itens |
| --- | --- |
| Corrigido | 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 16, 17, 18, 20, 22, 24 |
| Parcial | 2 (Sunfyre, Magia, Demônios), 12 (falta Okhios e a divergência), 14 (Edran), 19 (rótulos ocultos), 21 ("Thech" e "sophie helia" seguem sem achar) |
| Mantido, aceitável | 23 (o contorno ainda some na linha; o texto ao lado agora explica) |

Na 5, a glosa dos protetores fica entre leste e sul: 193 px abaixo de Nicholas a 390 px e acima de William. O nome tocado continua à vista. Das glosas da primeira conferência, só a de Edran continua ruim.

### O que ainda precisa mudar

1. **"O que os outros textos dizem" cola frases.** O corte não vê maiúscula logo após o marcador. São seis casos: Hëllia, Pathys e Zöh (em Pacto Celestial), Makravios (em Schiëlla), Vladmir (em Ritual) e Richard (em Escolhidos). A página de Hëllia traz a frase sobre Pathys. **Correção:** em `frases`, usar `(?=\u0001?[A-ZÁÉÊÍÓÚÂÔ])`.
2. **Frases que não se sustentam ou enganam.** O nome embaixo é o da página, não o do sujeito.

   | Página | Frase | Problema |
   | --- | --- | --- |
   | Dollores | "O clone **dela** foi morto por Dollores" (Guerra Civil) | É o clone de Nathaliya; é a primeira frase da lista |
   | Zöh, Magia Vital | "Para isso, perverteu a Magia Vital de Zöh" (Vampiros) | Foi Hëllia |
   | Continente Negro, Demônios | "Que, logo em seguida, se ocupou de selar o Makravios…" (Era Mitológica) | Foi Êstratos |
   | Era Mitológica | "Sendo que alguns foram estabelecidos…" (Deuses) | Fala dos relacionamentos |
   | Fellos, Schiëlla | "Do qual Êstratos se tornou principal figura…" (Êstratos) | "Do qual" é o Panteão Luminoso |
   | Pacto Celestial | "Os dois o mataram…" (Elpízio), "Os dois mataram Elpízio…" (Sekmeth, Dorika) | Não diz quem |
   | Dollores, Rebecca | "Com ela, teve duas filhas…" (Casselious) | "Ela" é Schiëlla |
   | Deuses, Nações, Hëllia, Tëchnos, Elfos, Ignosi | seis frases que terminam em dois-pontos | Anunciam uma lista que não vem |
   | Ryland e Sophie | "Sophie Hëllia: Ryland" (Disputa) | Sem "times conhecidos", não diz nada |

   Seis citações são só o próprio nome. **Correção:** tirar todas essas frases e deixar a página em "Citado também em". O nome da página deve vir antes da frase, para que "Seu culto segue vivo" se leia como de Elpízio.
3. **TRAMA marca como passo o que não é.** No Ritual, as bolinhas ficam na apresentação e no desfecho, e os quatro passos do autor ficam sem marca. A Disputa tem o mesmo defeito. Casselious, Vladmir, Jade e Natsumi são retratos, sem sequência. Jeremias e Nathaliya começam pelo fim ("Antes disso…"). A Guerra Civil conta o desfecho antes de "Logo no início". **Correção:** manter só Alkahira, Kyrarchia, Paradai, Blackblood, Sunfyre, Kevyn, William Paleriver e Dollores. No Ritual, marcar os `ol>li`, não os parágrafos.
4. **FECHO.** Em Eireneia, a frase destacada fala de Alaric ("ele consolidou Eireneia") e perde o sujeito. A do Grão-Ducado é informação, não frase de efeito. **Correção:** tirar as duas. No Domínio dos Firewoods, falta pontuação na frase original ("da força é sua natural evolução"), e a letra grande a expõe: avisar o autor, sem corrigir.
5. **Glosas.**
   - Hëllia não diz quem ela é: "Deusa do Panteão Temido e criadora de Blestemyr. Ficou no mundo sem corpo e agora está para nascer como filha de Vladmir Blackblood e Jade Moonlight."
   - Áuria perdeu o título: "…governada por Tayland Lee, o Protetor do Outono."
   - Edran: "Barão que governa Brightwoods, de postura ereta e olhar severo."
   - As outras 24 escritas à mão conferem com os textos.
6. **Edran.** A página mostra "Título: Barão", mas não que ele governa: o filtro da ficha descarta "Governa: Brightwoods" porque a palavra Brightwoods já aparece no texto. **Correção:** mostrar sempre "Governa" quando o texto não tiver "govern", "senhor" ou "soberan".
7. **Tempo.** Sunfyre está em ANTES, mas a casa existe hoje e Kevyn recuperou a posição: AMBOS. Magia: "continua funcionando na Primeira Era como antes": AMBOS. Demônios, selados ao fim da era com Makravios: AMBOS, como ele.
8. **Relação dos deuses** omite sem avisar Okhios, que está no quadro, e o laço "Schiëlla criou Casselious". **Correção:** acrescentar "Okhios: ainda sem ligação." e deixar a divergência para o autor decidir.
9. **Contagem** perdeu uma informação da tabela: Nathaliya foi ressuscitada **por Hëllia**. O resto está lá. Buscar "linha do tempo" em Nomes não acha nada.
10. **Leitor de tela.** "Antes do pacto:" vem antes do nome do país; deve vir depois do `h2`. Uranos, Campeverde e Montanhas Infinitas não recebem "Depois do pacto:".

### O que passou

- Comparação palavra por palavra de 146 páginas com `conteudo/`: a única diferença é a legenda de Êstratos.
- Laços dos dois lados: verbo e direção certos em todas as páginas.
- A 390 e 1280 px: 147 páginas sem rolagem lateral e sem link quebrado; nenhum erro de script.
- Reabrir uma página começa no topo. Três "Voltar" seguidos, avançar e recarregar funcionam. Esc fecha e devolve o foco. Enter abre o resultado da busca.
- Melodessa: dois toques a partir da entrada.

### Não verificado

- Os mesmos limites da primeira conferência: aparelhos, outros navegadores, leitor de tela real e pessoas.
