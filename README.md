# MyBook

MyBook is a simple Django project for registering authors, books, book covers, and related files. It uses Django forms, inline formsets, SQLite, and Bootstrap for the interface.

![preview](doc/preview.png)

## Stack

- Python
- Django
- SQLite
- Bootstrap 5
- jQuery Formset

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.\.venv\Scripts\activate
```

Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py migrate
```

Optional: load demo data:

```bash
python manage.py seed_demo
```

Optional: create an admin user:

```bash
python manage.py createsuperuser
```

## Run

Start the development server:

```bash
python manage.py runserver
```

Open the app at:

```text
http://127.0.0.1:8000/
``` 