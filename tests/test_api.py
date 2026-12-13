def register(client, username="sample-user", email="sample@example.com"):
    return client.post(
        "/users/register",
        json={"username": username, "email": email, "password": "correct-horse-1"},
    )


def login(client, email="sample@example.com", password="correct-horse-1"):
    return client.post(
        "/users/login",
        data={"username": email, "password": password},
    )


def test_root_and_health(client):
    assert client.get("/").json()["status"] == "success"
    assert client.get("/health").json() == {"status": "healthy"}


def test_registration_and_password_not_returned(client):
    response = register(client)
    assert response.status_code == 201
    assert response.json()["email"] == "sample@example.com"
    assert "password" not in response.json()
    assert "hashed_password" not in response.json()


def test_duplicate_registration_is_conflict(client):
    assert register(client).status_code == 201
    duplicate_email = register(client, username="other-user")
    duplicate_username = register(client, email="other@example.com")
    assert duplicate_email.status_code == 409
    assert duplicate_username.status_code == 409


def test_successful_login_and_protected_profile(client):
    register(client)
    response = login(client)
    assert response.status_code == 200
    token = response.json()["access_token"]
    profile = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert profile.status_code == 200
    assert profile.json()["email"] == "sample@example.com"


def test_invalid_login(client):
    register(client)
    assert login(client, password="wrong-password").status_code == 401
    assert login(client, email="missing@example.com").status_code == 401


def test_profile_requires_valid_token(client):
    assert client.get("/users/me").status_code == 401
    response = client.get(
        "/users/me", headers={"Authorization": "Bearer invalid.token.value"}
    )
    assert response.status_code == 401


def test_swagger_is_available(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/users/login" in response.json()["paths"]
