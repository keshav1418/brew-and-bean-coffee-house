# Brew & Bean Coffee House

A coffee-house website with a React menu and shopping cart, backed by a Django REST API. Local development uses SQLite; production uses PostgreSQL.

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

Django uses SQLite at `backend/db.sqlite3` for local development. Apply schema changes with:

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

## REST API

- `GET /api/menu/` — list available menu items
- `POST /api/orders/` — place an order
- `GET /api/orders/?phone=<phone>` — retrieve orders for a phone number
- `POST /api/contact/` — submit a contact message

The Vite development server proxies `/api` requests to Django at `http://127.0.0.1:8000`. For a deployed frontend, set `VITE_API_URL` to the backend origin plus `/api`, with no trailing slash.

## Deploy to Render

Push the latest code to the GitHub branch you plan to deploy; Render only deploys commits that have been pushed. Create a persistent Render PostgreSQL database, a Django Web Service, and a Static Site from that repository.

### Django Web Service

- Root directory: `backend`
- Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
- Start command: `python manage.py migrate --noinput && gunicorn brewbean.wsgi:application --bind 0.0.0.0:$PORT`
- Set these environment variables:
  - `DJANGO_DEBUG=false`
  - `DJANGO_SECRET_KEY`: generate a secret in Render; do not commit it
  - `DJANGO_ALLOWED_HOSTS`: the API hostname, such as `brew-bean-api.onrender.com`
  - `DATABASE_URL`: the database's internal connection URL
  - `CORS_ALLOWED_ORIGINS`: the frontend origin, such as `https://brew-bean-frontend.onrender.com`

After the first successful deployment, open the backend service Shell and run `python manage.py seed_menu` once to populate the catalog. Create the production admin account from the same Shell with `python manage.py createsuperuser`.

### React Static Site

- Root directory: `frontend`
- Build command: `npm ci && npm run build`
- Publish directory: `dist`
- Set `VITE_API_URL` to the backend origin plus `/api`, for example `https://brew-bean-api.onrender.com/api` (no trailing slash).
- Add a rewrite from `/*` to `/index.html` so React Router routes load directly.

`DATABASE_URL` is required when `DJANGO_DEBUG=false`; SQLite is only used for local development. Select a plan that provides a persistent PostgreSQL database and review provider pricing before creating services. Keep credentials in Render environment variables, not in this repository.

### Before taking real customer orders

The current app has no payment integration, accepts item line prices from the browser, and lets order history be queried by phone number. Treat orders as requests rather than paid transactions, and add server-side price validation plus private order-history authorization before using it for real customer data.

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

application link: https://brew-and-bean-coffee-house.onrender.com/
