# SmartBoard

**A Smart Management Solution for Modern Property Management**

## About the Project

SmartBoard is a property management solution designed to simplify communication and management between landlords and tenants through a centralised digital platform.

The project aims to address common property management challenges by providing a more organised and accessible way to manage property-related activities.

## Key Features

The proposed system aims to include:

- **Property Management:** Manage property-related information.
- **Tenant Management:** Organise tenant information and interactions.
- **Maintenance Management:** Report and track maintenance requests.
- **Communication:** Improve communication between landlords and tenants.
- **Notifications:** Keep users informed about relevant updates.

*Note: Features are subject to refinement during the requirements engineering and design phases.*

## Technology Stack

| Component | Technology |
|---|---|
| Mobile Application | React Native |
| Web Application | React, TypeScript, Tailwind CSS |
| Frontend Language | TypeScript |
| Backend | Java 21, Spring Boot 3, Maven |
| Database | PostgreSQL |
| Infrastructure | Docker, Docker Compose, GitHub Actions |
| Machine Learning Service | Python, FastAPI |

## System Architecture

SmartBoard follows a modular architecture consisting of a cross-platform mobile application, a Java-based backend, a PostgreSQL database and a dedicated Python-based machine learning service.

## Project Structure

Monorepo. Each component has its own README with setup and run instructions.

```
backend/          Spring Boot 3 modular monolith (Java 21, Maven), system of record
web/              React + TypeScript + Tailwind CSS client for owners and admins
mobile/           React Native (Expo) + TypeScript client for tenants
ml-service/       FastAPI + scikit-learn service, called by the backend over REST
infrastructure/   local development infrastructure notes
docs/             architecture, database, API contracts, testing, design, meetings, decisions
landing/          marketing landing page (static HTML/CSS/JS)
.github/          CI workflows, issue and pull request templates
docker-compose.yml  local PostgreSQL, ML service and optional backend
```

## Getting Started

Prerequisites: Docker Desktop, JDK 21, Node.js 22 LTS (22.13 or newer; see `.nvmrc`), Python 3.12.

```
cp .env.example .env                       # set POSTGRES_PASSWORD and DB_PASSWORD
docker compose up -d postgres ml-service   # database and ML service
cd backend && ./mvnw spring-boot:run       # see backend/README.md
```

Then see `web/README.md` and `mobile/README.md` for the clients. Never commit `.env`.

Detailed setup for every component: [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md). Team workflow (branches, commits, pull requests, rebasing): [CONTRIBUTING.md](CONTRIBUTING.md).

## Project Information

- **Project:** SmartBoard
- **Module:** Agile Team Project (ATP)
- **Academic Institution:** Informatics Institute of Technology (IIT), Sri Lanka
- **Academic Year:** 2026/2027

## Team

| Member | Responsibility |
|---|---|
| Gavin | Agile & Quality Assurance |
| Mavinu | UI/UX & Product Design |
| Nadith | Requirements Engineering |
| Lehan | Cybersecurity & Privacy |
| Dinura | Ethics |

## Project Status

<code>Design phase complete. Implementation is starting: the repository foundation is in place; no business features are implemented yet.</code>

This repository is maintained as part of the Agile Team Project coursework.
