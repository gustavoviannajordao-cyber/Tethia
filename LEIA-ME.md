# Wiki de Tëthia

Os textos ficam em `conteudo/`, no formato do Obsidian. O site pronto fica em `docs/` e não deve ser editado à mão.

## Atualizar

1. Edite ou crie um `.md` dentro de `conteudo/`. O nome do arquivo é o título da página, e `[[Nome]]` cria um link.
2. Rode `pip install markdown pyyaml` uma vez e depois `python3 montar.py`.
3. Abra `docs/index.html`.

O `montar.py` avisa sobre links sem página e imagens que faltam. As imagens vão em `conteudo/imagens/`, com o mesmo nome usado na nota.

## Cabeçalho de cada página

- `categoria`: a seção em que a página aparece.
- `origem`: `autor` para texto próprio, `montada` para páginas que só reúnem o que as outras contam. Ao escrever o texto de verdade, troque para `autor` e o aviso some.
- `ficha`: os dados da caixa lateral.

Só entra aqui o que os jogadores podem ler.
