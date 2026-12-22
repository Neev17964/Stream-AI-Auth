
import os
import json
import time
import asyncio
import logging

from pathlib import Path
from contextlib import asynccontextmanager
from dotenv import load_dotenv

from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    WebSocket,
    WebSocketDisconnect
)

from fastapi.responses import (
    FileResponse,
    StreamingResponse
)

from pydantic import BaseModel, Field
from starlette.middleware.sessions import SessionMiddleware
from starlette.concurrency import run_in_threadpool

from database import Base, engine
import models

from schemas import UserResponse
from auth import router as auth_router
from oauth import router as oauth_router

from dependencies import (
    get_current_user,
    authenticate_token
)

from llm_service import (
    get_response,
    stream_response
)


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

logger = logging.getLogger(__name__)

SESSION_SECRET_KEY = os.getenv("SESSION_SECRET_KEY")
APP_ENV = os.getenv("APP_ENV", "development")

if not SESSION_SECRET_KEY or len(SESSION_SECRET_KEY) < 32:
    raise RuntimeError(
        "SESSION_SECRET_KEY must contain at least 32 characters"
    )

ALLOWED_ORIGINS = {
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:8001,http://127.0.0.1:8001"
    ).split(",")
    if origin.strip()
}


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    print("Database tables initialized successfully!")

    try:
        yield

    finally:
        engine.dispose()
        print("Database connections closed.")


app = FastAPI(
    title="StreamAI Auth",
    description="Authenticated asynchronous AI chatbot",
    version="2.0.0",
    lifespan=lifespan
)


app.add_middleware(
    SessionMiddleware,
    secret_key=SESSION_SECRET_KEY,
    session_cookie="streamai_oauth",
    max_age=600,
    same_site="lax",
    https_only=APP_ENV == "production"
)


app.include_router(auth_router)
app.include_router(oauth_router)


class PromptRequest(BaseModel):

    prompt: str = Field(
        min_length=1,
        max_length=8000
    )


def validate_prompt(prompt: str) -> str:

    prompt = prompt.strip()

    if not prompt or len(prompt) > 8000:
        raise HTTPException(
            status_code=400,
            detail="Prompt must contain 1 to 8000 characters"
        )

    return prompt


@app.get("/")
def home():

    return FileResponse(
        BASE_DIR / "static" / "index.html"
    )


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "service": "StreamAI Auth"
    }


@app.post("/chat")
async def chat(
    request: PromptRequest,
    current_user: UserResponse = Depends(get_current_user)
):

    prompt = validate_prompt(request.prompt)

    start = time.perf_counter()

    try:

        response = await get_response(prompt)

        return {
            "response": response,
            "response_time": round(
                time.perf_counter() - start,
                3
            ),
            "mode": "REST"
        }

    except Exception:

        logger.warning("REST LLM request failed")

        raise HTTPException(
            status_code=502,
            detail="LLM service is unavailable"
        )


async def generate_sse(prompt: str):

    try:

        async for chunk in stream_response(prompt):

            yield (
                "data: "
                + json.dumps({"content": chunk})
                + "\n\n"
            )

        yield "event: done\ndata: {}\n\n"

    except Exception:

        logger.warning("SSE LLM request failed")

        yield (
            "event: error\n"
            'data: {"message": "LLM service is unavailable"}\n\n'
        )


@app.post("/chat/stream")
async def chat_stream(
    request: PromptRequest,
    current_user: UserResponse = Depends(get_current_user)
):

    prompt = validate_prompt(request.prompt)

    return StreamingResponse(
        generate_sse(prompt),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )


@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):

    origin = websocket.headers.get("origin")

    if origin and origin not in ALLOWED_ORIGINS:
        await websocket.close(code=1008)
        return

    await websocket.accept()

    try:

        # Require authentication as the first message.
        try:

            auth_message = await asyncio.wait_for(
                websocket.receive_json(),
                timeout=10
            )

        except (asyncio.TimeoutError, ValueError):

            await websocket.close(code=1008)
            return

        if (
            not isinstance(auth_message, dict)
            or auth_message.get("type") != "auth"
            or not isinstance(auth_message.get("token"), str)
        ):

            await websocket.close(code=1008)
            return

        token = auth_message["token"]

        try:

            await run_in_threadpool(
                authenticate_token,
                token
            )

        except HTTPException:

            await websocket.send_json({
                "type": "error",
                "message": "Authentication failed"
            })

            await websocket.close(code=1008)
            return

        await websocket.send_json({
            "type": "authenticated"
        })

        while True:

            message = await websocket.receive_text()

            # Revalidate the token and account before each prompt.
            try:

                await run_in_threadpool(
                    authenticate_token,
                    token
                )

            except HTTPException:

                await websocket.send_json({
                    "type": "error",
                    "message": "Session expired or account unavailable"
                })

                await websocket.close(code=1008)
                return

            prompt = message.strip()

            if not prompt or len(prompt) > 8000:

                await websocket.send_json({
                    "type": "error",
                    "message": "Invalid prompt length"
                })

                continue

            try:

                async for chunk in stream_response(prompt):

                    await websocket.send_json({
                        "type": "chunk",
                        "content": chunk
                    })

                await websocket.send_json({
                    "type": "done"
                })

            except WebSocketDisconnect:
                return

            except Exception:

                logger.warning("WebSocket LLM request failed")

                await websocket.send_json({
                    "type": "error",
                    "message": "LLM service is unavailable"
                })

    except WebSocketDisconnect:
        pass
