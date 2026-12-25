## Enterprise Backend Technical Assessment

### User Management Platform — FastAPI / Python 3.11+

---

## 1. Assessment Objective

This assessment is **not just about implementing CRUD APIs**. It evaluates your ability to **design, implement, and justify an enterprise-grade backend service** that is:

- **Scalable** for high traffic and large datasets
- **Maintainable** by multiple teams
- **Extensible** for future business modules
- **Production-ready** with observability, resilience, and testing
- **Aligned with Clean Architecture, SOLID, and DDD-inspired principles**
- **Ready for migration toward Microservices and Event-Driven Architecture**

The primary evaluation criterion is the **quality of your architectural decisions and engineering trade-offs**.

---

# 2. Required Technology Stack

| Area | Requirement |
|---|---|
| Language | Python 3.13+ |
| Web Framework | FastAPI |
| ORM | SQLAlchemy 2.x |
| Validation | Pydantic v2 |
| Database | PostgreSQL (preferred) / MySQL |
| Migrations | Alembic |
| Dependency Management |  uv |
| Testing | Pytest + HTTPX |
| Containerization | Docker + Docker Compose |

### Mandatory Coding Standards

- Full **type hinting**
- **No usage of `Any`**
- Proper **Generic Types**
- `ruff` recommended

---

# 3. Recommended Enterprise Architecture

The project should follow **Layered Architecture** with clear separation between logic and database like **Service , Repositories , Routes , Models** layers.

```text
app/
│
├── main.py
│
├── api/
│   ├── __init__.py
│   ├── router.py
│   │
│   ├── v1/
│   │   ├── __init__.py
│   │   ├── router.py
│   │   │
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── users.py
│   │       └── tasks.py
│   │
│   └── v2/(example)
│       ├── __init__.py
│       ├── router.py
│       └── routes/
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   └── task.py
│
├── schemas/
│   ├── __init__.py
│   ├── users.py
│   └── tasks.py
│
├── repositories/
│   ├── __init__.py
│   ├── users.py
│   └── tasks.py
│
├── services/
│   ├── __init__.py
│   ├── users.py
│   └── tasks.py
│
├── dependencies/
│   ├── __init__.py
│   ├── users.py
│   └── tasks.py
│
├── validators/(optional)
│   ├── __init__.py
│   ├── users.py
│   └── tasks.py
│
├── dependencies/(optional)
│   ├── __init__.py
│   ├── users.py
│   └── tasks.py
│
├── utils/(optional)
│
├── core/
│   ├── config.py
│   ├── security.py
│   ├── logging.py
│   ├── middleware.py
│   ├── database.py
│   └── exception_handlers.py
│
│
├── shared/
│   ├── pagination.py
│   ├── responses.py
│   ├── typing.py
│   └── enums.py
│
├── migrations/
│
└── tests/
```

### Why this design?

- api/	API versioning, routing and HTTP endpoints
- models/	SQLAlchemy database models
- schemas/	Pydantic request, response and internal DTOs
- repositories/	Database queries and persistence
- services/	Business logic and orchestration
- dependencies/	Dependency injection and object construction
- validators/	Reusable business validation
- exceptions/	Custom application and resource exceptions
- core/	Configuration, security, logging, middleware and database
- shared/	Generic pagination, responses and shared utilities
- utils/	helping functions and tools 

---

# 4. Architectural Rules

## 4.1 Layered Flow

```text
HTTP Request
     |
     v
Middleware
     |
     v
Router
     |
     v
Request Schema Validation
     |
     v
Service Layer
     |
     v
Business Validation
     |
     v
Repository Layer
     |
     v
Database
     |
     v
Service Layer
     |
     v
Response Schema
     |
     v
Standard API Response
```

### ❌ Incorrect

```python
@router.post('/users')
async def create_user(payload: UserCreate, db: AsyncSession):
    user = User(**payload.model_dump())
    db.add(user)
    await db.commit()
    return user
```

### ✅ Correct

```python
@router.post('/users', response_model=UserResponse)
async def create_user(
    payload: UserCreateRequest,
    service: UserService = Depends(get_user_service),
) -> UserResponse:
    return await service.create_user(payload)
```

---

## 4.2 Repository Pattern

All database access **must go through repository interfaces**.

Benefits:

- Testability
- Database abstraction
- Easier migration to another persistence mechanism
- Better query optimization isolation

---

## 4.3 Service / Use Case Layer

Business rules must be implemented here:

- Prevent duplicate users
- Validate organizational constraints
- Apply permission rules
- Trigger domain events
- Handle transactions

---

## 4.4 Configuration Management

All configuration must come from **environment variables**.

```env
APP_NAME=enterprise-user-service
ENVIRONMENT=development

DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/users

REDIS_URL=redis://redis:6379/0

SECRET_KEY=super-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30

LOG_LEVEL=INFO
```

**Hardcoded secrets or URLs are forbidden.**

---

# 5. Functional Requirements

## User Entity

```json
{
  "id": 1,
  "first_name": "Ali",
  "last_name": "Ahmadi",
  "email": "ali@test.com",
  "phone": "09120000000",
  "status": "active",
  "created_at": "2026-08-06T10:00:00Z",
  "updated_at": "2026-08-06T10:00:00Z"
}
```

### Suggested Additional Fields

| Field | Purpose |
|---|---|
| `uuid` | External public identifier |
| `version` | Optimistic locking |
| `deleted_at` | Soft delete support |
| `last_login_at` | Authentication analytics |

---

# 6. API Specification

Base path:

```text
/api/v1
```

---

## 6.1 List Users

### Endpoint

```http
GET /api/v1/users
```

### Query Parameters

| Parameter | Type | Description |
|---|---|---|
| `page` | int | Page number |
| `limit` | int | Items per page (max 100) |
| `search` | string | Search by name/email |
| `status` | enum | Filter by status |
| `sort` | string | Sort field |
| `order` | `asc` / `desc` | Sort direction |

### Example

```http
GET /api/v1/users?page=1&limit=20&search=ali&status=active&sort=email&order=asc
```

### Response

```json
{
  "results": [],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 200,
    "pages": 10
  }
}
```

---

## 6.2 API Endpoints

| Operation | Method | Endpoint | Success | Error Responses |
|---|---|---|---|---|
| Create User | POST | `/api/v1/users` | `201 Created` | `400`, `409` |
| List Users | GET | `/api/v1/users` | `200 OK` | `400` |
| Get User | GET | `/api/v1/users/{id}` | `200 OK` | `404` |
| Update User | PUT | `/api/v1/users/{id}` | `200 OK` | `404`, `409` |
| Delete User | DELETE | `/api/v1/users/{id}` | `200 OK` | `404` |

---

# 7. Database Requirements

## 7.1 Alembic

All schema changes must be versioned.

```bash
alembic revision --autogenerate -m "create users table"
alembic upgrade head
```

---

## 7.2 Required Indexes

| Column | Index Type | Reason |
|---|---|---|
| `email` | UNIQUE BTREE | Fast lookup + duplicate prevention |
| `phone` | UNIQUE BTREE | Fast lookup |
| `status` | BTREE | Frequent filtering |
| `created_at` | BTREE | Pagination & sorting |
| `(status, created_at)` | Composite | Optimized admin queries |

### Example

```python
Index("ix_users_status_created_at", "status", "created_at")
```

---

# 8. API Quality Standards

## Standard Error Format

```json
{
  "error": {
    "code": "USER_NOT_FOUND",
    "message": "User does not exist",
    "request_id": "a8f7-1234"
  }
}
```

---

## Global Exception Handler

```python
@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.code,
                "message": exc.message,
                "request_id": request.state.request_id,
            }
        },
    )
```

---

# 9. Performance Requirements

## Pagination

### ❌ Forbidden

```python
users = await session.execute(select(User))
return users.scalars().all()
```

### ✅ Expected

```python
stmt = (
    select(User)
    .offset((page - 1) * limit)
    .limit(limit)
)
```

---

## Query Optimization Checklist

- Avoid **N+1 queries**
- Use `selectinload` / `joinedload`
- Select only required columns
- Use cursor-based pagination for large datasets
- Add proper database indexes

---

## Caching (Bonus)

Redis caching for read-heavy endpoints:

```text
users:list:{hash(query_params)}
```

Recommended TTL:

```text
60-300 seconds
```

---

# 10. Authentication & Authorization Readiness

Full authentication is **not required**, but the architecture must be **JWT-ready**.

## RBAC Model

| Role | Permissions |
|---|---|
| `ADMIN` | Full access |
| `MANAGER` | Read + update |
| `USER` | Read own profile |

Suggested dependency:

```python
def require_roles(*roles: Role):
    ...
```

---

# 11. Async Guidelines (Optional)

Use **async only when it provides real I/O benefits**.

### Recommended

- FastAPI async routes
- SQLAlchemy async engine
- Redis async client
- HTTP calls to external services

### Avoid

CPU-bound operations inside async functions.

---

# 12. Testing Requirements (Optional)

## Minimum Coverage

```text
≥ 70%
```

---

## Required Test Types

### Unit Tests

- Service layer
- Domain rules
- Validation logic
- Permission checks

### Integration Tests

- API endpoints
- Database interaction
- Transaction behavior
- Duplicate prevention

### Example Structure

```text
tests/
├── unit/
│   └── users/
├── integration/
│   └── users/
└── e2e/
    └── test_user_flow.py
```

---

# 13. Docker Requirement

The entire system must start with:

```bash
docker compose up --build
```

### Required Services

| Service | Required |
|---|---|
| API | ✅ |
| PostgreSQL | ✅ |
| Redis | Optional |
| pgAdmin | Bonus |

---

# 14. Observability

## Structured Logging

Example:

```json
{
  "timestamp": "2026-08-06T10:00:00Z",
  "level": "INFO",
  "request_id": "a8f7-1234",
  "method": "POST",
  "path": "/api/v1/users",
  "status_code": 201,
  "duration_ms": 42
}
```

### Mandatory

- Request ID middleware
- Structured JSON logs
- Error logging with stack traces
- Correlation ID propagation

---

# 15. Data Integrity & Concurrency

## Duplicate User Prevention

Two concurrent requests with the same email **must not create duplicates**.

### Required Strategy

#### Database Constraint

```python
UniqueConstraint("email", name="uq_users_email")
```

#### Transaction Handling

```python
try:
    await session.commit()
except IntegrityError:
    await session.rollback()
    raise UserAlreadyExistsError()
```

---

## Partial Failure Scenario

### Problem

1. User is created successfully
2. Publishing `UserCreated` event fails

### Expected Discussion

- Transaction boundary
- **Outbox Pattern**
- Background retry worker
- Idempotent event consumers

### Recommended Solution

```text
DB Transaction
 ├── Insert User
 ├── Insert Outbox Event
 └── Commit

Background Worker
 └── Publish pending events
```

---

# 16. Network Resilience

Your design should include:

| Concern | Expected |
|---|---|
| Timeout handling | ✅ |
| Retry strategy | ✅ |
| Circuit breaker awareness | Bonus |
| Idempotency | Bonus |

### Example

```python
timeout = httpx.Timeout(5.0)
```

---

# 17. API Documentation

Swagger / OpenAPI must include:

- Request schemas
- Response schemas
- Error responses
- Example payloads
- Authentication placeholders
- Pagination parameter descriptions

Custom OpenAPI metadata is a plus.

---

# 18. Git Requirements

Use **Conventional Commits**.

### ✅ Good

```text
feat(users): add user creation endpoint
fix(users): handle duplicate email race condition
refactor(repository): optimize pagination query
test(users): add integration tests for filtering
```

### ❌ Bad

```text
final
last version
update
test
```

---

# 19. README Requirements

Your `README.md` must include:

## Project Setup

```bash
cp .env.example .env
docker compose up --build
```

## Running Tests

```bash
pytest --cov=app
```

## Architecture Decisions

Explain:

- Why **Service Layer**?
- Why **Repository Pattern**?
- Why **SQLAlchemy 2.x**?
- Why **async PostgreSQL driver**?
- How the database can scale horizontally?

---

# 20. Scalability & Microservice Vision

Assume this module evolves into an independent **User Service**.

## Explain

### Service Boundaries

- User owns its database
- No shared tables with other services

### Communication

- REST/gRPC for synchronous calls
- Kafka/RabbitMQ for asynchronous events

### Event-Driven Extension

Example events:

```text
UserCreated
UserUpdated
UserDeactivated
UserDeleted
```

### Multi-Tenancy Considerations

Discuss one of:

- Shared DB + tenant column
- Schema per tenant
- Database per tenant

---

# 21. Live Coding Tasks

## Task 1 — Non-Breaking Change

Add:

```text
last_login_at
```

Requirements:

- Alembic migration
- Nullable column
- No API breaking changes
- Backward compatible response schema

---

## Task 2 — Status Filtering

Support:

```http
GET /api/v1/users?status=active
```

Requirements:

- Validation with Enum
- Repository-level filtering
- Indexed query

---

## Task 3 — N+1 Optimization

Given a relationship:

```python
User.addresses
```

Refactor to avoid N+1 using:

```python
selectinload(User.addresses)
```

Explain **why this improves performance**.

---

# 22. Evaluation Scoreboard

| Category | Weight | What We Evaluate |
|---|---:|---|
| **Architecture & Design** | **25** | Clean Architecture, modularity, SOLID, separation of concerns |
| **FastAPI Mastery** | **20** | Dependency Injection, async usage, validation, routing, middleware |
| **Python & Type Safety** | **15** | Type hints, generics, mypy compatibility, code correctness |
| **Database Design** | **15** | Schema design, indexing, migrations, query optimization, transactions |
| **Code Quality** | **10** | Clean code, naming, maintainability, linting, documentation |
| **Testing Strategy** | **10** | Unit/integration coverage, fixtures, concurrency testing |
| **Documentation & Git** | **5** | README quality, architectural explanations, conventional commits |
| **Total** | **100** | |

---

## Bonus Points (up to +10)

| Feature | Bonus |
|---|---:|
| Redis caching | +2 |
| Outbox Pattern | +3 |
| Structured JSON logging | +2 |
| Request tracing / correlation ID | +1 |
| CI pipeline (GitHub Actions) | +2 |

---

# 23. Production Readiness Checklist

| Area | Requirement |
|---|---|
| Environment-based config | ✅ |
| Health check endpoint | ✅ |
| Graceful shutdown | ✅ |
| Database connection pooling | ✅ |
| Structured logging | ✅ |
| Request ID middleware | ✅ |
| Global exception handling | ✅ |
| Alembic migrations | ✅ |
| Docker Compose startup | ✅ |
| 70%+ test coverage | ✅ |

---

# 24. Senior-Level Discussion Topics

Be prepared to justify:

### Architecture

- Why did you choose **async or sync**?
- Why not put logic directly in routers?
- How would you split this into microservices?

### Performance

- What happens when the `users` table reaches **100 million rows**?
- Would you use **offset pagination** or **cursor pagination**?
- How would you add **read replicas**?

### Reliability

- How do you prevent duplicate records under heavy concurrency?
- How would you implement **rate limiting**?
- What happens when PostgreSQL becomes unavailable?

### Scalability

- How would you introduce **CQRS**?
- How would you implement **Event Sourcing**?
- How would you support **multi-region deployments**?

---

# 25. Final Goal

A **Senior Backend Engineer** should demonstrate the ability to build **systems**, not just endpoints.

The expected solution should be:

- **Extensible** — new modules can be added with minimal changes
- **Maintainable** — understandable by multiple teams
- **Reliable** — resilient to failures and concurrency issues
- **Observable** — easy to monitor and debug in production
- **Scalable** — capable of evolving into a distributed microservice ecosystem
- **Defensible** — every architectural decision can be explained with clear trade-offs

The strongest submissions will show **engineering judgment, architectural thinking, operational awareness, and production-oriented design**, not merely working CRUD functionality.