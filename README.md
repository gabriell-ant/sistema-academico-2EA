# Sistema Acadêmico

Projeto desenvolvido em Python utilizando o framework Django, com o objetivo de praticar conceitos de desenvolvimento back-end, criação de modelos, relacionamento entre entidades, formulários e integração com banco de dados.

O sistema permite cadastrar alunos, registrar cursos e estabelecer vínculos entre eles. Também possui uma funcionalidade de cadastro de produtos por meio de um formulário próprio, sem depender do Django Admin.

## Funcionalidades

- Cadastro e gerenciamento de alunos pelo Django Admin.
- Cadastro e gerenciamento de cursos pelo Django Admin.
- Relacionamento entre alunos e cursos (Many-to-Many).
- Listagem de alunos e seus respectivos cursos.
- Listagem de cursos cadastrados.
- Cadastro de produtos por meio de formulário próprio.
- Armazenamento dos produtos no banco de dados.
- Utilização de formulários ModelForm para cadastro de produtos.

## Tecnologias utilizadas

- Python
- Django
- HTML
- SQLite
- Git e GitHub

## Estrutura do projeto

```text
back-end1-produtos/
│
├── alunos/
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_aluno_sobrenome.py
│   │   ├── 0003_produto.py
│   │   └── __init__.py
│   │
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
```

## Organização dos arquivos

- **alunos/models.py:** define os modelos Aluno, Curso e Produto, além do relacionamento entre alunos e cursos.
- **alunos/admin.py:** registra os modelos para que possam ser gerenciados pelo painel administrativo.
- **alunos/forms.py:** contém o formulário ProdutoForm, utilizado para cadastrar produtos.
- **alunos/views.py:** contém as funções responsáveis por buscar os dados no banco e processar as requisições do sistema, incluindo o cadastro de produtos.
- **alunos/urls.py:** define os endereços utilizados para acessar as páginas de alunos, cursos e cadastro de produtos.
- **sistema_academico/settings.py:** reúne as configurações principais do projeto Django.
- **sistema_academico/urls.py:** organiza as rotas principais da aplicação.
- **templates/:** contém os arquivos HTML utilizados para apresentar as informações no navegador.
- **manage.py:** permite executar comandos administrativos do Django.

## Modelos

### Aluno

- Nome
- Sobrenome
- E-mail
- Data de nascimento
- Cursos associados

### Curso

- Nome
- Descrição
- Carga horária

### Produto

- Nome
- Descrição
- Preço
- Validade

## Páginas e rotas disponíveis

| Endereço | Descrição |
|---|---|
| `/alunos/` | Exibe a relação de alunos cadastrados e seus respectivos cursos. |
| `/cursos/` | Apresenta os cursos cadastrados, suas descrições e cargas horárias. |
| `/produto/novo/` | Permite cadastrar produtos por meio de um formulário próprio. |
| `/admin/` | Acessa o painel administrativo do Django. |

## Cadastro de produtos

Foi implementado um formulário utilizando ModelForm, permitindo cadastrar produtos diretamente pelo sistema, sem a necessidade de acessar o Django Admin.

A funcionalidade utiliza:

- **ProdutoForm:** formulário criado em forms.py.
- **produto_new:** função responsável por processar e salvar os dados no banco de dados.
- **base.html:** template base utilizado pelas páginas do sistema.
- **produto_form.html:** página responsável por exibir o formulário de cadastro.

Após o preenchimento e envio do formulário, os dados são validados e armazenados no banco de dados SQLite.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/gabriell-ant/sistema-academico-2EA.git
```

### 2. Acessar a pasta do projeto

```bash
cd sistema-academico-2EA
```

### 3. Criar um ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 6. Aplicar as migrações do banco de dados

```bash
python manage.py migrate
```

### 7. Criar um usuário administrador

```bash
python manage.py createsuperuser
```

Siga as instruções do terminal para cadastrar seu usuário e senha.

### 8. Iniciar o servidor

```bash
python manage.py runserver
```

Depois de iniciar o servidor, acesse:

- Página de alunos: http://127.0.0.1:8000/alunos/
- Página de cursos: http://127.0.0.1:8000/cursos/
- Cadastro de produtos: http://127.0.0.1:8000/produto/novo/
- Painel administrativo: http://127.0.0.1:8000/admin/

## Observações

- O banco de dados SQLite será criado localmente após a execução das migrações.
- O cadastro de produtos é realizado por meio de um formulário próprio, sem depender do Django Admin.
- Para acessar o painel administrativo, é necessário criar um superusuário.
- Para encerrar o servidor, pressione `Ctrl + C` no terminal.

## Consideração final

O desenvolvimento deste projeto proporcionou a oportunidade de praticar conceitos fundamentais do Django e compreender melhor como diferentes partes de uma aplicação web se conectam para permitir o cadastro, armazenamento e gerenciamento de informações.