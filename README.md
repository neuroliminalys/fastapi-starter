# FastAPI & Alembic starter

## Technical stack

This starter includes :

- FastAPI (API)
- SQLAlchemy (ORM)
- Alembic (Migration tool)
- Uvicorn (ASGI / Webserver)
- Poetry (Project manager)
- Support for SQLite (with Foreign keys)

And is using Clean Architecture (with some adaptations)

## Prerequisites

- Python 3.14+

## Project tree overview

```text
.
├── alembic / Migration tool
│   ├── env.py / Alembic config file
│   ├── README
│   ├── script.py.mako
│   └── versions / Migrations scripts
├── alembic.ini
├── poetry.lock / Poetry config for clean install (equivalent to package-lock in NodeJS)
├── pyproject.toml / Poetry config
├── README.md
└── src / Project root
    ├── application / Presentation layer
    │   ├── dto / Data Transfer Objects
    │   ├── interfaces / Adapters for the app's communication between layers
    │   ├── services / Application's request logic layer
    │   └── usecases / Application's request user access logic
    ├── domain / Business concepts layer
    │   ├── entities / ORM oriented models
    │   │   └── __init__.py / You must specify the entities imports here for Alembic
    │   ├── exceptions / Custom exceptions
    ├── infrastructure / Persistence and configuration
    │   ├── config / Configuration of the app
    │   │   ├── app.py / Configuration of the app (routers declaration, etc)
    │   │   ├── cors.py / CORS policy
    │   │   ├── lifespan.py / Lifecycle of the application
    │   │   ├── logger.py / Logger handler
    │   │   ├── settings.py / Model of the .env file
    │   │   └── sql_alchemy_database.py / SQLAlchemy (ORM) coupled database model
    │   └── repositories / Application's request ORM logic
    ├── main.py
    ├── presentation / HTTP Routes and dependencies
    │   ├── dependencies / Dependencies of a router's request
    │   └── routes / API's endpoints list by theme
    │       ├── health.py
    └── tests / Tests layer
        ├── integration / Integration tests layer
        ├── unit / Unit tests layer
        └── conftest.py / fixtures and configuration of tests
```

## Initializing the template

Note: commands are for Linux or GitBash :

### Running the API

1. Install all project's dependencies `poetry install` (while you are in root)
2. Create a copy of .env.example named .env (`cp .env.example .env`) and complete it
3. Start the API `poetry run uvicorn src.main:app --reload --host "<address>" --port "<port>" --env-file '.env'`

### Database migrations

1. Create a database migration `poetry run alembic revision --autogenerate -m <name>`
2. Apply your migration `poetry run alembic upgrade head`

## Dotenv dissect

- `PORT=8080` : Port of the app. Mainly used by Docker and may be used by the ASGI (Uvicorn)
- `DATABASE_URL="sqlite:///./database.db"` : URL or path of the database. It is composed of `<dialect+driver>:///<address or path>`
- `DEBUG=false` : Whether you want to see debug logs or not
- `CORS_ALLOWED_METHODS='["*"]'` : Allowed methods of the CORS, default is all (*)
- `CORS_ALLOWED_ORIGINS='["http://localhost:3000"]'` : Allowed origins of the CORS
- `CORS_ALLOWED_HEADERS='["*"]'` : Allowed headers of the CORS

## Tests

This starter uses :

| Name       | Purpose                                 |
| ---------- | --------------------------------------- |
| Pytest     | Library for writing and executing tests |
| Pytest-cov | Check the coverage of the project       |
| httpx2     | HTTP Client for the tests               |

It aims to cover :

- unit tests
- integration tests

Fixtures should be declared in conftest.py.
Models or anything else that requires import in other tests should be declared in common.py.

To run coverage check : `poetry run pytest --cov=src --cov-report=term-missing --cov-fail-under=<your minimum cover>`
To run tests : `poetry run pytest`

## TIPS

### Settings.py modifications crashes the app because of LRU cache

After a modification of settings and since .env is stored in LRU cache, you may want to clear it by using using `poetry run uvicorn src.main:app --reload --reload-include '.env'`

### Starting the API with Uvicorn using the .env port (Linux and GitBash)

`poetry run uvicorn src.main:app --reload --host "127.0.0.1" --port "$(cat .env | grep -m 1 "^PORT=" | cut -d= -f2-)" --env-file '.env'`
