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

To use a different backend URL, set `VITE_API_URL` in the frontend environment. By default, API calls use `/api`.

## Production deployment

Build the static site with `npm run build` and publish the generated `dist/` directory. Set `VITE_API_URL` in the hosting provider's **build-time** environment variables to the backend origin plus `/api`, with no trailing slash; for example, `https://brew-bean-api.onrender.com/api`.

Configure the static host to rewrite unknown routes to `/index.html` so direct visits to React Router pages work. Add the deployed frontend origin to the Django `CORS_ALLOWED_ORIGINS` setting.
