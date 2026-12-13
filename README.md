# AI Backend Starter Kit

A small FastAPI backend starter with email and username registration, bcrypt password hashing, OAuth2 password-form login, and JWT-protected user profiles. The current release is a learning and extension foundation; document processing and AI features are planned work.

## Objectives

- Provide a clear Router → Service → Repository → Database example.
- Keep configuration outside source code.
- Offer a working authentication API that can be extended safely.

## Implemented features

- FastAPI app with `/`, `/health`, and interactive OpenAPI documentation.
- Pydantic Settings configuration and SQLAlchemy database sessions.
- SQLite by default, with a configurable SQLAlchemy database URL.
- User registration with unique email and username checks.
- bcrypt password hashing; password hashes are excluded from API responses.
- OAuth2 password bearer login and signed JWT access tokens (30 minute default).
- Protected `GET /users/me` profile endpoint.
- Pytest coverage for API and security behavior using an isolated in-memory SQLite database.

## Technology

Python, FastAPI, Pydantic Settings, SQLAlchemy, SQLite, Passlib/bcrypt, python-jose, Pytest, and HTTPX.

## Architecture and structure

Routers handle HTTP and translate expected errors. Services apply registration and login rules. Repositories perform SQLAlchemy queries and writes. Database configuration owns the engine and session dependency. Pydantic schemas validate inputs and shape responses.

```text
.
├── app/
│   ├── core/             # Settings and password/JWT helpers
│   ├── database/         # SQLAlchemy base, engine, session dependency
│   ├── models/           # ORM models
│   ├── repositories/     # Database queries and persistence
│   ├── routers/          # FastAPI endpoints
│   ├── schemas/          # Request and response models
│   ├── services/         # Registration and authentication rules
│   └── main.py           # Application and health routes
├── docs/
│   ├── API.md
│   └── ARCHITECTURE.md
├── tests/                # API integration tests
├── .env.example
├── requirements.txt
└── requirements-dev.txt
```

Two root-level security tests (`test_jwt.py`, `test_security.py`) cover token and password helpers.

## Prerequisites

Python 3.10 or later and pip. Use a supported Python version for all dependencies; Python 3.14 may require newer dependency releases than older pins.

## Install

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
Copy-Item .env.example .env
```

### Linux/macOS

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
cp .env.example .env
```

Edit `.env` and set `SECRET_KEY` to a new random value. For example, generate one with `python -c "import secrets; print(secrets.token_urlsafe(48))"`. Keep `.env` private; never commit it. The example key is a placeholder and must not be used for deployment.

## Run the application

With the virtual environment active, from the project root:

```sh
uvicorn app.main:app --reload
```

The default database is `sqlite:///./ai_backend.db`; tables are created at application startup. Open Swagger UI at <http://127.0.0.1:8000/docs>, ReDoc at <http://127.0.0.1:8000/redoc>, and the OpenAPI schema at `/openapi.json`.

## API

| Method | Path | Authentication | Purpose |
| --- | --- | --- | --- |
| GET | `/` | None | Service welcome/status response |
| GET | `/health` | None | Process health response |
| POST | `/users/register` | None | Create a user; returns 201 |
| POST | `/users/login` | None | OAuth2 form login and JWT issuance |
| GET | `/users/me` | Bearer token | Return the authenticated user's profile |

### Register

```sh
curl -X POST http://127.0.0.1:8000/users/register \
  -H 'Content-Type: application/json' \
  -d '{"username":"alex","email":"alex@example.com","password":"correct-horse-1"}'
```

The password must be at least eight characters; usernames are 3–50 characters. Email uses `EmailStr` validation. Duplicate emails or usernames return 409.

### Login

The endpoint follows OAuth2 Password Bearer conventions. It expects form fields named `username` (the account email) and `password`, matching Swagger's Authorize flow:

```sh
curl -X POST http://127.0.0.1:8000/users/login \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -d 'username=alex%40example.com&password=correct-horse-1'
```

The response contains `access_token` and `token_type`. Send the token to protected routes as `Authorization: Bearer <access_token>`. Tokens are signed with the configured secret and algorithm and expire after `ACCESS_TOKEN_EXPIRE_MINUTES` (30 by default). Invalid credentials or tokens return 401.

### Profile

```sh
curl http://127.0.0.1:8000/users/me \
  -H 'Authorization: Bearer <access_token>'
```

See [docs/API.md](docs/API.md) for response examples and error details.

## Database

SQLite is the local default. Set `DATABASE_URL` in `.env` to another SQLAlchemy URL when using an appropriate installed database driver. This starter currently creates tables with SQLAlchemy metadata at startup. Alembic migrations and PostgreSQL setup are planned, not implemented. Back up or remove local database files yourself; these files are ignored by Git.

## Tests

Install development dependencies with `pip install -r requirements-dev.txt`, then run:

```sh
python -m pytest
```

API tests use a fresh in-memory SQLite database; they do not read or write the configured development database.

## Security considerations

- Keep `.env` and all production secrets out of version control.
- Generate a unique, high-entropy `SECRET_KEY` for each environment and rotate it if exposed.
- Use HTTPS, a production-grade database, backups, and deployment secret management in production.
- The current login flow is suitable as a starter, not a complete production identity system (no rate limiting, email verification, refresh tokens, password reset, or account lockout).
- Never log passwords, tokens, or password hashes.

## Roadmap

Planned: PDF upload and safe file handling, PDF text extraction with PyMuPDF, AI document summarization and question answering, LLM integration, PostgreSQL, Alembic migrations, Docker, and expanded Pytest coverage. These are not currently implemented.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep changes focused, add tests for behavior changes, and do not commit secrets, databases, virtual environments, or generated caches.

## License

Released under the MIT License; see [LICENSE](LICENSE).
