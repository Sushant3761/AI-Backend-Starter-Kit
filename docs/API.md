# API reference

Interactive and machine-readable references are generated from FastAPI at `/docs`, `/redoc`, and `/openapi.json`.

## Public endpoints

### `GET /`

Returns a short service message and `status: success`.

### `GET /health`

Returns `{"status":"healthy"}`. This is a process-level check and does not currently check database connectivity.

### `POST /users/register`

JSON request:

```json
{"username":"alex","email":"alex@example.com","password":"correct-horse-1"}
```

Returns 201 with `id`, `username`, `email`, and `is_active`. Password and password hash are never serialized. Invalid fields return 422; duplicate username/email returns 409.

### `POST /users/login`

Form encoded request, compatible with Swagger OAuth2 password flow:

```text
username=alex@example.com&password=correct-horse-1
```

Returns `{"access_token":"…","token_type":"bearer"}`. Invalid credentials return 401. The form field is called `username` by OAuth2, but the service treats it as the account email.

## Protected endpoint

### `GET /users/me`

Requires `Authorization: Bearer <access_token>`. Returns the authenticated user's public profile. Missing or invalid/expired tokens return 401; a valid token for a deleted user returns 404.
