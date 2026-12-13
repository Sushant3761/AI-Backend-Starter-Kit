from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

class UserService:

    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def register_user(self, user_data: dict[str, str]):

        # Check existing email
        existing_email = self.repository.get_by_email(
            user_data["email"]
        )

        if existing_email:
            raise ValueError("Email already registered")

        # Check existing username
        existing_username = self.repository.get_by_username(
            user_data["username"]
        )

        if existing_username:
            raise ValueError("Username already taken")

        # Build a separate persistence payload so callers retain their input.
        user_to_create = {
            key: value for key, value in user_data.items() if key != "password"
        }
        user_to_create["hashed_password"] = hash_password(user_data["password"])

        # Save user
        return self.repository.create(user_to_create)


    def login_user(self, email: str, password: str) -> dict[str, str]:
        user = self.repository.get_by_email(email)

        if not user:
            raise ValueError("Invalid email or password")

        if not verify_password(password, user.hashed_password):
            raise ValueError("Invalid email or password")

        access_token = create_access_token(
            data={"sub": str(user.id)}
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
