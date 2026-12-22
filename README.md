
# StreamAI Auth

### Project Lucario — Day 2 | Backend Engineering & Authentication

StreamAI Auth is an authenticated, asynchronous AI chatbot built
using FastAPI, PostgreSQL, JWT, Google OAuth 2.0 and Groq.

It extends the original StreamAI project from Day 1 by introducing
secure user authentication, persistent database storage, protected
API endpoints and Google sign-in while retaining three real-time
AI communication protocols: REST, Server-Sent Events and WebSockets.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql)
![Docker](https://img.shields.io/badge/Docker-Database-2496ED?logo=docker)
![JWT](https://img.shields.io/badge/JWT-Authentication-black?logo=jsonwebtokens)
![Google OAuth](https://img.shields.io/badge/Google-OAuth%202.0-4285F4?logo=google)
![Tests](https://img.shields.io/badge/Tests-47%2F47%20Passed-brightgreen)

---

## Application Preview

### Authenticated Chatbot Dashboard

<p align="center">
  <img src="assets/demo1.png" alt="StreamAI Auth Dashboard" width="100%">
</p>

The authenticated dashboard displays the user's profile,
communication mode selector, response latency metrics
and logout functionality.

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

## Features

### Authentication and Security

- User registration with input validation
- Secure email and password authentication
- Argon2id password hashing with random salts
- JWT-based access token generation and verification
- Access token expiration handling
- Google OAuth 2.0 and OpenID Connect integration
- OAuth state validation and PKCE
- Authenticated user profile retrieval
- Inactive and deleted account detection
- Protected chatbot endpoints
- Reusable FastAPI authentication dependencies
- Client-side logout and session expiration handling
- Dummy password hashing to reduce login timing differences

### AI Communication

StreamAI Auth supports three communication protocols:

| Protocol | Communication Type | Description |
|----------|-------------------|-------------|
| REST | Request-Response | Returns the complete AI-generated response |
| SSE | Unidirectional Streaming | Streams AI-generated text incrementally |
| WebSocket | Bidirectional | Supports real-time communication over a persistent connection |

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
- Database-level integrity constraints

### Frontend

- Responsive glassmorphism interface
- Animated gradient-inspired visual design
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
| LLM | Llama 3.3 70B Versatile |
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
    N --> O[Llama 3.3 70B]
```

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
    F->>S: Generate JWT access token
    S-->>F: Signed JWT
    F-->>U: Access token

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
- Docker Desktop
- Groq API key
- Google OAuth credentials (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/Neev17964/Project-Lucario.git

cd Project-Lucario
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Navigate to the Day 2 project:

```bash
cd Day-2-Stream-AI-Auth/Stream_AI_Auth
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Set Up PostgreSQL

Ensure Docker Desktop is running.

Create a PostgreSQL container using a password of your choice:

```bash
docker run --name lucario-postgres -e POSTGRES_USER=lucario -e POSTGRES_PASSWORD=YOUR_DATABASE_PASSWORD -e POSTGRES_DB=streamai -p 127.0.0.1:5433:5432 -v lucario_pgdata:/var/lib/postgresql/data -d postgres:16
```

If the container already exists:

```bash
docker start lucario-postgres
```

Verify the database connection:

```bash
docker exec lucario-postgres pg_isready -U lucario -d streamai
```

The database uses port 5433 on the host machine
and port 5432 inside the Docker container.

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

```dotenv
GROQ_API_KEY=YOUR_GROQ_API_KEY
GROQ_MODEL=llama-3.3-70b-versatile

DATABASE_URL=postgresql+psycopg://lucario:YOUR_DATABASE_PASSWORD@localhost:5433/streamai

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

Generate a secure random secret using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Run the command twice to generate separate values
for JWT_SECRET_KEY and SESSION_SECRET_KEY.

Never commit the `.env` file or actual credentials
to version control.

### 6. Configure Google OAuth (Optional)

1. Open the Google Cloud Console.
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

### 7. Start the Application

```bash
python -m uvicorn main:app --reload --port 8001
```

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

The client can then send text prompts and receive
incremental response chunks.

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
using previously issued tokens.

### Timing Attack Mitigation

Dummy password verification reduces timing differences
between nonexistent accounts and incorrect passwords.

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

### Secret Management

Sensitive credentials are stored in environment variables.

The `.gitignore` configuration excludes:

- Environment files containing secrets
- Virtual environments
- Python cache files
- Local development artifacts

Only `.env.example` is included as a configuration template.

---

## Day 1 vs Day 2

| Feature | Day 1 — StreamAI | Day 2 — StreamAI Auth |
|---------|------------------|----------------------|
| REST API | Supported | Authenticated |
| SSE Streaming | Supported | Authenticated |
| WebSockets | Supported | Authenticated |
| Groq Integration | Supported | Supported |
| Async Programming | Supported | Supported |
| PostgreSQL | Not implemented | Implemented |
| SQLAlchemy ORM | Not implemented | Implemented |
| User Registration | Not implemented | Implemented |
| User Login | Not implemented | Implemented |
| Password Hashing | Not implemented | Argon2id |
| JWT Authentication | Not implemented | Implemented |
| Google OAuth | Not implemented | Integrated |
| User Profiles | Not implemented | Implemented |
| Account Validation | Not implemented | Implemented |
| Frontend | Chatbot | Authentication + Chatbot |
| Automated Checks | Input validation tests | 47 verified checks |

---

## Concepts Learned

This project was developed as part of Day 2 of Project Lucario,
focusing on backend engineering, database management
and authentication.

### Core Concepts

1. JSON Web Tokens (JWT)
2. OAuth 2.0 and OpenID Connect
3. SQL vs NoSQL Databases
4. Database Indexing
5. Database Transactions and ACID Properties

### Additional Practical Concepts

- Argon2id password hashing
- Password salts
- Authentication vs authorization
- FastAPI dependency injection
- HTTP Bearer authentication
- OAuth authorization code flow
- PKCE
- SQLAlchemy ORM
- Database relationships
- Foreign keys and unique constraints
- Database connection pooling
- Transaction rollback
- Protected asynchronous endpoints
- WebSocket authentication
- Integration testing
- Mocking external API responses
- Environment variable management
- Docker-based database deployment
- Git secret protection

---

## Current Limitations

StreamAI Auth is an educational implementation and
is not intended to be a production-ready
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

---

## Future Improvements

- Refresh token rotation and revocation
- Redis-based session management
- Rate limiting and abuse protection
- Email verification
- Password recovery
- Multi-factor authentication
- Role-based access control
- Persistent conversation history
- Alembic database migrations
- Automated CI/CD pipelines
- Docker Compose deployment
- HTTPS production deployment
- Structured logging and monitoring
- Distributed load testing
- Comprehensive OAuth integration tests

---

## Project Lucario

Project Lucario is a structured, hands-on AI engineering
learning initiative focused on developing practical
skills through implementation, experimentation,
testing and documentation.

StreamAI Auth represents Day 2 of the journey,
building upon the asynchronous communication
architecture developed on Day 1.

| Day | Project | Focus |
|-----|---------|-------|
| Day 1 | StreamAI | Asynchronous APIs, REST, SSE and WebSockets |
| Day 2 | StreamAI Auth | Authentication, OAuth, PostgreSQL and Security |

---

## Author

**Neev Sharma**

B.Tech Computer Science and Engineering — Artificial Intelligence
and Machine Learning

GitHub: [Neev17964](https://github.com/Neev17964)

---

<p align="center">
    Built as part of Project Lucario
</p>

<p align="center">
    Learn. Implement. Test. Improve.
</p>
