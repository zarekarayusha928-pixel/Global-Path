# GlobalPath — Frontend (`React` + `Vite` + `TypeScript` + `Tailwind CSS`)

Frontend application and reusable design-system library following [frontend_architecture.md](../docs/architecture/frontend_architecture.md) and `02_VISUAL_DESIGN_SYSTEM.md`.

## Prerequisites
- **Node.js 20+** (tested locally on Node `v24.21.0`)
- **npm 10+**

## Setup (Windows PowerShell)

```powershell
cd frontend
npm install
Copy-Item .env.example .env
# Confirm VITE_API_BASE_URL=http://localhost:8000/api/v1
```

## Run Development Server

```powershell
cd frontend
npm run dev
```

- Home (with live Backend API connection test): `http://localhost:5173/`
- Temporary Design System Showcase: `http://localhost:5173/design-system`

## Checks & Production Build

```powershell
cd frontend
npm run typecheck   # TypeScript strict check
npm test            # Vitest unit & component tests
npm run build       # TypeScript build check + Vite production bundle
```

## Environment Rules
- Only public non-secret configuration belongs in `frontend/.env` (`VITE_*`).
- **Never** place API keys, database URLs, or signing secrets in frontend code or `.env`.
