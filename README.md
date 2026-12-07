# brew-and-bean-coffee-house

# React frontend

The frontend is a React single-page application built with Vite. Its development server proxies API requests to the Django backend at `http://127.0.0.1:8000`.

## Setup

From the repository root:

```powershell
npm.cmd install --prefix frontend
npm.cmd run dev --prefix frontend
```

The frontend is available at <http://localhost:5173/>. Start the Django backend separately; setup instructions are in [../backend/README.md](../backend/README.md).

## Commands

Run from the repository root:

```powershell
npm.cmd run build --prefix frontend
npm.cmd run lint --prefix frontend
npm.cmd run preview --prefix frontend
```


# Django backend

The backend is a Django REST Framework API. It uses SQLite at `backend/db.sqlite3` and exposes endpoints under `/api/`.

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



# Brew & Bean Coffee House

A coffee-house website with a React menu and shopping cart, backed by a Django REST API and a local SQLite database.

## Requirements

- Python 3.12 or newer
- Node.js and npm

## Local setup (Windows PowerShell)

Run these commands from the repository root:

```powershell
py -3.12 -m venv backend\venv
backend\venv\Scripts\python.exe -m pip install -r backend\requirements.txt
npm.cmd install
npm.cmd install --prefix frontend
backend\venv\Scripts\python.exe backend\manage.py migrate
backend\venv\Scripts\python.exe backend\manage.py seed_menu
```

Add the backend virtual environment to `PATH` and start both development servers:

```powershell
$env:PATH = "$PWD\backend\venv\Scripts;$env:PATH"
npm.cmd run dev
```

The site is available at <http://localhost:5173/>. The Django API is at <http://127.0.0.1:8000/api/>.

To run only one server, start Django with `backend\venv\Scripts\python.exe backend\manage.py runserver` and the frontend with `npm.cmd run dev --prefix frontend`.

## Database and admin

Django uses SQLite at `backend/db.sqlite3`. Apply schema changes with:

```powershell
backend\venv\Scripts\python.exe backend\manage.py migrate
```

Synchronize the menu catalog with:

```powershell
backend\venv\Scripts\python.exe backend\manage.py seed_menu
```

The seed command updates the catalog to the menu defined in the project and removes menu items not in that catalog. Coffee and drink prices include the configured ₹220 increase and are capped at ₹500.

Create an admin account and open the Django admin at <http://127.0.0.1:8000/admin/>:

```powershell
backend\venv\Scripts\python.exe backend\manage.py createsuperuser
```

## API

- `GET /api/menu/` — list available menu items
- `POST /api/orders/` — place an order
- `GET /api/orders/?phone=<phone>` — retrieve orders for a phone number
- `POST /api/contact/` — submit a contact message

The Vite development server proxies `/api` requests to Django at `http://127.0.0.1:8000`.

## Checks

Run backend tests:

```powershell
backend\venv\Scripts\python.exe backend\manage.py test shop
```

Build and lint the frontend:

```powershell
npm.cmd run build
npm.cmd run lint
```

See [backend/README.md](backend/README.md) and [frontend/README.md](frontend/README.md) for component-specific instructions.


To use a different backend URL, set `VITE_API_URL` in the frontend environment. By default, API calls use `/api`.
