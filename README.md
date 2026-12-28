# TechTinga

Backend em Django e Django REST Framework para gerenciar projetos de software e suas tarefas.

## Instalação (Windows, PowerShell)

```powershell
git clone https://github.com/guilhermebelmontelopes-lang/techtinga-api.git
cd techtinga-api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(50))"
notepad .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Precisa do Python 3.12 ou mais novo. Cole a chave gerada em `SECRET_KEY` no `.env`, que não vai para o GitHub.
No Linux e no macOS, use `python3` para criar o venv, ative com `source venv/bin/activate` e use `cp` no lugar de `copy`. O admin fica em http://127.0.0.1:8000/admin/.

## Importar o CSV

```powershell
python manage.py importar_csv
python manage.py importar_csv --csv caminho\arquivo.csv
```

As linhas inválidas são mostradas com o motivo e gravadas em `linhas_descartadas.csv`.
Com o `techtinga.csv`, a primeira importação salva 658 tarefas e descarta 442 linhas.
Rodar de novo não duplica as tarefas.

Os projetos do CSV já começaram, por isso a importação não cobra início a partir de hoje.

## Testes

```powershell
python manage.py test
```

## API

| Método e rota | O que faz | Autenticação |
|---|---|---|
| POST /api/token/ | devolve o token (username e password) | não |
| GET, POST /api/projetos/ | lista e cria projetos | token |
| GET, PUT, PATCH, DELETE /api/projetos/ID/ | vê, altera e exclui | token |
| GET /api/projetos/por-linguagem/?inicio=2026-01-01&fim=2026-12-31&linguagem=PYTHON | projetos por linguagem | não |
| GET /api/projetos/ID/tarefas/ | tarefas de um projeto | não |
| GET /api/tarefas/colaborador/?responsavel=Bruno Costa | tarefas de um colaborador | não |
| GET /api/relatorio/ano/?ano=2026 | relatório anual com totais por status | não |

```powershell
curl.exe -X POST http://127.0.0.1:8000/api/token/ -d "username=USUARIO&password=SENHA"
curl.exe http://127.0.0.1:8000/api/projetos/ -H "Authorization: Token SEU_TOKEN"
```

Erros: 400 parâmetro inválido, 401 sem token, 403 sem permissão, 404 não encontrado, 405 método não permitido.

Todas as requisições, com o código esperado, estão em [docs/api.http](docs/api.http).

Valores aceitos: tipo_projeto (WEB, MOBILE, DESKTOP, API, LIBRARY, DATA_SCIENCE, AI).
Linguagem (PYTHON, JS, JAVA, CSHARP, CPLUSPLUS, C, PHP, DART). Status (PENDING, DOING, DONE, BLOCKED, DELAYED).

Limitações: a API não tem CRUD de tarefas (use o admin) nem paginação.

---

# TechTinga (English)

Django and Django REST Framework backend to manage software projects and their tasks.

## Setup (Windows, PowerShell)

```powershell
git clone https://github.com/guilhermebelmontelopes-lang/techtinga-api.git
cd techtinga-api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(50))"
notepad .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Requires Python 3.12 or newer. Paste the generated key into `SECRET_KEY` in `.env`, which is not committed.
On Linux and macOS, use `python3` to create the venv, activate with `source venv/bin/activate` and use `cp` instead of `copy`. The admin is at http://127.0.0.1:8000/admin/.

## Importing the CSV

```powershell
python manage.py importar_csv
python manage.py importar_csv --csv path\file.csv
```

Invalid rows are printed with the reason and saved to `linhas_descartadas.csv`.
With `techtinga.csv`, the first import saves 658 tasks and discards 442 rows.
Running it again does not duplicate tasks.

The projects in the CSV have already started, so the import does not require a start date of today or later.

## Tests

```powershell
python manage.py test
```

## API

| Method and route | What it does | Authentication |
|---|---|---|
| POST /api/token/ | returns the token (username and password) | no |
| GET, POST /api/projetos/ | list and create projects | token |
| GET, PUT, PATCH, DELETE /api/projetos/ID/ | read, update and delete | token |
| GET /api/projetos/por-linguagem/?inicio=2026-01-01&fim=2026-12-31&linguagem=PYTHON | projects by language | no |
| GET /api/projetos/ID/tarefas/ | tasks of a project | no |
| GET /api/tarefas/colaborador/?responsavel=Bruno Costa | tasks of a team member | no |
| GET /api/relatorio/ano/?ano=2026 | yearly report with totals per status | no |

Send the token in the header `Authorization: Token YOUR_TOKEN`.
Errors: 400 invalid parameter, 401 no token, 403 no permission, 404 not found, 405 method not allowed.

All requests, with the expected status codes, are in [docs/api.http](docs/api.http).

Accepted values: tipo_projeto (WEB, MOBILE, DESKTOP, API, LIBRARY, DATA_SCIENCE, AI).
Language (PYTHON, JS, JAVA, CSHARP, CPLUSPLUS, C, PHP, DART). Status (PENDING, DOING, DONE, BLOCKED, DELAYED).

Limitations: the API has no task CRUD (use the admin) and no pagination.
