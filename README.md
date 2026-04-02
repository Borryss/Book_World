# Bookworld

A small **online bookstore** demo built with Django. It lists books with categories, shows a detail page per book, and uses the Django admin to manage inventory.

## Stack

- Python 3
- Django 5.2
- SQLite (development)

## Project layout

- `bookworld/` — project package (settings, root URLconf, WSGI/ASGI).
- `bookworld/settings/` — settings split into a `base` module (simple, easy to extend later).
- `store/` — bookstore app: models (`Book`, `Category`), views, templates, static CSS.

## Setup

### 1. Clone and enter the project

```bash
cd Book_World
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create an admin user (optional, for adding books)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) for the book list. The admin is at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) — log in and add **Categories** first, then **Books**.

### Covers + authentication

- **Book covers** are optional. Upload them via the Django admin when creating/editing a `Book`.
- **Login/Register** are available at:
  - Login: [http://127.0.0.1:8000/accounts/login/](http://127.0.0.1:8000/accounts/login/)
  - Register: [http://127.0.0.1:8000/accounts/register/](http://127.0.0.1:8000/accounts/register/)

## Environment variables (optional)

| Variable | Purpose |
|----------|---------|
| `DJANGO_SECRET_KEY` | Secret key (set in production). |
| `DJANGO_DEBUG` | `true` / `false` (default `true` for local dev). |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hosts (default `127.0.0.1,localhost`). |

## Collecting static files (deployment)

```bash
python manage.py collectstatic
```

## License

Use freely for learning and portfolio work.
