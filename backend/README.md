# Django backend

The backend is a Django REST Framework API. It uses SQLite locally and a PostgreSQL database configured by `DATABASE_URL` in production.

## Setup

From the repository root in Windows PowerShell:

```powershell
py -3.12 -m venv backend\venv
backend\venv\Scripts\python.exe -m pip install -r backend\requirements.txt
backend\venv\Scripts\python.exe backend\manage.py migrate
backend\venv\Scripts\python.exe backend\manage.py seed_menu
backend\venv\Scripts\python.exe backend\manage.py runserver
```

The API will be available at <http://127.0.0.1:8000/api/>. Create an admin user with `backend\venv\Scripts\python.exe backend\manage.py createsuperuser`; the admin site is at <http://127.0.0.1:8000/admin/>.

## Endpoints

- `GET /api/menu/` — available menu items
- `POST /api/orders/` — create an order
- `GET /api/orders/?phone=<phone>` — list orders matching a customer phone number
- `POST /api/contact/` — save a contact message

## Maintenance

Create and apply migrations after changing models:

```powershell
backend\venv\Scripts\python.exe backend\manage.py makemigrations
backend\venv\Scripts\python.exe backend\manage.py migrate
```

The `seed_menu` command synchronizes the database with the project catalog, including deleting menu entries that are not in the seed data. Run backend tests with:

```powershell
backend\venv\Scripts\python.exe backend\manage.py test shop
```

For CORS configuration outside local development, set `CORS_ALLOWED_ORIGINS` to a comma-separated list of trusted frontend origins.

## Production deployment

Use Python 3.12 or newer and install the requirements in this directory. The production server command is:

```shell
gunicorn brewbean.wsgi:application --bind 0.0.0.0:$PORT
```

Before starting the server on each deploy, apply migrations:

```shell
python manage.py migrate --noinput
```

Set `DJANGO_DEBUG=false`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DATABASE_URL`, and `CORS_ALLOWED_ORIGINS` in the hosting provider's environment settings. When `DJANGO_DEBUG=false`, `DATABASE_URL` must point to PostgreSQL; the app fails at startup if it is missing or points to SQLite. SQLite is only used for local development. In Render, `RENDER_EXTERNAL_HOSTNAME` is also added to allowed hosts automatically. The application rejects production startup if `DJANGO_SECRET_KEY` is missing.

Run `python manage.py seed_menu` once after the first migration to populate the initial catalog. The command synchronizes the catalog and deletes items not present in the seed data.

Static admin assets are collected to `staticfiles/` and served through WhiteNoise. Run `python manage.py collectstatic --noinput` as part of the production build.

The current order API does not process payments, accepts client-submitted line prices, and returns order history for a phone number without additional authorization. Do not treat orders as paid or expose real customer order data until those flows are secured.
