# Sistema Acadêmico

Projeto desenvolvido em Python utilizando o framework Django, com o objetivo de praticar conceitos de desenvolvimento back-end, criação de modelos, relacionamento entre entidades, formulários e integração com banco de dados.

## Funcionalidades

- Cadastro e gerenciamento de alunos pelo Django Admin.
- Cadastro e gerenciamento de cursos pelo Django Admin.
- Relacionamento entre alunos e cursos (Many-to-Many).
- Listagem de alunos e seus respectivos cursos.
- Listagem de cursos cadastrados.
- Cadastro de produtos por meio de formulário próprio, sem depender do Django Admin.
- Armazenamento dos produtos no banco de dados.

## Tecnologias utilizadas

- Python
- Django
- SQLite
- HTML
- Git e GitHub

## Estrutura do projeto

```text
back-end1-produtos/
│
├── alunos/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── sistema_academico/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   ├── alunos.html
│   ├── base.html
│   ├── cursos.html
│   └── produto_form.html
│
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt