
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jwt.exceptions import InvalidTokenError

from database import SessionLocal
from models import User
from schemas import UserResponse
from security import decode_access_token


bearer_scheme = HTTPBearer(auto_error=False)


def authentication_error():
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired access token",
        headers={"WWW-Authenticate": "Bearer"}
    )


def authenticate_token(token: str) -> UserResponse:

    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])

    except InvalidTokenError:
        raise authentication_error()

    with SessionLocal() as db:

        user = db.get(User, user_id)

        if user is None or not user.is_active:
            raise authentication_error()

        return UserResponse.model_validate(user)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None
        = Depends(bearer_scheme)
) -> UserResponse:

    if credentials is None:
        raise authentication_error()

    return authenticate_token(credentials.credentials)
