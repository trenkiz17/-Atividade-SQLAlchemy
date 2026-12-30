# Turma · Cadastro de alunos

Aplicação local para praticar formulários, consultas e persistência com Flask, SQLAlchemy e SQLite. A lista mostra o número de registros e a média das notas. Ao pesquisar um nome, a média acompanha os resultados.

## Executar

Com Python 3.10 ou posterior, use um ambiente virtual e execute na raiz do projeto.

```sh
python -m pip install -r requirements.txt
python app.py
```

Abra [localhost:5000](http://127.0.0.1:5000). Cadastre dois alunos fictícios com notas 8,5 e 6. A média será 7,25. Edite uma nota, pesquise um nome e confira o resultado.

## Decisões de implementação

- Notas aceitam ponto ou vírgula. O formulário mantém o conteúdo em caso de erro.
- Cadastro e edição compartilham os mesmos campos. A exclusão solicita confirmação e usa POST.
- O banco local fica em `instance/meubanco.db`. Use dados fictícios nesta demonstração sem autenticação.

## Testes

Execute `python -m unittest -v`. Cada teste usa seu próprio SQLite em memória, sem alterar a turma local.

## Consulta da turma

Ordene por nome ou nota. A média e as notas mínima e máxima consideram apenas os resultados da busca. Os testes usam um banco SQLite em memória.
