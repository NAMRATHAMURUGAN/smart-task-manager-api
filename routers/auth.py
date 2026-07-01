from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import logging

from models.database import SessionLocal
from models.user import User

from schemas.user_schema import UserCreate

from services.auth_service import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter()


# ------------------------
# Register
# ------------------------

@router.post("/register")
def register(user: UserCreate):

    db: Session = SessionLocal()

    existing = db.query(User).filter(
        User.username == user.username
    ).first()

    if existing:

        logging.warning(
            f"Registration failed. Username '{user.username}' already exists."
        )

        db.close()

        return {
            "message": "Username already exists"
        }

    new_user = User(
        username=user.username,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    logging.info(
        f"User '{user.username}' registered successfully."
    )

    db.close()

    return {
        "message": "User Registered Successfully"
    }


# ------------------------
# Login
# ------------------------

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.username == form_data.username
    ).first()

    if not user:

        logging.warning(
            f"Login failed. Username '{form_data.username}' not found."
        )

        db.close()

        return {
            "message": "Invalid Username"
        }

    if not verify_password(
        form_data.password,
        user.hashed_password
    ):

        logging.warning(
            f"Login failed. Incorrect password for '{form_data.username}'."
        )

        db.close()

        return {
            "message": "Invalid Password"
        }

    token = create_access_token(
        {
            "sub": user.username
        }
    )

    logging.info(
        f"User '{user.username}' logged in successfully."
    )

    db.close()

    return {
        "access_token": token,
        "token_type": "bearer"
    }