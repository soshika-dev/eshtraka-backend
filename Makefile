APP_NAME=app
VENV?=.venv

# Build and run with docker-compose
.PHONY: up down restart
up:
	docker compose --profile dev up --build -d
down:
	docker compose down
restart: down up

# Database migrations
.PHONY: db.migrate db.seed db.revision
db.migrate:
	docker compose exec api alembic upgrade head
db.revision:
	docker compose exec api alembic revision --autogenerate -m "$(m)"
db.seed:
	docker compose exec api python -m app.scripts.seed_demo

# Local development helpers
.PHONY: install
install:
	python -m venv $(VENV);
	$(VENV)/bin/pip install -r requirements.txt

# Code quality
.PHONY: lint format test coverage
lint:
	pre-commit run --all-files
format:
	black app tests
	isort app tests

test:
	pytest -q --disable-warnings

coverage:
	pytest --cov=app --cov-report=term-missing
