# SmartBoard Mobile

React Native + TypeScript app (Expo) for tenants. It talks to the backend only through its REST API.

## Layout

```
App.tsx          entry component
src/
  screens/       one component per screen
  navigation/    navigators and route types
  components/    shared UI components
  hooks/         shared hooks
  services/      API client and device services
  types/         shared TypeScript types
__tests__/       Jest + React Native Testing Library tests
```

## Prerequisites

- Node.js 22 LTS (22.13 or newer; see `.nvmrc` at the repo root) and npm
- The Expo Go app on a phone, or an iOS simulator (Xcode) or Android emulator (Android Studio)

## Run

```
npm install
npm start          # then press i (iOS), a (Android) or scan the QR code with Expo Go
```

On a physical device, the backend URL must be the computer's LAN address, not `localhost`. The API client does not exist yet. When it does, read the base URL from `EXPO_PUBLIC_API_URL` (a commented example is in `.env.example` at the repo root).

## Scripts

| Command | Purpose |
|---|---|
| `npm start` | Expo dev server |
| `npm test` | Jest (`jest-expo`) |
| `npm run typecheck` | TypeScript check |

## Notes

- The icons and splash image in `assets/` are Expo template placeholders. Replace them with SmartBoard branding.
- Anything prefixed `EXPO_PUBLIC_` is bundled into the app and is public. Never put secrets there.
