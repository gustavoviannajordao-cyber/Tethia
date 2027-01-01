# Wiki de Tëthia

Tëthia é um mundo de RPG. Segundo as tradições, os deuses desceram até ele, criaram as raças e as nações e o governaram por três milênios: a Era Mitológica. Ela terminou com o Pacto Celestial, que levou embora a maioria dos deuses e deixou os Escolhidos no lugar deles. A história está agora no ano 13 da Primeira Era.

Este repositório guarda os textos do mundo e o programa que os transforma em um site de leitura.

## Situação atual

- O site ainda não foi publicado. Por enquanto, só dá para vê-lo montando no computador.
- O layout é o Livro, escolhido pelo autor em 2027-01-01: abertura ilustrada, folha de pergaminho e ficha ao lado.
- As ilustrações e os símbolos dos deuses são provisórios. A legenda avisa quando a paisagem é imaginada.
- Algumas páginas citam imagens que ainda não estão no repositório. O site é montado sem elas.

## Organização

| Caminho | O que guarda |
| --- | --- |
| `conteudo/` | Os textos, em Markdown do Obsidian |
| `montar.py` | O programa que gera o site |
| `apresentacao.py` | Como cada página aparece: capítulo, ilustração, símbolo, tempo e resumo |
| `assets/` | O CSS, o JavaScript e as ilustrações (`vistas/`) do site |
| `ferramentas/vistas.js` | Redesenha as ilustrações. Só é preciso quando um desenho muda |
| `docs/` | O site pronto. É gerado, não está no repositório ainda e não deve ser editado à mão |
| `pesquisa/` | Pesquisas e propostas de layout ([índice](pesquisa/LEIA-ME.md)) |

## Escrever ou alterar uma página

Edite ou crie um arquivo `.md` em uma das pastas de `conteudo/`. O nome do arquivo é o título da página e não pode se repetir, nem em outra pasta.

Todo arquivo começa com um cabeçalho:

```markdown
---
categoria: lugares
origem: autor
ficha:
  País: '[[Wynnia]]'
---
O texto da página começa aqui.
```

- `categoria` (obrigatória): a seção em que a página aparece. Valores aceitos: `mundos`, `eras`, `deuses`, `entidades`, `personagens`, `casas`, `paises`, `continentes`, `regioes`, `cidades`, `lugares`, `racas`, `magias` e `conceitos`.
- `origem` (obrigatória): `autor` para texto próprio, `montada` para página que só reúne o que as outras contam. Páginas `montada` exibem um aviso. Ao escrever o texto de verdade, troque para `autor` e o aviso some.
- O capítulo do menu (Deuses, Lugares, Gente, Magia ou História) sai da categoria. Exceções, ilustração e resumo ficam em `apresentacao.py`. Uma página nova funciona sem ser citada lá.
- `retrato` (opcional): o nome de uma imagem de `conteudo/imagens/`, mostrada no alto da ficha.
- `ficha` (opcional): os dados da caixa lateral. Links nela precisam de aspas, como no exemplo.
- `aliases` (opcional): lista de outros nomes que a busca encontra. Não servem como destino de link.

No texto:

- `[[Nome]]` cria um link para outra página, e `[[Nome|texto]]` muda o que aparece escrito.
- A primeira menção a outra página costuma virar link sozinha, mesmo sem colchetes. As exceções estão em `SEM_LINK_AUTOMATICO`, no `montar.py`.
- `![[arquivo.jpg]]` mostra uma imagem. Ponha o arquivo em `conteudo/imagens/` (crie a pasta se ela não existir), com o mesmo nome usado na nota. Um parágrafo que comece com `Figura:` só aparece quando a imagem existe.

O repositório é público: só entra aqui o que os jogadores podem ler.

## Montar o site no computador

É preciso ter Python 3. Na raiz do repositório:

```sh
pip install markdown pyyaml   # só na primeira vez
python3 montar.py
```

Depois, abra `docs/index.html` no navegador.

O programa apaga e refaz `docs/` a cada vez. No fim, mostra quantas páginas montou e avisa se houver links sem página ou imagens que faltam.
