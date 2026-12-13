from app.core.security import create_access_token, verify_access_token


def test_jwt_generation_and_verification():
    token = create_access_token({"sub": "42"})
    assert verify_access_token(token) == "42"


def test_invalid_jwt_is_rejected():
    assert verify_access_token("invalid.token.value") is None
