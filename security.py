from argon2 import PasswordHasher
from argon2.exceptions import (
    VerifyMismatchError,
    VerificationError,
    InvalidHashError
)
from argon2.low_level import Type

password_hasher = PasswordHasher(
    time_cost=3,
    memory_cost=65536,
    parallelism=4,
    hash_len=32,
    salt_len=16,
    type=Type.ID
)

def hash_password(password: str) -> str:
    return password_hasher.hash(password)

def verify_password(
    plain_password: str,
    hashed_password: str | None
) -> bool:

    if not hashed_password:
        return False

    try:
        return password_hasher.verify(
            hashed_password,
            plain_password
        )

    except (
        VerifyMismatchError,
        VerificationError,
        InvalidHashError
    ):
        return False

    from security import hash_password, verify_password


#Testing 

# password = "Lucario@123"

# hashed = hash_password(password)

# print(hashed)

# print(verify_password(password, hashed))

# print(verify_password("WrongPassword", hashed))

import os
import jwt

from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone
from uuid import uuid4

from jwt.exceptions import (
    ExpiredSignatureError,
    InvalidTokenError
)

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

ALGORITHM = os.getenv(
    "JWT_ALGORITHM",
    "HS256"
)

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30")
)

if not SECRET_KEY or len(SECRET_KEY.encode()) < 32:
    raise RuntimeError(
        "JWT_SECRET_KEY must contain at least 32 bytes"
    )

if ALGORITHM != "HS256":
    raise RuntimeError("Unsupported JWT algorithm")

if ACCESS_TOKEN_EXPIRE_MINUTES <= 0:
    raise RuntimeError("Invalid token expiration time")

def create_access_token(
    user_id: int,
    expires_delta: timedelta | None = None
) -> str:

    now = datetime.now(timezone.utc)

    if expires_delta is None:
        expires_delta = timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )

    expire = now + expires_delta

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": expire,
        "jti": str(uuid4()),
        "type": "access"
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

def decode_access_token(token: str) -> dict:

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={
                "require": [
                    "sub",
                    "iat",
                    "exp",
                    "jti",
                    "type"
                ]
            }
        )

        if payload.get("type") != "access":
            raise InvalidTokenError(
                "Invalid token type"
            )

        subject = payload["sub"]

        if (
            not isinstance(subject, str)
            or not subject.isascii()
            or not subject.isdigit()
            or len(subject) > 10
            or not 1 <= int(subject) <= 2147483647
        ):
            raise InvalidTokenError(
                "Invalid user ID"
            )

        return payload

    except ExpiredSignatureError as exc:
        raise InvalidTokenError(
            "Access token has expired"
        ) from exc

    from security import (
    create_access_token,
    decode_access_token
)
