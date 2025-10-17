# Architecture Documentation

## System Architecture

### Overview

The User Management API is built using a layered architecture pattern with clear separation of concerns:

```
┌─────────────────────────────────────────┐
│         API Layer (FastAPI)             │
│  Routes, Request/Response Handling      │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│         Service Layer                   │
│  Business Logic, Validation             │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│         Data Layer                      │
│  Database, Cache, External Services     │
└─────────────────────────────────────────┘
```

### Layers

#### 1. API Layer (`app/api/`)
- **Responsibility**: HTTP request/response handling
- **Components**:
  - Routes: Define API endpoints
  - Dependencies: Shared dependencies (auth, rate limiting)
  - Request validation: Pydantic schemas
  - Error handling: HTTP exceptions

#### 2. Service Layer (`app/services/`)
- **Responsibility**: Business logic
- **Components**:
  - User Service: User management operations
  - Redis Service: Caching and rate limiting
- **Functions**:
  - Data validation
  - Business rule enforcement
  - Orchestration of data operations

#### 3. Data Layer (`app/db/`)
- **Responsibility**: Data persistence and retrieval
- **Components**:
  - Models: SQLAlchemy ORM models
  - Session: Database connection management
  - Migrations: Schema versioning with Alembic

#### 4. Core Layer (`app/core/`)
- **Responsibility**: Cross-cutting concerns
- **Components**:
  - Configuration: Application settings
  - Security: Authentication, authorization
  - Logging: Application logging

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    id VARCHAR PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    email_verified BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE,
    last_login TIMESTAMP WITH TIME ZONE
);

CREATE INDEX ix_users_email ON users(email);
CREATE INDEX ix_users_is_active ON users(is_active);
```

### User Roles

```python
class UserRole(str, Enum):
    ADMIN = "admin"          # Full system access
    MODERATOR = "moderator"  # Limited administrative access
    USER = "user"            # Standard user access
```

## Authentication Flow

### Registration Flow

```
User → POST /api/v1/auth/register
     → Validate input (Pydantic)
     → Check if email exists
     → Hash password (bcrypt)
     → Create user in database
     → Return user data
```

### Login Flow

```
User → POST /api/v1/auth/login
     → Validate credentials
     → Verify password (bcrypt)
     → Generate JWT tokens
     → Update last_login timestamp
     → Return access and refresh tokens
```

### Token Refresh Flow

```
User → POST /api/v1/auth/refresh
     → Verify refresh token
     → Extract user ID
     → Generate new access token
     → Generate new refresh token
     → Return new tokens
```

## Authorization

### Role-Based Access Control (RBAC)

```python
# Permission Matrix
┌──────────────┬───────┬───────────┬──────┐
│ Operation    │ Admin │ Moderator │ User │
├──────────────┼───────┼───────────┼──────┤
│ List Users   │   ✓   │     ✓     │  ✗   │
│ Create User  │   ✓   │     ✗     │  ✗   │
│ View User    │   ✓   │     ✓     │  ✓*  │
│ Update User  │   ✓   │     ✗     │  ✓*  │
│ Delete User  │   ✓   │     ✗     │  ✗   │
│ Search Users │   ✓   │     ✓     │  ✗   │
└──────────────┴───────┴───────────┴──────┘
* Own profile only
```

### Middleware Stack

```
Request
  ↓
CORS Middleware
  ↓
Security Headers Middleware
  ↓
Request Logging Middleware
  ↓
Rate Limiting (Redis)
  ↓
JWT Authentication
  ↓
Role Authorization
  ↓
Route Handler
  ↓
Response
```

## Caching Strategy

### Redis Cache Layers

1. **User Cache**
   - Key: `user:{user_id}`
   - TTL: 300 seconds
   - Invalidation: On user update/delete

2. **Rate Limiting**
   - Key: `rate_limit:{endpoint}:{ip}`
   - TTL: 60 seconds
   - Purpose: Prevent abuse

3. **Session Cache** (Future)
   - Key: `session:{session_id}`
   - TTL: Configurable
   - Purpose: Session management

## Security Architecture

### Defense Layers

1. **Input Validation**
   - Pydantic schema validation
   - Type checking
   - Length constraints
   - Pattern matching

2. **Authentication**
   - JWT token-based
   - Secure password hashing (bcrypt)
   - Token expiration
   - Refresh token rotation

3. **Authorization**
   - Role-based access control
   - Resource-level permissions
   - Dependency injection

4. **Rate Limiting**
   - Per-endpoint limits
   - IP-based tracking
   - Redis-backed storage

5. **Security Headers**
   - X-Content-Type-Options
   - X-Frame-Options
   - X-XSS-Protection
   - Strict-Transport-Security
   - Content-Security-Policy

## Error Handling

### Error Response Format

```json
{
    "detail": "Error message",
    "error_code": "ERROR_CODE",
    "timestamp": "2025-10-17T12:00:00Z"
}
```

### HTTP Status Codes

- `200 OK`: Successful GET, PUT, PATCH
- `201 Created`: Successful POST
- `204 No Content`: Successful DELETE
- `400 Bad Request`: Invalid request data
- `401 Unauthorized`: Authentication required
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `409 Conflict`: Resource conflict (e.g., duplicate email)
- `422 Unprocessable Entity`: Validation errors
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server errors

## Performance Optimizations

### Database Optimizations

1. **Connection Pooling**
   - Pool size: 10
   - Max overflow: 20
   - Pre-ping enabled
   - Connection recycling

2. **Indexing**
   - Email (unique index)
   - is_active (standard index)
   - Composite indexes as needed

3. **Query Optimization**
   - Selective loading
   - Pagination
   - Avoiding N+1 queries

### Application Optimizations

1. **Async/Await**
   - Non-blocking I/O
   - Concurrent request handling
   - Async database operations

2. **Caching**
   - Redis for frequently accessed data
   - Cache-aside pattern
   - TTL-based invalidation

3. **Rate Limiting**
   - Prevent resource exhaustion
   - Fair resource allocation

## Deployment Architecture

### Docker Containers

```
┌─────────────────────────────────────────┐
│           Load Balancer                 │
│            (nginx/HAProxy)              │
└────────────────┬────────────────────────┘
                 │
      ┌──────────┴──────────┐
      ▼                     ▼
┌──────────┐          ┌──────────┐
│  API-1   │          │  API-2   │
│ FastAPI  │          │ FastAPI  │
└────┬─────┘          └────┬─────┘
     │                     │
     └──────────┬──────────┘
                ▼
       ┌────────────────┐
       │   PostgreSQL   │
       └────────────────┘
                │
       ┌────────────────┐
       │     Redis      │
       └────────────────┘
```

### Health Checks

- **Application**: `/api/v1/health`
- **Database**: Connection test
- **Redis**: Ping test
- **Docker**: Built-in health check

## Monitoring and Logging

### Logging Strategy

1. **Application Logs**
   - Request/response logging
   - Error logging
   - Performance metrics

2. **Security Logs**
   - Authentication attempts
   - Authorization failures
   - Suspicious activities

3. **Audit Logs**
   - User creation/modification
   - Role changes
   - Data access

### Log Format

```
TIMESTAMP - LOGGER_NAME - LEVEL - MESSAGE
2025-10-17 12:00:00 - app.api - INFO - POST /api/v1/auth/login - 200
```

## Scalability Considerations

### Horizontal Scaling

- Stateless API design
- Session storage in Redis
- Database connection pooling
- Load balancing support

### Vertical Scaling

- Configurable pool sizes
- Resource limits
- Async operations

### Database Scaling

- Read replicas (future)
- Partitioning strategies
- Index optimization

## Testing Strategy

### Test Pyramid

```
       ┌─────────┐
       │   E2E   │  (Few)
       ├─────────┤
       │Integration│ (Some)
       ├─────────┤
       │  Unit   │  (Many)
       └─────────┘
```

### Coverage Goals

- Unit tests: >90%
- Integration tests: >80%
- Overall coverage: >80%

### Test Database

- SQLite in-memory for speed
- Isolated test transactions
- Fixture-based test data

## Future Enhancements

1. **Authentication**
   - Email verification
   - Two-factor authentication
   - OAuth integration

2. **Features**
   - File upload (avatars)
   - Advanced search
   - User activity tracking

3. **Infrastructure**
   - Kubernetes deployment
   - Message queue integration
   - Microservices architecture

4. **Monitoring**
   - Application performance monitoring
   - Real-time alerts
   - Metrics dashboard
