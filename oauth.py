
import os
import logging

from pathlib import Path
from dotenv import load_dotenv

from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import RedirectResponse, JSONResponse
from starlette.concurrency import run_in_threadpool

from authlib.integrations.starlette_client import OAuth

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database import SessionLocal
from models import User, OAuthAccount
from security import (
    create_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


load_dotenv(Path(__file__).resolve().parent / ".env")

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Google OAuth"])

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

GOOGLE_REDIRECT_URI = os.getenv(
    "GOOGLE_REDIRECT_URI",
    "http://localhost:8001/auth/google/callback"
)

GOOGLE_ENABLED = bool(
    GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET
)

oauth = OAuth()

if GOOGLE_ENABLED:

    oauth.register(
        name="google",
        client_id=GOOGLE_CLIENT_ID,
        client_secret=GOOGLE_CLIENT_SECRET,
        server_metadata_url=(
            "https://accounts.google.com/"
            ".well-known/openid-configuration"
        ),
        client_kwargs={
            "scope": "openid email profile",
            "code_challenge_method": "S256"
        }
    )


def find_or_create_google_user(userinfo):

    subject = userinfo.get("sub")
    email = userinfo.get("email")
    verified = userinfo.get("email_verified")

    if not subject or not email or verified is not True:
        raise HTTPException(
            status_code=401,
            detail="Google identity could not be verified"
        )

    email = email.strip().lower()

    name = (
        userinfo.get("name")
        or email.split("@")[0]
    ).strip()[:100]

    if len(email) > 254 or len(subject) > 255:
        raise HTTPException(
            status_code=400,
            detail="Invalid Google profile"
        )

    with SessionLocal() as db:

        account = db.scalar(
            select(OAuthAccount).where(
                OAuthAccount.provider == "google",
                OAuthAccount.provider_user_id == subject
            )
        )

        if account:

            user = db.get(User, account.user_id)

            if not user or not user.is_active:
                raise HTTPException(
                    status_code=401,
                    detail="Account unavailable"
                )

            return user.id

        existing_user = db.scalar(
            select(User).where(User.email == email)
        )

        if existing_user:
            raise HTTPException(
                status_code=409,
                detail=(
                    "An account with this email already exists. "
                    "Please use your original login method."
                )
            )

        try:

            user = User(
                name=name or "Google User",
                email=email,
                password_hash=None
            )

            db.add(user)
            db.flush()

            account = OAuthAccount(
                user_id=user.id,
                provider="google",
                provider_user_id=subject
            )

            db.add(account)
            db.commit()

            return user.id

        except IntegrityError:

            db.rollback()

            raise HTTPException(
                status_code=409,
                detail="Account creation conflict. Please retry."
            )


@router.get("/auth/google/status")
def google_status():

    return {"enabled": GOOGLE_ENABLED}


@router.get("/auth/google")
async def google_login(request: Request):

    if not GOOGLE_ENABLED:
        raise HTTPException(
            status_code=503,
            detail="Google login is not configured"
        )

    request.session.pop("oauth_user_id", None)

    return await oauth.google.authorize_redirect(
        request,
        GOOGLE_REDIRECT_URI
    )


@router.get("/auth/google/callback")
async def google_callback(request: Request):

    if not GOOGLE_ENABLED:
        raise HTTPException(
            status_code=503,
            detail="Google login is not configured"
        )

    try:

        token = await oauth.google.authorize_access_token(
            request
        )

        userinfo = token.get("userinfo")

        if not userinfo:
            raise HTTPException(
                status_code=401,
                detail="Missing Google identity"
            )

        user_id = await run_in_threadpool(
            find_or_create_google_user,
            dict(userinfo)
        )

        request.session.clear()
        request.session["oauth_user_id"] = user_id

        return RedirectResponse(
            url="/?oauth=success",
            status_code=303
        )

    except HTTPException:
        request.session.clear()
        raise

    except Exception:

        request.session.clear()
        logger.warning("Google authentication failed")

        return RedirectResponse(
            url="/?oauth=failed",
            status_code=303
        )


def get_active_user_id(user_id):

    with SessionLocal() as db:

        user = db.get(User, user_id)

        if not user or not user.is_active:
            raise HTTPException(
                status_code=401,
                detail="Account unavailable"
            )

        return user.id


@router.post("/auth/google/token")
async def google_token(request: Request):

    user_id = request.session.pop(
        "oauth_user_id",
        None
    )

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="No Google login session"
        )

    user_id = await run_in_threadpool(
        get_active_user_id,
        user_id
    )

    return JSONResponse(
        content={
            "access_token": create_access_token(user_id),
            "token_type": "bearer",
            "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
        },
        headers={"Cache-Control": "no-store"}
    )
