# Developer Setup Guide

Everything you need to get SmartBoard running on your own computer, written for people who have not used this stack before. If something here is wrong or unclear, fix it in a PR. That is part of the job.

Contents: [1 Overview](#1-overview) · [2 Install tools](#2-install-the-tools) · [3 First-time setup](#3-first-time-setup) · [4 Environment variables](#4-environment-variables) · [5 Database and ML service](#5-start-the-database-and-ml-service) · [6 Backend](#6-backend) · [7 Web](#7-web-app) · [8 Mobile](#8-mobile-app) · [9 ML service](#9-ml-service) · [10 Tests](#10-running-tests) · [11 Git workflow](#11-git-workflow-in-five-steps) · [12 Reporting issues](#12-reporting-issues) · [13 Troubleshooting](#13-troubleshooting)

## 1. Overview

```
 web (React)  ──┐
                ├──>  backend (Spring Boot, port 8080)  ──>  PostgreSQL (port 5432)
 mobile (Expo) ─┘               │
                                └──>  ml-service (FastAPI, port 8000)
```

| Folder | What it is | Language |
|---|---|---|
| `backend/` | Main API and system of record | Java 21, Spring Boot 3, Maven |
| `web/` | Owner and admin website | TypeScript, React, Tailwind CSS (Vite) |
| `mobile/` | Tenant app | TypeScript, React Native (Expo) |
| `ml-service/` | Machine learning service, called only by the backend | Python 3.12, FastAPI |
| `landing/` | Static marketing page | HTML, CSS, JS |
| `docs/` | Architecture, API, database and meeting notes | Markdown |

Web and mobile talk **only** to the backend, over REST. Only the backend talks to the database and the ML service.

You do not need all of it. Install what you need for your own area, but everyone needs Git and Docker.

## 2. Install the tools

| Tool | Version | Needed for | Check it works |
|---|---|---|---|
| Git | any recent | everyone | `git --version` |
| Docker Desktop | recent | database, ML container, backend tests | `docker --version` |
| JDK (Temurin) | **21** | backend | `java -version` |
| Node.js | **22 LTS** (22.13+) | web, mobile | `node -v` |
| Python | **3.12** | ml-service | `python3 --version` |
| Expo Go app | latest | running mobile on a phone | install from your app store |
| IDE | IntelliJ IDEA (backend), VS Code (everything else) | optional | |

Tips:
- **Node:** use a version manager so the right version is picked up automatically. With [nvm](https://github.com/nvm-sh/nvm), run `nvm install` then `nvm use` in the repo root (it reads `.nvmrc`).
- **macOS:** `brew install --cask temurin@21 docker` and `brew install node@22 python@3.12`.
- **Windows:** use **WSL 2** or **Git Bash** for the commands in this guide. Docker Desktop works with WSL 2. Where a command differs on Windows it is noted.
- A newer JDK than 21 will compile the backend, but install 21 so you match CI.

## 3. First-time setup

```bash
git clone https://github.com/gavsh04/SmartBoard.git
cd SmartBoard

# one-time Git settings (see CONTRIBUTING.md)
git config --global pull.ff only
git config --global fetch.prune true
git config --global rebase.autoStash true

cp .env.example .env      # then edit .env (next section)
```

## 4. Environment variables

Settings that differ per person (like passwords) live in a file called `.env` in the repo root. **It is never committed.** Git ignores it, and only `.env.example` (with fake values) is in the repository.

Edit `.env` and change at least the passwords:

| Variable | Used by | Meaning | Default in `.env.example` |
|---|---|---|---|
| `POSTGRES_DB` | Docker | database name | `smartboard` |
| `POSTGRES_USER` | Docker | database user | `smartboard` |
| `POSTGRES_PASSWORD` | Docker | database password. **Required.** | `change-me` |
| `POSTGRES_PORT` | Docker | port on your computer | `5432` |
| `DB_URL` | backend | JDBC address of the database | `jdbc:postgresql://localhost:5432/smartboard` |
| `DB_USERNAME` | backend | must equal `POSTGRES_USER` | `smartboard` |
| `DB_PASSWORD` | backend | **must equal `POSTGRES_PASSWORD`** | `change-me` |
| `ML_SERVICE_URL` | backend | where the ML service is | `http://localhost:8000` |
| `ML_SERVICE_PORT` | Docker | ML port on your computer; if you change it, change `ML_SERVICE_URL` too | `8000` |
| `EXPO_PUBLIC_API_URL` | mobile | commented out, not used yet | |

Rules of thumb:
- If you change the database password **after** the database was first started, the old password is still stored in the Docker volume. See [troubleshooting](#13-troubleshooting).
- Anything starting with `EXPO_PUBLIC_` ends up inside the app and is public. Never put a secret in it.
- Never paste your `.env` in chat, issues or PRs. This repository is **public**.

## 5. Start the database and ML service

```bash
docker compose up -d postgres ml-service
docker compose ps          # both should show "running" (postgres: "healthy")
```

Handy commands:

| Command | What it does |
|---|---|
| `docker compose logs -f postgres` | watch the database logs (Ctrl+C to stop watching) |
| `docker compose exec postgres psql -U smartboard -d smartboard` | open a SQL prompt (`\q` to quit) |
| `docker compose down` | stop everything, **keep** your data |
| `docker compose down -v` | stop everything and **delete the database data** |

The ML service container uses port 8000. If you instead run the ML service directly (section 9), stop the container first: `docker compose stop ml-service`.

## 6. Backend

Folder: `backend/`. Needs JDK 21 and the database running.

```bash
cd backend
set -a; source ../.env; set +a                     # load .env into this terminal
./mvnw spring-boot:run -Dspring-boot.run.profiles=dev
```

- Check it works: open http://localhost:8080/actuator/health. You should see `{"status":"UP"}`.
- Every other URL returns 401 on purpose. Spring Security locks things until the auth feature is built.
- Stop with Ctrl+C.
- Windows (Git Bash or WSL) uses the same commands. In plain PowerShell, set each variable by hand (`$env:DB_PASSWORD="..."`) and run `.\mvnw.cmd spring-boot:run`.
- Code lives in `src/main/java/com/smartboard/`, one package per business area. Database changes are SQL files in `src/main/resources/db/migration/` named `V1__description.sql`. Never edit a migration after it has been merged; add a new one.

More detail: [`backend/README.md`](../backend/README.md).

## 7. Web app

Folder: `web/`. Needs Node 22.

```bash
cd web
npm install
npm run dev
```

Open http://localhost:5173. Requests to `/api` are forwarded to the backend on port 8080, so start the backend if the page needs data. Stop with Ctrl+C.

More detail: [`web/README.md`](../web/README.md).

## 8. Mobile app

Folder: `mobile/`. Needs Node 22 and the Expo Go app on your phone (or an emulator).

```bash
cd mobile
npm install
npm start
```

- A QR code appears. Scan it with the phone camera (iPhone) or the Expo Go app (Android).
- **Your phone and computer must be on the same Wi-Fi.** University Wi-Fi often blocks this. Use `npx expo start --tunnel` or a phone hotspot.
- Press `i` for the iOS simulator (Mac with Xcode) or `a` for an Android emulator (Android Studio).
- On a real phone, `localhost` means the phone itself. The backend address must be your computer's local IP, like `192.168.1.10`. The API client is not built yet; when it is, it will read `EXPO_PUBLIC_API_URL`.
- If the app behaves oddly after changing dependencies: `npx expo start -c` (clears the cache).

More detail: [`mobile/README.md`](../mobile/README.md).

## 9. ML service

Folder: `ml-service/`. Needs Python 3.12. The easy way is the Docker container from section 5. To run it directly for development:

```bash
cd ml-service
python3.12 -m venv .venv
source .venv/bin/activate            # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
```

Open http://localhost:8000/health (you should see `{"status":"ok"}`) and http://localhost:8000/docs for the interactive API page. The `.venv` folder is ignored by Git. Leave the virtual environment with `deactivate`.

More detail: [`ml-service/README.md`](../ml-service/README.md).

## 10. Running tests

Run the tests for the area you changed **before** you open a PR. CI runs the same commands.

| Area | Run inside folder | Notes |
|---|---|---|
| backend | `./mvnw verify` | Docker Desktop must be running (tests start a throwaway PostgreSQL) |
| web | `npm ci && npm run lint && npm test && npm run build` | |
| mobile | `npm ci && npm run typecheck && npm test` | |
| ml-service | `pytest` | virtual environment active |

`npm ci` installs exactly what the lock file says. Use `npm install` only when you are deliberately adding or updating a package.

Adding a dependency is a team decision. Mention it in the PR description and say why it is needed.

## 11. Git workflow in five steps

Full rules are in [`CONTRIBUTING.md`](../CONTRIBUTING.md). The short version:

```bash
# 1. Start from the latest main
git switch main && git pull --ff-only

# 2. Make a branch named <type>/<issue#>-<what>
git switch -c feat/42-tenant-maintenance-request

# 3. Work, then commit small and often
git add -p
git commit -m "feat(maintenance): add request form"

# 4. Update from main and push
git fetch origin && git rebase origin/main
git push -u origin HEAD            # after a rebase of an already-pushed branch: git push --force-with-lease

# 5. Open a pull request on GitHub, title in the same style as a commit:
#    "feat(maintenance): add request submission"
```

Remember: nobody pushes to `main`; every change needs a PR, passing checks and one approval; PRs are squash-merged. If your change touches login, permissions, secrets, Docker, CI or infrastructure, tick the "security-sensitive" box in the PR and get a second reviewer.

Stuck in a Git mess? Do not delete the repository and re-clone. Ask the team, or run `git status` and share what it says.

## 12. Reporting issues

**Where:** GitHub → Issues → New issue. Pick a template: *Bug report*, *User story* or *Task*.

A good bug report has:
1. What you did (numbered steps anyone can follow).
2. What you expected and what happened instead.
3. Your setup: operating system, tool versions (`node -v`, `java -version`), which component.
4. The exact error text (copy and paste, do not describe it) and a screenshot if it is visual.

Rules:
- **Search first** in open and closed issues.
- **One problem per issue.**
- **This repository is public.** Never include passwords, tokens, `.env` contents, real personal data of tenants or owners, or private screenshots. Replace them with `REDACTED`.
- **Security problems** (for example, a way to see another user's data, or a leaked secret): do **not** open a public issue. Tell the security lead directly. If a secret was committed, treat it as leaked: change it and tell the team straight away.
- Setup problems: first check section 13, then ask in the team chat with the exact error. If the fix was not obvious, add it to the table below.

## 13. Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `Set POSTGRES_PASSWORD in .env` when running `docker compose` | no `.env` file, or the variable is empty | `cp .env.example .env` in the repo root, set `POSTGRES_PASSWORD` |
| `Cannot connect to the Docker daemon` | Docker Desktop is not running | start Docker Desktop and wait until it says running |
| Backend: `Could not resolve placeholder 'DB_PASSWORD'` | `.env` not loaded in this terminal | re-run `set -a; source ../.env; set +a` in the same terminal as `./mvnw` |
| Backend: `password authentication failed` or `Connection refused` | wrong password, database not running, or the volume remembers the old password | `docker compose ps`; make `DB_PASSWORD` equal `POSTGRES_PASSWORD`; if you changed the password after first start, run `docker compose down -v` (**deletes local data**) and start again |
| `Port 8080 (or 5432, 8000, 5173) already in use` | another program is using it | find it with `lsof -i :8080` (Mac/Linux) or `netstat -ano \| findstr 8080` (Windows) and stop it; or change the port in `.env` |
| `./mvnw: Permission denied` | script lost its run permission | `chmod +x mvnw` |
| `release version 21 not supported` | Java older than 21 is first on your path | install JDK 21 and check `java -version`; set `JAVA_HOME` |
| Backend tests: `Could not find a valid Docker environment` | Docker is not running | start Docker Desktop |
| `npm ci` or the dev server fails with strange errors | wrong Node version | `nvm use` (reads `.nvmrc`); delete `node_modules` and run `npm ci` |
| Expo: phone cannot load the app | different networks, or firewall | same Wi-Fi, or `npx expo start --tunnel` |
| Expo: red screen after changing packages | stale cache | `npx expo start -c` |
| `pytest`: `ModuleNotFoundError: app` | wrong folder or no virtual environment | `cd ml-service`, activate `.venv`, run `pytest` there |
| `pip install` fails building scikit-learn | not Python 3.12 | create the venv with `python3.12` |
| Git: `Your branch has diverged` after a rebase | expected after rebasing a pushed branch | `git push --force-with-lease` (own branch only) |
| Git: `fatal: Not possible to fast-forward` on `git pull` | local `main` has commits it should not | ask the team before doing anything; do not force anything |
| Line-ending warnings (Windows) | CRLF vs LF | harmless; `.gitattributes` handles it |
| CI is red but it works for me | different version, or a missing file | run the exact commands from section 10 after a clean `npm ci` / `./mvnw verify`; read the failing step in the Actions log |

Still stuck? Ask in the team chat with: what you ran, the full error text, and your OS and versions. Say what you already tried.
