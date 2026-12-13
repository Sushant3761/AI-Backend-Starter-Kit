# Architecture

## Request flow

```text
HTTP request → Router → Service → Repository → SQLAlchemy Session → Database
                    ↑                              ↑
              Pydantic schemas                get_db dependency
```

- **Router:** declares HTTP paths, request/response schemas, dependencies, and HTTP error translation.
- **Service:** enforces duplicate-account and credential rules; hashes passwords and creates tokens.
- **Repository:** performs ORM lookups and commits. Failed writes roll back before the error is propagated.
- **Database:** owns the engine and yields a request-scoped session that is closed after use.
- **Schemas:** validate request data and whitelist public response fields.
- **Core:** loads environment settings and contains password/JWT helpers.

The application creates SQLAlchemy tables on startup for the current SQLite starter. Production schema migrations are planned via Alembic.

## Authentication

Registration stores a Passlib bcrypt hash and never returns it. Login uses an OAuth2 form (`username` carries the user's email) and issues an HS256 JWT by default with a numeric user ID in `sub` and an expiration claim. `OAuth2PasswordBearer` extracts the bearer token for `/users/me`; verification restricts accepted algorithms to the configured algorithm and rejects malformed, expired, or missing-subject tokens.

## Configuration

`app/core/config.py` reads `.env` and process environment variables. `SECRET_KEY` is required. `DATABASE_URL`, `ALGORITHM`, and token lifetime have development defaults. Never use the example secret outside local setup.

## Boundaries

The service is synchronous and uses synchronous SQLAlchemy sessions. Uploaded documents, background jobs, external model providers, production migration management, and PostgreSQL are roadmap items, not current components.
