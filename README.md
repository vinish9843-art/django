# Django Foundations

A starter Django project created for learning Django fundamentals (project setup, apps, views, URL routing, templates, and static files).

## Tech Stack

- **Python**
- **Django** 6.1.4
- **Database:** SQLite (default development setup)

## Project Structure

```text
.
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pages/
│   ├── migrations/
│   ├── statics/
│   │   └── style.css
│   ├── templates/
│   │   ├── about.html
│   │   ├── base.html
│   │   └── home.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .gitignore
└── manage.py
```

## Pages App Routes

Defined in `pages/urls.py` (`app_name = "pages"`):

| Path | Name | View | Description |
| --- | --- | --- | --- |
| `/` | `pages:home` | `views.home` | Renders the home page with a welcome message |
| `/about/` | `pages:about` | `views.about` | Renders the about page for Django Foundations |
| `/admin/` | `admin:index` | Django Admin | Built-in admin interface (`config/urls.py`) |

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/vinish9843-art/django.git
   cd django
   ```

2. **Create and activate a virtual environment**

   On Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   On macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Django**

   ```bash
   pip install django
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Start the development server**

   ```bash
   python manage.py runserver
   ```

   Then visit `http://127.0.0.1:8000/` in your browser.

## Notes

- `config/settings.py` uses Django's default development settings (`DEBUG = True` and an auto-generated `SECRET_KEY`). Replace these with environment variables before deploying to production.
- Work in progress: make sure `pages.urls` is included in `config/urls.py`, and align template/static paths (`pages/templates/pages/` and `pages/static/pages/`) with the references in `pages/views.py` and `base.html`.
