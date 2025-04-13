# Setup

## Install dependencies

`poetry install`

## Active virtual env shell

`poetry shell`

## Run the project

`uvicorn app.main:app  --host 127.0.0.1 --port 8000 --reload`

## Swagger Docs

`localhost:8000/docs`

# Migrations

### Create Migration

`alembic revision --autogenerate -m "<migration message>"`

### Apply Migrations

`alembic upgrade head`

# Docker Setup

`docker-compose up -d`

Adminer UI: `localhost:90`
API Docs: `localhost:8000/docs`
