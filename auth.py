
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status
)

from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database import get_db
from models import User

from schemas import (
    UserRegister,
    UserLogin,
    UserResponse,
    TokenResponse
)

from security import (
    hash_password,
    verify_password,
    create_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

from dependencies import get_current_user


router = APIRouter(tags=["Authentication"])

DUMMY_PASSWORD_HASH = hash_password(
    "dummy-password-not-for-authentication"
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):

    existing_user = db.scalar(
        select(User).where(
            User.email == user_data.email
        )
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password)
    )

    try:
        db.add(new_user)
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Registration conflict"
        )

    db.refresh(new_user)

    return new_user


@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    user_data: UserLogin,
    response: Response,
    db: Session = Depends(get_db)
):

    user = db.scalar(
        select(User).where(
            User.email == user_data.email
        )
    )

    stored_hash = (
        user.password_hash
        if user and user.password_hash
        else DUMMY_PASSWORD_HASH
    )

    password_valid = verify_password(
        user_data.password,
        stored_hash
    )

    if (
        user is None
        or not user.password_hash
        or not password_valid
        or not user.is_active
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(user.id)

    response.headers["Cache-Control"] = "no-store"

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )


@router.get(
    "/me",
    response_model=UserResponse
)
def get_profile(
    current_user: UserResponse = Depends(get_current_user)
):

    return current_user
