# Remote Job Tracker v3

FastAPI service for storing remote job listings, fetching jobs from Remotive, and exposing a small HTTP API backed by SQLite or PostgreSQL.

## Requirements

- Python 3.12
- Docker Desktop for the Docker workflow
- PostgreSQL 16 if you want to run the app locally against Postgres

## Configuration

The app reads database settings from environment variables in `.env`.

Supported variables:

- `DATABASE_URL`: optional full SQLAlchemy database URL override
- `DATABASE_BACKEND`: `sqlite` or `postgresql`
- `DB_DRIVER`: SQLAlchemy PostgreSQL driver, defaults to `psycopg`
- `DB_HOST`: PostgreSQL host
- `DB_PORT`: PostgreSQL port
- `POSTGRES_DB`: PostgreSQL database name
- `POSTGRES_USER`: PostgreSQL username
- `POSTGRES_PASSWORD`: PostgreSQL password
- `SQLITE_PATH`: SQLite file path when `DATABASE_BACKEND=sqlite`

If `DATABASE_URL` is set, it takes priority. Otherwise the app builds the database URL from the individual variables above.

## Local Setup

1. Create a virtual environment and activate it.
2. Install dependencies with `python -m pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`.

### Local SQLite

Use these values in `.env`:

```env
DATABASE_BACKEND=sqlite
SQLITE_PATH=./jobs.db
```

Then start the API:

```bash
uvicorn app.main:app --reload
```

The app will create `jobs.db` automatically.

### Local PostgreSQL

Start PostgreSQL locally and create a database that matches your `.env` values. For a typical local setup, use:

```env
DATABASE_BACKEND=postgresql
DB_DRIVER=psycopg
DB_HOST=localhost
DB_PORT=5432
POSTGRES_DB=jobtracker
POSTGRES_USER=jobuser
POSTGRES_PASSWORD=jobpassword
```

Install dependencies if you have not already:

```bash
python -m pip install -r requirements.txt
```

Then run:

```bash
uvicorn app.main:app --reload
```

## Docker Setup

The provided Compose stack runs the API and PostgreSQL together. The default `.env.example` values are set up for Docker, where the API connects to Postgres at `db:5432`.

1. Copy `.env.example` to `.env`.
2. Start the stack:

```bash
docker compose up --build
```

Useful commands:

```bash
docker compose down
docker compose down -v
docker compose logs -f api
docker compose logs -f db
```

The database service has a healthcheck, and the API waits for Postgres to become healthy before starting.

## API Endpoints

- `GET /`
- `GET /health`
- `GET /health/db`
- `GET /jobs`
- `POST /jobs`
- `POST /jobs/fetch`
