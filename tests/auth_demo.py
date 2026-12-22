
from uuid import uuid4
from datetime import timedelta
from unittest.mock import patch, AsyncMock

from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect
from sqlalchemy import select

from main import app
from database import SessionLocal
from models import User
from security import create_access_token


TEST_EMAIL = f"auth-test-{uuid4().hex}@example.com"
TEST_PASSWORD = "LucarioTest@123"

TEST_USER = {
    "name": "Auth Test User",
    "email": TEST_EMAIL,
    "password": TEST_PASSWORD
}


async def fake_stream(prompt):

    yield "Hello "
    yield "from StreamAI"


def run_tests(client):

    # Test 1: Registration
    response = client.post("/register", json=TEST_USER)

    assert response.status_code == 201, response.text

    user = response.json()
    user_id = user["id"]

    assert "password_hash" not in user
    assert "password" not in user

    print("PASS 1: Registration")


    # Test 2: Duplicate registration
    response = client.post("/register", json=TEST_USER)

    assert response.status_code == 409

    print("PASS 2: Duplicate registration rejected")


    # Test 3: Login
    response = client.post("/login", json={
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD
    })

    assert response.status_code == 200, response.text

    token = response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    print("PASS 3: Login and JWT issuance")


    # Test 4: Wrong password
    response = client.post("/login", json={
        "email": TEST_EMAIL,
        "password": "WrongPassword"
    })

    assert response.status_code == 401

    print("PASS 4: Wrong password rejected")


    # Test 5: Unknown email
    response = client.post("/login", json={
        "email": f"{uuid4().hex}@example.com",
        "password": TEST_PASSWORD
    })

    assert response.status_code == 401

    print("PASS 5: Unknown account rejected")


    # Test 6: Authenticated profile
    response = client.get("/me", headers=headers)

    assert response.status_code == 200
    assert response.json()["id"] == user_id
    assert response.json()["email"] == TEST_EMAIL
    assert "password_hash" not in response.json()

    print("PASS 6: Authenticated profile")


    # Test 7: Missing token
    assert client.get("/me").status_code == 401

    print("PASS 7: Missing token rejected")


    # Test 8: Invalid token
    response = client.get("/me", headers={
        "Authorization": "Bearer invalid.jwt.token"
    })

    assert response.status_code == 401

    print("PASS 8: Invalid token rejected")


    # Test 9: Expired token
    expired = create_access_token(
        user_id,
        timedelta(seconds=-10)
    )

    response = client.get("/me", headers={
        "Authorization": f"Bearer {expired}"
    })

    assert response.status_code == 401

    print("PASS 9: Expired token rejected")


    # Test 10: Unauthenticated REST
    response = client.post("/chat", json={
        "prompt": "Hello"
    })

    assert response.status_code == 401

    print("PASS 10: REST protected")


    # Test 11: Authenticated REST
    with patch(
        "main.get_response",
        new=AsyncMock(return_value="Hello from StreamAI")
    ):

        response = client.post(
            "/chat",
            json={"prompt": "Hello"},
            headers=headers
        )

        assert response.status_code == 200

        assert (
            response.json()["response"]
            == "Hello from StreamAI"
        )

    print("PASS 11: Authenticated REST")


    # Test 12: Unauthenticated SSE
    response = client.post(
        "/chat/stream",
        json={"prompt": "Hello"}
    )

    assert response.status_code == 401

    print("PASS 12: SSE protected")


    # Test 13: Authenticated SSE
    with patch("main.stream_response", new=fake_stream):

        response = client.post(
            "/chat/stream",
            json={"prompt": "Hello"},
            headers=headers
        )

        assert response.status_code == 200
        assert "Hello " in response.text
        assert "from StreamAI" in response.text
        assert "event: done" in response.text

    print("PASS 13: Authenticated SSE")


    # Test 14: Unauthenticated WebSocket
    with client.websocket_connect("/ws/chat") as ws:

        ws.send_json({
            "type": "auth",
            "token": "invalid.jwt.token"
        })

        message = ws.receive_json()

        assert message["type"] == "error"

        try:
            ws.receive_text()

        except WebSocketDisconnect as exc:
            assert exc.code == 1008

        else:
            raise AssertionError(
                "Invalid WebSocket connection not closed"
            )

    print("PASS 14: WebSocket protected")


    # Test 15: Authenticated WebSocket
    with patch("main.stream_response", new=fake_stream):

        with client.websocket_connect("/ws/chat") as ws:

            ws.send_json({
                "type": "auth",
                "token": token
            })

            assert (
                ws.receive_json()["type"]
                == "authenticated"
            )

            ws.send_text("Hello")

            chunks = []

            while True:

                message = ws.receive_json()

                if message["type"] == "chunk":
                    chunks.append(message["content"])

                elif message["type"] == "done":
                    break

                else:
                    raise AssertionError(message)

            assert "".join(chunks) == "Hello from StreamAI"

    print("PASS 15: Authenticated WebSocket")


    # Test 16: Inactive account
    with SessionLocal() as db:

        user = db.get(User, user_id)
        user.is_active = False
        db.commit()

    assert client.get(
        "/me", headers=headers
    ).status_code == 401

    print("PASS 16: Inactive account rejected")


    # Test 17: Inactive account login
    response = client.post("/login", json={
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD
    })

    assert response.status_code == 401

    print("PASS 17: Inactive account login rejected")


    # Test 18: Deleted account
    with SessionLocal() as db:

        user = db.get(User, user_id)
        db.delete(user)
        db.commit()

    assert client.get(
        "/me", headers=headers
    ).status_code == 401

    print("PASS 18: Deleted account token rejected")


    # Test 19: OAuth status
    response = client.get("/auth/google/status")

    assert response.status_code == 200
    assert isinstance(response.json()["enabled"], bool)

    print("PASS 19: Google OAuth configuration endpoint")


    # Test 20: Unauthorized OAuth token exchange
    response = client.post("/auth/google/token")

    assert response.status_code == 401

    print("PASS 20: Unauthorized OAuth exchange rejected")


if __name__ == "__main__":

    try:

        with TestClient(app) as client:
            run_tests(client)

        print("\n" + "=" * 45)
        print("ALL 20 INTEGRATION TESTS PASSED!")
        print("=" * 45)

    finally:

        with SessionLocal() as db:

            user = db.scalar(
                select(User).where(
                    User.email == TEST_EMAIL
                )
            )

            if user:
                db.delete(user)
                db.commit()

        print("Temporary test account cleanup complete.")
