# Wiki de Tëthia

Leia `README.md` para saber como a wiki é organizada, escrita e montada.

## Conteúdo

- Não invente lore. Tudo o que entra em `conteudo/` precisa vir de outro texto da wiki ou do autor. Se faltar informação, diga que falta ou pergunte.
- `origem: autor` é texto literal do autor: não corrija nem reescreva sem pedido, nem erros de português. Aponte o que achar.
- `origem: montada` é página reunida a partir de outros textos da wiki. Pode ser ajustada, desde que só diga o que eles dizem. Só troque para `autor` quando o autor escrever o texto.
- O repositório é público, e os leitores são os jogadores: nada de segredo de mestre nem dado pessoal, em nenhum arquivo ou commit.

## Montagem

- `docs/` é gerado e apagado a cada montagem. Mude `conteudo/`, `assets/`, `apresentacao.py` ou `montar.py`, nunca `docs/`.
- Depois de mudar qualquer um deles, rode `python3 montar.py` (dependências: `markdown` e `pyyaml`). A saída não pode ter a linha `Links sem página`: o programa termina sem erro mesmo com links quebrados.
- O aviso `Imagens que faltam` já existe, porque os arquivos não estão no repositório. Confira só se a sua mudança não acrescentou outras.
- Muitos leitores usam o celular: confira mudanças visuais também em tela estreita.

## Pesquisas

Toda pesquisa feita para este projeto fica salva em `pesquisa/`, organizada em subpastas. Não deixe resultado de pesquisa só na conversa.

Tëthia é um mundo de RPG de mesa: fantasia medieval, alta fantasia com poderes extremos (magos, conjuradores), com base em Tolkien. Toda pesquisa parte daí: D&D, Pathfinder, Savage Worlds, Draw Steel e parecidos. A referência de site que o autor deu é https://lucd20.github.io/divindra.

- Antes de pesquisar, veja em `pesquisa/LEIA-ME.md` se o assunto já foi coberto.
- Salve cada pesquisa na subpasta do assunto. Se nenhuma servir, crie outra e acrescente-a ao índice.
- Nome do arquivo: `AAAA-MM-DD-assunto.md`.
- Todo arquivo traz: a pergunta, as conclusões, as fontes com link e data de acesso, e o que não foi possível verificar.
- Separe o que a fonte diz do que é interpretação.
- Atualize o índice em `pesquisa/LEIA-ME.md`.

O repositório é público: não salve em `pesquisa/` segredo de mestre, dado pessoal nem cópia longa de texto ou imagem de terceiros.
