# TechTinga

Backend em Django e Django REST Framework para gerenciar projetos de software e suas tarefas.

## Instalação (Windows, PowerShell)

```powershell
git clone https://github.com/guilhermebelmontelopes-lang/techtinga-api.git
cd techtinga-api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

No Linux e no macOS, ative com `source venv/bin/activate`. O admin fica em http://127.0.0.1:8000/admin/.

## Importar o CSV

```powershell
python manage.py importar_csv
python manage.py importar_csv --csv caminho\arquivo.csv
```

As linhas inválidas são mostradas com o motivo e gravadas em `linhas_descartadas.csv`.
Com o `techtinga.csv`, a primeira importação salva 658 tarefas e descarta 442 linhas.
Rodar de novo não duplica as tarefas.

Os projetos do CSV já começaram, por isso a importação não cobra início a partir de hoje.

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
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

On Linux and macOS, activate with `source venv/bin/activate`. The admin is at http://127.0.0.1:8000/admin/.

## Importing the CSV

```powershell
python manage.py importar_csv
python manage.py importar_csv --csv path\file.csv
```

Invalid rows are printed with the reason and saved to `linhas_descartadas.csv`.
With `techtinga.csv`, the first import saves 658 tasks and discards 442 rows.
Running it again does not duplicate tasks.

The projects in the CSV have already started, so the import does not require a start date of today or later.
