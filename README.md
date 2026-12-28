# SecureWatch

**SecureWatch** is a cybersecurity project for analyzing authentication logs, identifying potentially suspicious login activity, and reviewing security events in a web dashboard.

The application combines a Python log-analysis engine, a FastAPI backend, a React frontend, SQLite storage, and containerized deployment.

> **Project status:** Core application, Docker implementation, CI pipeline, and automated Docker image publishing are implemented. Additional testing and security improvements are ongoing.

---

## Table of Contents

- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Architecture](#architecture)
- [API Endpoints](#api-endpoints)
- [Run with Docker](#run-with-docker)
- [Local Backend Testing](#local-backend-testing)
- [CI/CD](#cicd)
- [Project Structure](#project-structure)
- [Development Roadmap](#development-roadmap)
- [Learning Objectives](#learning-objectives)
- [Repository](#repository)

---

## Key Features

### Authentication log analysis

- Parses authentication log entries.
- Counts successful and failed login attempts.
- Groups failed attempts by IP address and username.
- Tracks usernames associated with IP addresses.
- Identifies successful logins following multiple failed attempts.
- Detects potential brute-force activity using a configurable time window.
- Implements password-spraying detection.
- Validates IP addresses and ignores malformed log entries.

### Security monitoring dashboard

- Displays authentication statistics.
- Provides historical analysis records.
- Displays suspicious IP addresses.
- Shows failed login attempts and brute-force classifications.
- Retrieves security events from the backend API.

### Backend and database

- REST API implemented with FastAPI.
- Authentication log analysis implemented in Python.
- SQLite database for persistent analysis history.
- Separate storage for analysis records and suspicious IP activity.
- UTC timestamps for stored records.
- Configurable database path through environment variables.

### Frontend

- React-based dashboard.
- Log analysis interface.
- Analysis history.
- Threat monitoring.
- Centralized backend API configuration.
- Loading, error, and empty states.

## Technology Stack

| Area | Technologies |
| --- | --- |
| Backend | Python 3.9, FastAPI, Uvicorn, Pydantic |
| Database | SQLite |
| Testing | Pytest |
| Frontend | React 19, JavaScript, Vite |
| Routing | React Router |
| Code quality | ESLint |
| Containers | Docker, Docker Compose |
| Web server | Nginx |
| CI/CD | GitHub Actions |
| Container registry | GitHub Container Registry (GHCR) |
| Source control | Git, GitHub |

## Architecture

SecureWatch uses a containerized frontend/backend architecture:

1. Users interact with the React dashboard in their browser.
2. Nginx serves the frontend and forwards API requests to the backend.
3. FastAPI receives authentication log data and processes it with the Python analysis engine.
4. Analysis results and suspicious IP records are stored in SQLite.
5. The frontend retrieves and displays the results through REST API endpoints.

### Infrastructure

- Frontend and backend run in separate Docker containers.
- Docker Compose manages application services.
- Nginx acts as a reverse proxy between the frontend and backend.
- SQLite data is stored in a persistent Docker named volume.
- Container health checks monitor service health.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | API status |
| `POST` | `/analyze` | Analyze authentication logs |
| `GET` | `/analyses` | Retrieve analysis history |
| `GET` | `/dashboard` | Retrieve aggregated statistics |
| `GET` | `/threats` | Retrieve suspicious IP records |

Interactive API documentation is available through FastAPI Swagger UI at:

<http://localhost:8000/docs>

### Example API request

```json
{
  "log_data": "2026-12-26 12:00:01 FAILED admin 192.168.1.60\n2026-12-26 12:00:05 FAILED admin 192.168.1.60"
}
```

## Run with Docker

### Requirements

- Docker Desktop or Docker Engine
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/ssamuuu/CybersecurityPlatform.git
cd CybersecurityPlatform
```

### 2. Build and start the application

```bash
docker compose up --build -d
```

### 3. Check container status

```bash
docker compose ps
```

### 4. Open the application

- Frontend: <http://localhost:8080>
- Backend API: <http://localhost:8000>
- API documentation: <http://localhost:8000/docs>

### 5. View logs

```bash
docker compose logs
```

### 6. Stop the application

```bash
docker compose down
```

SQLite data is stored in a Docker named volume so it persists across container recreation. Removing containers normally does not remove the named volume.

## Local Backend Testing

The backend currently includes **12 passing Pytest tests**.

Existing test coverage includes:

- Successful and failed login counting.
- Total login counting.
- Empty and malformed log data.
- Invalid IP addresses.
- Successful logins following multiple failed attempts.
- Brute-force detection.
- Detection with unsorted log entries.

Additional manual verification has covered:

- Docker Compose startup.
- Frontend/backend API communication.
- Container health checks.
- Database persistence across container recreation.
- Local Docker image builds.
- GHCR image publishing.

Further automated API, database, and container integration testing is planned.

Run the backend tests:

```bash
python -m pytest -v
```

## CI/CD

SecureWatch uses GitHub Actions to automate testing, frontend validation, and Docker image publishing.

The pipeline consists of three jobs:

### 1. Backend tests

- Sets up Python 3.9.
- Installs backend dependencies.
- Executes automated Pytest tests.

### 2. Frontend build

- Sets up Node.js 22.
- Installs dependencies using `npm ci`.
- Runs ESLint.
- Builds the React production application with Vite.

### 3. Docker image publishing

- Runs after successful backend and frontend jobs.
- Uses Docker Buildx.
- Builds backend and frontend Docker images.
- Authenticates to GHCR using `GITHUB_TOKEN`.
- Publishes images to GitHub Container Registry.

Published images use:

- `latest`
- The Git commit SHA for version identification

Docker image publishing is restricted to successful pushes to the `main` branch.

The project implements automated CI and container image delivery. Automated deployment to a production environment has not yet been implemented.

## Project Structure

```text
CybersecurityPlatform/
├── .github/
│   └── workflows/
│       └── ci.yml
├── SecureWatch/
│   ├── main.py
│   ├── log_analyzer.py
│   ├── database.py
│   └── requirements.txt
├── tests/
│   └── test_securewatch.py
├── practical/
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── package.json
│   └── src/
│       ├── App.jsx
│       ├── api.js
│       └── pages/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

## Development Roadmap

Planned improvements include:

- Expand automated backend and API testing.
- Improve detection accuracy and edge-case handling.
- Improve threat monitoring with filtering and severity classifications.
- Strengthen container security and hardening.
- Add Docker image vulnerability scanning.
- Improve deployment documentation and recovery procedures.
- Investigate Microsoft Entra ID integration using Microsoft Graph API.
- Explore threat-intelligence integrations.
- Investigate automated deployment to a test environment.

These features are planned and are not currently implemented.

## Learning Objectives

SecureWatch is developed as a hands-on learning project to improve practical skills in:

- Cybersecurity and authentication log analysis.
- Python and REST API development.
- Database design and persistence.
- Docker and container orchestration.
- Nginx reverse proxy configuration.
- Automated software testing.
- GitHub Actions and CI/CD.
- Docker image building and publishing.
- Software development and security best practices.

AI-assisted development was utilized in the project. Implementation, testing, and understanding the architecture played a key role in the learning process. The analyses were coded manually, with AI providing structure to the project, but without directly copying any code. Frontend was developed with AI.

## Repository

[GitHub – SecureWatch](https://github.com/ssamuuu/CybersecurityPlatform)
