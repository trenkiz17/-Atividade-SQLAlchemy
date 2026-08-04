CRUD de Alunos com Flask
Descrição

Este projeto consiste em uma aplicação web desenvolvida em Python utilizando Flask e Flask-SQLAlchemy. A aplicação realiza um CRUD completo (Create, Read, Update e Delete) de alunos, armazenando os dados em um banco de dados SQLite.

Tecnologias utilizadas
Python
Flask
Flask-SQLAlchemy
SQLite
HTML
Funcionalidades
Cadastrar alunos.
Listar alunos cadastrados.
Editar informações de um aluno.
Excluir alunos.
Armazenar os dados em banco SQLite.
Como executar
Instale as dependências:
pip install -r requirements.txt

Execute a aplicação:
python app.py

Abra o navegador e acesse:
http://127.0.0.1:5000

Estrutura do projeto
CRUD-Flask/
│── app.py
│── requirements.txt
│── README.md
└── templates/
    ├── index.html
    ├── formulario_insere.html
    └── formulario_edita.html