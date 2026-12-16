# SmartBoard Web

React + TypeScript + Tailwind CSS (Vite) client for owners and admins. It talks to the backend only through its REST API.

## Layout

```
src/
  components/   shared, presentation-only UI components
  features/     one folder per feature (components, hooks and API calls for that feature)
  hooks/        shared hooks
  pages/        route-level screens
  services/     API client and other shared infrastructure
  types/        shared TypeScript types
```

## Prerequisites

Node.js 22 LTS (22.13 or newer; see `.nvmrc` at the repo root) and npm.

## Run

```
npm install
npm run dev        # http://localhost:5173, proxies /api to http://localhost:8080
```

## Scripts

| Command | Purpose |
|---|---|
| `npm run dev` | dev server |
| `npm run build` | type-check and production build |
| `npm run lint` | oxlint |
| `npm test` | Vitest (jsdom + Testing Library) |
