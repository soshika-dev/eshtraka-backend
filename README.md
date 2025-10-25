# E-Commerce Backend

This repository contains a clean‑architecture–inspired e‑commerce backend built with **Flask 3.x** and **Python 3.11**.  It’s designed to demonstrate a layered approach separating your core business logic from infrastructure concerns such as databases or HTTP.  While the implementation here is simplified for demonstration purposes, the architecture lays the groundwork for a production‑ready API.

## Architecture Overview

The codebase follows the principles of **Clean Architecture (Hexagonal)**.  Each layer has a specific responsibility:

- **domain/** – Pure business logic.  Entities, value objects, services and domain events live here.
- **application/** – Use‑case orchestrators (interactors), DTOs and interfaces.  These interact with the domain through ports (interfaces) and coordinate persistence and external calls.
- **infrastructure/** – Concrete implementations of ports.  This includes SQLAlchemy repositories, Redis cache, Celery messaging, password hashing, and a dummy payment gateway.
- **interfaces/** – HTTP layer built with Flask.  Blueprints expose REST endpoints; schemas define request/response validation; middleware handles cross‑cutting concerns such as auth and error handling.
- **config/** – Application settings, dependency wiring and logging configuration.

The project is packaged as a typical Python module under `app/`.  Tests live in the `tests/` folder and include unit tests for domain/application layers as well as integration tests that spin up the API against a test database.

## Quickstart (Docker)

1. **Clone the repository** and copy `.env.example` to `.env`, adjusting values if necessary.
2. **Build and start services**: run `docker compose --profile dev up --build` from the project root.  This launches the API, MariaDB, Redis and Celery (if enabled).
3. **Apply database migrations**: inside the container run `make db.migrate` to create tables.
4. **Seed sample data** (optional): run `make db.seed` to insert demo categories, products, users and coupons.
5. **Visit the API**: open `http://localhost:8000/docs` for Swagger UI or `http://localhost:8000/redoc` for Redoc.  Health checks are exposed on `/health`.

## Running Locally

To run the API directly on your host machine without Docker:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # update connection strings
alembic upgrade head
python app/main.py
```

See `Makefile` for additional helper commands (linting, formatting, testing, etc.).  The API will start on `localhost:8000` by default.

## Folder Structure

```
backend/
  app/
    config/            # Settings, logging, DI container
    domain/            # Entities, value objects, services, events
    application/       # Use cases (interactors), DTOs, ports/interfaces
    infrastructure/    # Database models, repositories, cache, payment, security
    interfaces/        # Flask API blueprints, schemas, middleware, docs
    main.py            # Application factory and entrypoint
  tests/               # Unit, integration and e2e tests
  migrations/          # Alembic migration scripts
  Dockerfile           # Production image
  docker-compose.yml   # Multi‑service configuration (dev/prod)
  .env.example         # Environment variables template
  Makefile             # Helper commands
  pyproject.toml       # Dependencies and tooling configuration
  pre-commit-config.yaml
  README.md            # This file
```

## Environment Variables

All configuration is driven through environment variables loaded via Pydantic Settings.  See `.env.example` for a comprehensive list.  Key settings include database credentials, Redis toggles, JWT secrets, rate limits and feature flags.

## OpenAPI Documentation

The API is documented using **OpenAPI 3.1** and served at `/docs` (Swagger UI) and `/redoc` (Redoc).  Schemas are generated from Pydantic models and integrated with Flask‑Smorest for automatic docs.  A Postman/Thunder client collection can be generated from the OpenAPI specification.

## Testing

Tests are written with **pytest** and organised into unit, integration and end‑to‑end categories.  The domain and application layers should achieve high coverage (goals: ≥90%), while overall coverage should exceed 75%.  Factories and fixtures facilitate seeding test data and spinning up the app with a test MariaDB instance.  Use `make test` to run the full suite.

## Contribution

While this project is a simplified demonstration, contributions to expand features or improve test coverage are welcome.  Please adhere to the clean architecture boundaries when adding new functionality: new services should live in the domain layer, ports in the application layer, and implementations in infrastructure.
