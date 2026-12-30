# Django Document Filing Portal (Modules 1–5)

A full beginner-to-mid-level Django application featuring a **Document Filling Format** UI (paper-sheet layout, numbered fillable form sections, metadata strips, file uploads, register table, signature lines, and A4 print styling), authentication with server-side ownership checks, a Django REST Framework API, automated tests, and environment-driven deployment settings.

## Tech Stack

- **Python** 3.15
- **Django** 6.1.4
- **Django REST Framework** 3.18.3
- **Database:** SQLite (default local dev) / PostgreSQL (via `DATABASE_URL`)

## Completed Modules

1. **Module 1 — Foundations:** Project setup, `pages` app, views, namespaced URLs, template inheritance (`base.html`), and static CSS.
2. **Module 2 — Models & ORM:** `posts` app with `Post` and `Tag` models, migrations, customized Django Admin (`list_display`, `list_filter`, `search_fields`), and document register view.
3. **Module 3 — Forms & Auth:** Styled `PostForm` (`ModelForm`), CSRF protection, login/logout/signup flow, `@login_required`, PRG redirects, and server-side ownership checks (`author=request.user`).
4. **Module 4 — Architecture & Quality:** `PostDetailView` (`DetailView` with draft privacy), media uploads (`FileField`), pagination (`Paginator(qs, 10)`), N+1 prevention (`select_related` / `prefetch_related`), and automated tests (including `assertNumQueries`).
5. **Module 5 — API Bridge & Shipping:** DRF `PostSerializer` and `PostViewSet` with `IsOwnerOrReadOnly` permissions at `/api/posts/`, environment-variable configuration, `.env.example`, `requirements.txt`, and clean `check --deploy`.

## Document Filling Format UI

- Desk & A4 paper-sheet layout with status badges (`NEW FORM`, `DRAFT`, `FILED / PUBLISHED`, `PERMANENT`)
- Numbered fillable form sections (`01` Identification, `02` Content with lined textarea, `03` Classification & Attachment dropzone with live filename preview, `04` Filing Status & Declaration with signature strip)
- Structured Document Register table (`DOC-0001`, title/summary, author, date, status) with pagination
- Print-ready `@media print` styling and `Print Form` / `Print Document` buttons

## Project Structure

```text
.
├── config/
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pages/
│   ├── static/pages/
│   │   └── style.css
│   ├── templates/
│   │   ├── pages/
│   │   │   ├── about.html
│   │   │   ├── base.html
│   │   │   └── home.html
│   │   └── registration/
│   │       ├── login.html
│   │       └── signup.html
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── posts/
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── templates/posts/
│   │   ├── post_confirm_delete.html
│   │   ├── post_detail.html
│   │   ├── post_form.html
│   │   └── post_list.html
│   ├── admin.py
│   ├── api_urls.py
│   ├── api_views.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .env.example
├── .gitignore
├── manage.py
└── requirements.txt
```

## Routes

| Path | Name | Access | Description |
| --- | --- | --- | --- |
| `/` | `pages:home` | Public | Portal landing sheet |
| `/about/` | `pages:about` | Public | Overview of Modules 1–5 |
| `/posts/` | `posts:list` | Public | Paginated Document Register (published only) |
| `/posts/new/` | `posts:create` | Login required | Fill & file a new document |
| `/posts/<id>/` | `posts:detail` | Public (drafts: owner only) | Printable filed document record |
| `/posts/<id>/edit/` | `posts:edit` | Owner only | Edit document |
| `/posts/<id>/delete/` | `posts:delete` | Owner only | Deletion authorization slip |
| `/accounts/signup/` | `signup` | Public | Register a new filer account |
| `/accounts/login/` | `login` | Public | Sign in |
| `/accounts/logout/` | `logout` | Authenticated (POST) | Sign out |
| `/api/posts/` | `api-post-list` | Read: public / Write: auth & owner | DRF JSON API for posts |
| `/admin/` | `admin:index` | Superuser | Django Admin interface |

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/vinish9843-art/django.git
   cd django
   ```

2. **Create and activate a virtual environment**

   Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **Run the development server**

   ```bash
   python manage.py runserver
   ```

   Open `http://127.0.0.1:8000/`.

6. **(Optional) Create an admin superuser**

   ```bash
   python manage.py createsuperuser
   ```

## Environment Variables

Copy `.env.example` to `.env` (never commit real secrets) and export variables in production:

- `DJANGO_SECRET_KEY` — Strong random secret key
- `DJANGO_DEBUG` — `False` in production (defaults to `True` locally)
- `DJANGO_ALLOWED_HOSTS` — Comma-separated hostnames
- `DATABASE_URL` — Optional PostgreSQL URL (falls back to SQLite when unset)
- `DJANGO_EMAIL_BACKEND` — Defaults to `console` in debug mode and `smtp` when `DEBUG=False`
- `DJANGO_SECURE_SSL_REDIRECT` / `DJANGO_SECURE_HSTS_SECONDS` — HTTPS hardening when `DEBUG=False`

## Testing & Deployment Checks

```bash
python manage.py test
python manage.py collectstatic --noinput
python manage.py check --deploy
```

All 12 automated tests pass (`pages` and `posts`), covering page status codes, published-only filtering, pagination, N+1 query count, draft visibility, login/ownership enforcement, and DRF API permissions.
