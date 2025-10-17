# Quick Start Guide

Get the User Management API up and running in 5 minutes!

## Option 1: Docker (Recommended)

### Prerequisites
- Docker and Docker Compose installed

### Steps

1. **Clone and navigate to the project**
   ```bash
   git clone <repository-url>
   cd user-management-api
   ```

2. **Start all services**
   ```bash
   docker-compose up -d
   ```

3. **Check if services are running**
   ```bash
   docker-compose ps
   ```

4. **View logs**
   ```bash
   docker-compose logs -f api
   ```

5. **Access the API**
   - API: http://localhost:8000
   - Swagger Docs: http://localhost:8000/docs
   - Health Check: http://localhost:8000/api/v1/health

### Quick Test

```bash
# Register a new user
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "name": "Test User",
    "password": "Test123!@#"
  }'

# Login
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "Test123!@#"
  }'
```

## Option 2: Local Development

### Prerequisites
- Python 3.9+
- PostgreSQL 12+
- Redis 6+

### Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd user-management-api
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   make install
   # or
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Start PostgreSQL and Redis**
   ```bash
   # Using Docker
   docker run -d -p 5432:5432 \
     -e POSTGRES_PASSWORD=postgres \
     -e POSTGRES_DB=userdb \
     postgres:15-alpine
   
   docker run -d -p 6379:6379 redis:7-alpine
   ```

6. **Run database migrations**
   ```bash
   make migrate
   # or
   alembic upgrade head
   ```

7. **Start the development server**
   ```bash
   make dev
   # or
   uvicorn app.main:app --reload
   ```

8. **Access the API**
   - API: http://localhost:8000
   - Swagger Docs: http://localhost:8000/docs

## Testing the API

### Using Swagger UI

1. Open http://localhost:8000/docs
2. Click on "POST /api/v1/auth/register"
3. Click "Try it out"
4. Fill in the request body:
   ```json
   {
     "email": "admin@example.com",
     "name": "Admin User",
     "password": "Admin123!@#"
   }
   ```
5. Click "Execute"

### Using cURL

**Register a user:**
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Doe",
    "password": "Secure123!@#"
  }'
```

**Login:**
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "Secure123!@#"
  }'
```

**Get profile (requires token):**
```bash
# Save the access_token from login response
TOKEN="your_access_token_here"

curl -X GET "http://localhost:8000/api/v1/profile" \
  -H "Authorization: Bearer $TOKEN"
```

## Common Commands

### Using Make

```bash
# Install dependencies
make install

# Run development server
make dev

# Start Docker containers
make docker-up

# Stop Docker containers
make docker-down

# Run migrations
make migrate

# Create new migration
make migration

# Run tests
make test

# Run tests with coverage
make coverage

# Clean temporary files
make clean
```

### Manual Commands

```bash
# Run tests
pytest -v

# Run with coverage
pytest --cov=app --cov-report=html

# Create migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Creating Your First Admin User

### Method 1: Via API (Register + Manual DB Update)

1. Register a user via API
2. Connect to database and update role:
   ```sql
   UPDATE users SET role = 'admin' WHERE email = 'admin@example.com';
   ```

### Method 2: Via Database

```bash
# Connect to database
docker-compose exec db psql -U postgres -d userdb

# Run SQL to create admin user
INSERT INTO users (id, email, password_hash, name, role, is_active, email_verified, created_at)
VALUES (
  gen_random_uuid()::text,
  'admin@example.com',
  '$2b$12$...',  -- Use pre-hashed password
  'Admin User',
  'admin',
  true,
  true,
  NOW()
);
```

## Troubleshooting

### Port Already in Use

If port 8000 is already in use:
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

### Database Connection Failed

```bash
# Check if PostgreSQL is running
docker ps | grep postgres

# Check PostgreSQL logs
docker logs userdb
```

### Redis Connection Failed

```bash
# Check if Redis is running
docker ps | grep redis

# Test Redis connection
docker exec -it redis redis-cli ping
```

### Migration Issues

```bash
# Check current migration version
alembic current

# View migration history
alembic history

# Downgrade and re-run
alembic downgrade -1
alembic upgrade head
```

## Next Steps

1. **Read the Documentation**
   - [README.md](README.md) - Complete documentation
   - [ARCHITECTURE.md](ARCHITECTURE.md) - System architecture
   - [SECURITY.md](SECURITY.md) - Security best practices

2. **Explore the API**
   - Visit http://localhost:8000/docs for interactive API documentation
   - Try different endpoints
   - Test authentication and authorization

3. **Customize**
   - Update environment variables in `.env`
   - Modify configuration in `app/core/config.py`
   - Add custom business logic

4. **Deploy**
   - Follow production deployment guide in README.md
   - Configure production environment
   - Set up monitoring and logging

## Support

- GitHub Issues: [Create an issue]
- Documentation: See README.md
- Examples: Check `/docs` endpoint

Happy coding! 🚀
