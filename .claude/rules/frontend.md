---
paths:
  - "frontend/**"
---
# Frontend rules

- React + TypeScript + Vite + MapLibre GL JS. Don't use the Google Maps SDK. Keep the app on one page.
- Layout is FlightRadar24-style: full-screen map, search top-left, timeline bottom, details panel on the right.
- Components live in `src/components/`, pure logic in `src/lib/` (with vitest tests next to it), and API calls only in `src/api/client.ts`.
- The browser talks only to `/api/*`, which Vite proxies to the backend. Secrets other than the public MapTiler tile key never reach the browser.
- Verify with `npm test`, `npm run lint` and `npm run build` in `frontend/`.
