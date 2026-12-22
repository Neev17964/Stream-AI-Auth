
# StreamAI Auth

### An Authenticated Real-Time AI Communication Platform

StreamAI Auth is a full-stack, asynchronous AI chatbot featuring
secure user authentication, Google OAuth 2.0, PostgreSQL database
integration and real-time AI communication through REST,
Server-Sent Events (SSE) and WebSockets.

Built with FastAPI and powered by Groq, StreamAI Auth provides
a unified interface for exploring different AI communication
protocols while maintaining authenticated access to backend resources.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql)
![Docker](https://img.shields.io/badge/Docker-Database-2496ED?logo=docker)
![JWT](https://img.shields.io/badge/JWT-Authentication-black?logo=jsonwebtokens)
![Google OAuth](https://img.shields.io/badge/Google-OAuth%202.0-4285F4?logo=google)
![Groq](https://img.shields.io/badge/Groq-LLM%20Inference-F55036)
![Tests](https://img.shields.io/badge/Tests-47%2F47%20Passed-brightgreen)

---

## Application Preview

### Authenticated Chatbot Dashboard

<p align="center">
  <img src="assets/demo1.png" alt="StreamAI Auth Dashboard" width="100%">
</p>

The authenticated dashboard provides user profile information,
communication mode selection, response latency metrics and
logout functionality.

### Login and Registration

<table>
  <tr>
    <th>Login Interface</th>
    <th>Registration Interface</th>
  </tr>
  <tr>
    <td width="50%">
      <img src="assets/demo3.png" alt="StreamAI Login Interface" width="100%">
    </td>
    <td width="50%">
      <img src="assets/demo2.png" alt="StreamAI Registration Interface" width="100%">
    </td>
  </tr>
</table>

The authentication interface features a modern glassmorphism
design, gradient backgrounds, email-password authentication
and Google sign-in support.

---

## Overview

StreamAI Auth combines asynchronous AI inference with
a database-backed authentication system.

The application allows users to create accounts, authenticate
using email-password credentials or Google sign-in, and interact
with an AI assistant using three different communication protocols.

Its modular architecture separates authentication, database
management, security utilities and LLM inference, making the
application easier to maintain, test and extend.

### Key Highlights

- Three AI communication protocols in a unified interface
- JWT-based authentication across protected endpoints
- Argon2id password hashing with random salts
- Google OAuth 2.0 and OpenID Connect integration
- PostgreSQL-backed user management
- Asynchronous LLM inference powered by Groq
- Real-time response latency measurements
- 47 successfully verified automated checks

---

## Features

### Authentication and Security

- User registration with input validation
- Email and password authentication
- Argon2id password hashing
- JWT access token generation and verification
- Google OAuth 2.0 and OpenID Connect
- OAuth state validation and PKCE
- Authenticated user profile retrieval
- Inactive and deleted account detection
- Protected REST, SSE and WebSocket endpoints
- Reusable authentication dependencies
- Client-side logout
- Access token expiration handling
- Dummy password hashing to reduce login timing differences

### AI Communication

| Protocol | Communication Type | Description |
|----------|-------------------|-------------|
| REST | Request-Response | Returns the complete AI-generated response |
| SSE | Unidirectional Streaming | Streams AI-generated text incrementally |
| WebSocket | Bidirectional | Supports real-time communication over an authenticated connection |

All three communication modes require authentication.

### Database Management

- PostgreSQL 16 running inside Docker
- SQLAlchemy ORM
- Persistent user account storage
- Unique email constraints
- OAuth account relationships
- Foreign key constraints
- Transaction management
- Connection pooling
- Cascade deletion

### Frontend

- Responsive glassmorphism interface
- Multicolor gradient backgrounds
- Login and registration interfaces
- Google sign-in support
- Authenticated user profile display
- REST, SSE and WebSocket mode switching
- Real-time AI response streaming
- First-text latency measurement
- Total response time measurement
- Error handling
- Session expiration handling
- Logout functionality

---

## Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python 3.12 |
| Backend Framework | FastAPI |
| ASGI Server | Uvicorn |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy |
| Database Driver | Psycopg |
| Containerization | Docker |
| Data Validation | Pydantic |
| Password Hashing | Argon2id |
| Token Authentication | JWT / HS256 |
| OAuth Integration | Authlib |
| Identity Provider | Google OpenID Connect |
| LLM Provider | Groq |
| Default LLM | Llama 3.3 70B Versatile |
| Frontend | HTML, CSS, JavaScript |
| Communication | REST, SSE, WebSockets |
| Testing | FastAPI TestClient |
| Version Control | Git and GitHub |

---

## System Architecture

```mermaid
flowchart TD
    A[StreamAI Frontend] --> B[Email and Password Authentication]
    A --> C[Google OAuth 2.0]

    B --> D[FastAPI Authentication API]
    C --> E[Google Identity Provider]
    E --> D

    D --> F[SQLAlchemy ORM]
    F --> G[(PostgreSQL Database)]

    D --> H[JWT Access Token]
    H --> A

    A --> I[Authentication Dependency]
    I --> G

    I --> J[REST Endpoint]
    I --> K[SSE Endpoint]
    I --> L[WebSocket Endpoint]

    J --> M[Asynchronous LLM Service]
    K --> M
    L --> M

    M --> N[Groq API]
    N --> O[LLM Inference]
```

### Architecture Components

| Layer | Responsibility |
|-------|----------------|
| Presentation | User interface and chatbot interactions |
| Authentication | Registration, login and Google identity verification |
| Security | Password hashing and JWT validation |
| API | Protected asynchronous communication endpoints |
| Database | User accounts and OAuth identity storage |
| Inference | Asynchronous communication with the Groq API |

---

## Project Structure

```text
Stream_AI_Auth/
│
├── assets/
│   ├── demo1.png
│   ├── demo2.png
│   └── demo3.png
│
├── static/
│   └── index.html
│
├── tests/
│   ├── __init__.py
│   ├── database_demo.py
│   ├── schema_demo.py
│   ├── security_demo.py
│   └── auth_demo.py
│
├── main.py
├── auth.py
├── oauth.py
├── dependencies.py
├── database.py
├── models.py
├── schemas.py
├── security.py
├── llm_service.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### File Responsibilities

| File | Responsibility |
|------|----------------|
| main.py | FastAPI application and protected chatbot endpoints |
| auth.py | Registration, login and user profile endpoints |
| oauth.py | Google OAuth and OpenID Connect integration |
| dependencies.py | Reusable authentication dependencies |
| database.py | Database connection and session management |
| models.py | SQLAlchemy database models |
| schemas.py | Pydantic request and response validation |
| security.py | Password hashing and JWT utilities |
| llm_service.py | Asynchronous Groq LLM integration |
| static/index.html | Authentication and chatbot frontend |
| tests/ | Automated database, security and integration tests |
| assets/ | Application screenshots |

---

## Database Schema

```mermaid
erDiagram
    USERS ||--o{ OAUTH_ACCOUNTS : has

    USERS {
        int id PK
        string email UK
        string name
        text password_hash
        boolean is_active
        datetime created_at
    }

    OAUTH_ACCOUNTS {
        int id PK
        int user_id FK
        string provider
        string provider_user_id
        datetime created_at
    }
```

### Users Table

Stores registered user accounts, including their name,
email address, password hash, account status and
account creation timestamp.

Password hashes are nullable to support accounts
created exclusively through Google authentication.

### OAuth Accounts Table

Stores external identity provider information and
associates it with an internal user account.

The combination of provider and provider user ID
is protected by a unique constraint.

Existing password accounts are not automatically
linked to Google accounts based solely on email addresses.

---

## Authentication Workflow

### Email and Password Authentication

```mermaid
sequenceDiagram
    participant U as User
    participant F as FastAPI
    participant D as PostgreSQL
    participant S as Security Module

    U->>F: Submit email and password
    F->>D: Retrieve user account
    D-->>F: User record
    F->>S: Verify Argon2id password hash
    S-->>F: Verification result

    alt Valid credentials and active account
        F->>S: Generate JWT access token
        S-->>F: Signed JWT
        F-->>U: Access token
    else Invalid credentials
        F-->>U: 401 Unauthorized
    end

    U->>F: Request with Bearer token
    F->>S: Validate JWT
    F->>D: Verify active account
    F-->>U: Protected resource
```

### Google OAuth 2.0

```mermaid
sequenceDiagram
    participant U as User
    participant F as FastAPI
    participant G as Google
    participant D as PostgreSQL

    U->>F: Continue with Google
    F->>G: Authorization request with state and PKCE
    G->>U: Google authentication
    U->>G: Grant consent
    G->>F: Authorization code
    F->>G: Exchange code for tokens
    G-->>F: Tokens and verified identity
    F->>D: Find or create user account
    D-->>F: User ID
    F-->>U: Redirect with temporary session
    U->>F: Request application access token
    F-->>U: JWT access token
```

Google authentication uses OpenID Connect for identity
verification and OAuth 2.0 for the authorization flow.

---

## API Endpoints

### Public Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application frontend |
| GET | /health | Application health check |
| POST | /register | Register a new user |
| POST | /login | Authenticate an existing user |
| GET | /auth/google/status | Check Google OAuth configuration |
| GET | /auth/google | Initiate Google authentication |
| GET | /auth/google/callback | Handle Google OAuth callback |

### Protected Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /me | Retrieve authenticated user profile |
| POST | /chat | Generate complete AI response |
| POST | /chat/stream | Stream AI response using SSE |
| WebSocket | /ws/chat | Real-time AI communication |
| POST | /auth/google/token | Exchange temporary OAuth session for JWT |

HTTP chatbot endpoints require a valid Bearer JWT.

The WebSocket endpoint requires an authentication message
before accepting prompts.

The Google token exchange endpoint requires a valid
temporary OAuth session.

---

## Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Docker Desktop or Docker Engine
- Groq API key
- Google OAuth credentials (optional)

### 1. Obtain the Source Code

Download or clone the repository containing StreamAI Auth.

Open a terminal inside the Stream_AI_Auth directory.

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Set Up PostgreSQL

Ensure Docker is running.

Create a PostgreSQL container using a password of your choice:

```bash
docker run --name streamai-postgres -e POSTGRES_USER=streamai -e POSTGRES_PASSWORD=YOUR_DATABASE_PASSWORD -e POSTGRES_DB=streamai -p 127.0.0.1:5433:5432 -v streamai_pgdata:/var/lib/postgresql/data -d postgres:16
```

If the container already exists:

```bash
docker start streamai-postgres
```

Verify database readiness:

```bash
docker exec streamai-postgres pg_isready -U streamai -d streamai
```

The database uses port 5433 on the host machine
and port 5432 inside the Docker container.

If using an existing PostgreSQL instance, configure
the database URL to match its credentials and port.

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

```dotenv
GROQ_API_KEY=YOUR_GROQ_API_KEY
GROQ_MODEL=llama-3.3-70b-versatile

DATABASE_URL=postgresql+psycopg://streamai:YOUR_DATABASE_PASSWORD@localhost:5433/streamai

JWT_SECRET_KEY=YOUR_JWT_SECRET
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

SESSION_SECRET_KEY=YOUR_SESSION_SECRET

GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
GOOGLE_REDIRECT_URI=http://localhost:8001/auth/google/callback

APP_ENV=development
ALLOWED_ORIGINS=http://localhost:8001,http://127.0.0.1:8001
```

Replace the placeholders with your actual configuration.

If your database password contains reserved URL characters,
URL-encode them in the database connection string.

Generate a secure random secret using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Run the command twice to generate separate values
for JWT_SECRET_KEY and SESSION_SECRET_KEY.

Never commit the `.env` file or actual credentials
to version control.

### 6. Configure Google OAuth (Optional)

1. Open the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a Google Cloud project.
3. Configure Google Auth Platform.
4. Configure the OAuth consent screen and test users.
5. Create an OAuth client for a Web application.
6. Add the following authorized redirect URI:

```text
http://localhost:8001/auth/google/callback
```

7. Copy the client ID and client secret into `.env`.

Google authentication is disabled when credentials
are not configured.

Email-password authentication remains available.

### 7. Start the Application

```bash
python -m uvicorn main:app --reload --port 8001
```

Database tables are initialized automatically when
the application starts.

### Application URLs

| Service | URL |
|---------|-----|
| StreamAI Auth | http://localhost:8001 |
| Swagger API Documentation | http://localhost:8001/docs |
| ReDoc Documentation | http://localhost:8001/redoc |
| Health Check | http://localhost:8001/health |

---

## API Usage Examples

### Register a User

```http
POST /register
Content-Type: application/json
```

```json
{
    "name": "Demo User",
    "email": "demo@example.com",
    "password": "ExamplePassword123"
}
```

Expected status: `201 Created`

### Login

```http
POST /login
Content-Type: application/json
```

```json
{
    "email": "demo@example.com",
    "password": "ExamplePassword123"
}
```

Expected status: `200 OK`

Example response:

```json
{
    "access_token": "YOUR_ACCESS_TOKEN",
    "token_type": "bearer",
    "expires_in": 1800
}
```

### Retrieve User Profile

```http
GET /me
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### REST Chat

```http
POST /chat
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

```json
{
    "prompt": "Explain the difference between REST and WebSockets."
}
```

Example response:

```json
{
    "response": "REST and WebSockets are different communication approaches...",
    "response_time": 0.85,
    "mode": "REST"
}
```

Response times vary depending on network conditions,
model availability and generated response length.

### SSE Streaming

```http
POST /chat/stream
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

```json
{
    "prompt": "Explain how transformers work."
}
```

Example stream:

```text
data: {"content": "Transformers"}

data: {"content": " are neural network architectures"}

data: {"content": " based on attention mechanisms."}

event: done
data: {}
```

### WebSocket Communication

Connect to:

```text
ws://localhost:8001/ws/chat
```

Send the authentication message first:

```json
{
    "type": "auth",
    "token": "YOUR_ACCESS_TOKEN"
}
```

After successful authentication, the server responds with:

```json
{
    "type": "authenticated"
}
```

The client can then send a text prompt.

Example response messages:

```json
{
    "type": "chunk",
    "content": "Hello"
}
```

```json
{
    "type": "done"
}
```

---

## Automated Testing

The application was tested using four automated test suites
covering database operations, schema validation, security
utilities and authentication integration.

### Test Results

| Test Suite | Passed | Total | Status |
|------------|-------:|------:|--------|
| Database Operations | 6 | 6 | Passed |
| Schema Validation | 6 | 6 | Passed |
| Security Utilities | 15 | 15 | Passed |
| Authentication and Integration | 20 | 20 | Passed |
| **Total** | **47** | **47** | **100% Passed** |

### Database Tests — 6/6

- User creation
- User retrieval
- Duplicate email rejection
- OAuth account relationships
- Duplicate OAuth identity rejection
- Associated OAuth account deletion

### Schema Validation Tests — 6/6

- Valid registration
- Invalid email rejection
- Short password rejection
- Empty name rejection
- Whitespace-only name rejection
- Email and name normalization

### Security Tests — 15/15

- Secure password hashing
- Correct password verification
- Incorrect password rejection
- Random password salts
- Missing password hash rejection
- Invalid password hash rejection
- JWT generation
- Valid JWT decoding
- Expired token rejection
- Tampered token rejection
- Incorrect signature rejection
- Malformed token rejection
- Missing expiration rejection
- Incorrect token type rejection
- Invalid user ID rejection

### Authentication and Integration Tests — 20/20

- Successful registration
- Duplicate registration rejection
- Login and JWT issuance
- Incorrect password rejection
- Unknown account rejection
- Authenticated user profile
- Missing token rejection
- Invalid token rejection
- Expired token rejection
- Unauthenticated REST rejection
- Authenticated REST communication
- Unauthenticated SSE rejection
- Authenticated SSE streaming
- Unauthenticated WebSocket rejection
- Authenticated WebSocket communication
- Inactive account rejection
- Inactive account login rejection
- Deleted account token rejection
- Google OAuth configuration endpoint
- Unauthorized OAuth token exchange rejection

### Run the Tests

Ensure PostgreSQL is running and execute:

```bash
python -m tests.database_demo
python -m tests.schema_demo
python -m tests.security_demo
python -m tests.auth_demo
```

### Verified Test Output

```text
All 6 database tests passed!

All 6 schema tests passed!

ALL 15 SECURITY TESTS PASSED!

ALL 20 INTEGRATION TESTS PASSED!

Temporary test account cleanup complete.
```

Integration tests use a real local PostgreSQL database
and mocked LLM responses.

Temporary test accounts are removed after execution.

Use a development database when running these tests.

Live Google sign-in, browser behavior and actual Groq
responses require separate manual verification.

---

## Security Implementation

### Password Security

Passwords are hashed using Argon2id rather than stored
in plaintext or encrypted using reversible encryption.

Random salts ensure that identical passwords produce
different stored password hashes.

### JWT Authentication

JWT access tokens are signed using HS256 and include:

- Subject (sub)
- Issued at (iat)
- Expiration (exp)
- Unique token identifier (jti)
- Token type

Access tokens expire after 30 minutes by default.

### Account Validation

Protected endpoints verify both the access token
and the current status of the associated user account.

Inactive and deleted accounts cannot authenticate
new protected requests using previously issued tokens.

### Timing Attack Mitigation

Dummy password verification reduces timing differences
between nonexistent accounts and incorrect passwords.

This mitigation does not eliminate all potential
account enumeration techniques.

### OAuth Security

Google authentication incorporates:

- OAuth state validation
- PKCE using SHA-256
- OpenID Connect identity verification
- Verified email validation
- Provider-specific user identity
- Temporary signed sessions
- Protection against automatic email-based account linking

### WebSocket Security

WebSocket connections require authentication before
accepting user prompts.

The access token and user account status are
revalidated before each new prompt.

### Database Session Management

Database sessions used for authentication are closed
before long-running LLM streaming operations.

This avoids unnecessarily retaining database
connections during AI response generation.

### Secret Management

Sensitive credentials are stored in environment variables.

The `.gitignore` configuration excludes:

- Environment files containing secrets
- Virtual environments
- Python cache files
- Local development artifacts

Only `.env.example` is included as a configuration template.

---

## Performance Monitoring

StreamAI Auth displays response latency metrics
for its supported communication protocols.

| Metric | Description |
|--------|-------------|
| First-text latency | Time until the first visible AI-generated text |
| Total response time | Time until the complete response is received |
| Communication mode | Active REST, SSE or WebSocket protocol |

These measurements allow users to observe differences
between complete-response and streaming communication.

Streaming can improve perceived responsiveness by
displaying partial responses before generation finishes.

Actual performance depends on network latency,
LLM inference speed, prompt complexity and response length.

---

## Current Limitations

StreamAI Auth is a functional demonstration project
and is not intended to be a production-ready
authentication platform.

Current limitations include:

- No refresh token rotation
- No server-side JWT revocation
- No email verification for password-based accounts
- No password reset functionality
- No rate limiting
- No multi-factor authentication
- No role-based access control
- No database migration system
- No persistent conversation history
- No dedicated automated test database
- Limited automated OAuth testing
- No production deployment

Client-side logout removes the access token from the
frontend but does not invalidate an already issued JWT.

Signed OAuth session cookies are not encrypted and
do not provide strict server-side replay prevention.

Production deployment would require HTTPS,
additional security controls and comprehensive
end-to-end testing.

---

## Future Improvements

### Authentication

- Refresh token rotation and revocation
- Redis-based session management
- Email verification
- Password recovery
- Multi-factor authentication
- Role-based access control
- Rate limiting and abuse protection

### AI Capabilities

- Persistent conversation history
- Multi-turn conversational memory
- Multiple LLM provider integrations
- Retrieval-Augmented Generation (RAG)
- File upload and document-based question answering
- Token usage and inference cost tracking

### Infrastructure

- Alembic database migrations
- Docker Compose deployment
- Automated CI/CD pipelines
- Dedicated test database
- HTTPS production deployment
- Structured logging and monitoring
- Distributed load testing
- Comprehensive OAuth integration tests

---

## Author

**Neev Sharma**

B.Tech Computer Science and Engineering —
Artificial Intelligence and Machine Learning

GitHub: [Neev17964](https://github.com/Neev17964)

---

<p align="center">
    <strong>StreamAI Auth</strong>
</p>

<p align="center">
    Secure Authentication. Asynchronous AI. Real-Time Communication.
</p>
