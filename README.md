# User Management API

A comprehensive, production-ready user management system built with FastAPI, PostgreSQL, and Redis. This API provides complete authentication, authorization, and user profile management capabilities with role-based access control.

## 🚀 Features

### Core Functionality
- **User Authentication**: JWT-based authentication with access and refresh tokens
- **User Registration**: Secure user registration with password strength validation
- **User Management**: Full CRUD operations for user accounts
- **Profile Management**: User profile viewing and updating
- **Role-Based Access Control**: Admin, User, and Moderator roles with fine-grained permissions
- **Search Functionality**: Search users by name or email
- **Soft Deletes**: User accounts are soft-deleted for data retention

### Security Features
- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: Bcrypt password hashing
- **Input Validation**: Comprehensive Pydantic validation
- **Rate Limiting**: Redis-based rate limiting to prevent abuse
- **CORS Configuration**: Configurable CORS for frontend integration
- **Security Headers**: HSTS, CSP, and other security headers
- **Audit Logging**: Security event logging for monitoring

### Technical Features
- **Async/Await**: Full async support for high performance
- **Database Migrations**: Alembic for schema versioning
- **Connection Pooling**: Optimized database connection management
- **Caching**: Redis caching for frequently accessed data
- **API Documentation**: Auto-generated OpenAPI/Swagger documentation
- **Comprehensive Testing**: Unit and integration tests with >80% coverage
- **Docker Support**: Full containerization with Docker Compose
- **Health Checks**: API and dependency health monitoring

## 📋 Requirements

- Python 3.9+
- PostgreSQL 12+
- Redis 6+
- Docker and Docker Compose (optional)

## 🛠️ Installation

### Local Development Setup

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
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Start PostgreSQL and Redis**
   ```bash
   # Using Docker
   docker run -d -p 5432:5432 -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=userdb postgres:15-alpine
   docker run -d -p 6379:6379 redis:7-alpine
   ```

6. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

7. **Start the application**
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

### Docker Setup

1. **Build and start all services**
   ```bash
   docker-compose up -d
   ```

2. **View logs**
   ```bash
   docker-compose logs -f api
   ```

3. **Stop services**
   ```bash
   docker-compose down
   ```

## 📚 API Documentation

Once the application is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 🔑 API Endpoints

### Authentication
```
POST   /api/v1/auth/register          - Register new user
POST   /api/v1/auth/login             - User login
POST   /api/v1/auth/refresh           - Refresh access token
POST   /api/v1/auth/forgot-password   - Request password reset
POST   /api/v1/auth/reset-password    - Reset password
```

### User Management
```
GET    /api/v1/users                  - List users (admin only)
POST   /api/v1/users                  - Create user (admin only)
GET    /api/v1/users/{user_id}        - Get user by ID
PUT    /api/v1/users/{user_id}        - Update user
DELETE /api/v1/users/{user_id}        - Delete user (admin only)
GET    /api/v1/users/search           - Search users
```

### Profile
```
GET    /api/v1/profile                - Get current user profile
PUT    /api/v1/profile                - Update current user profile
POST   /api/v1/profile/avatar         - Upload profile avatar
```

### Health
```
GET    /api/v1/health                 - Health check
```

## 🧪 Testing

### Run all tests
```bash
pytest
```

### Run with coverage
```bash
pytest --cov=app --cov-report=html
```

### Run specific test file
```bash
pytest tests/test_auth.py -v
```

### View coverage report
```bash
open htmlcov/index.html
```

## 🗄️ Database Migrations

### Create a new migration
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply migrations
```bash
alembic upgrade head
```

### Rollback migration
```bash
alembic downgrade -1
```

### View migration history
```bash
alembic history
```

## 🔐 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `ENV` | Environment (development/production) | development |
| `DEBUG` | Debug mode | True |
| `DATABASE_URL` | PostgreSQL connection URL | postgresql+asyncpg://postgres:postgres@localhost:5432/userdb |
| `REDIS_URL` | Redis connection URL | redis://localhost:6379/0 |
| `SECRET_KEY` | JWT secret key | your-secret-key-change-in-production |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token expiration | 30 |
| `ALLOWED_ORIGINS` | CORS allowed origins | http://localhost:3000,http://localhost:8000 |
| `RATE_LIMIT_ENABLED` | Enable rate limiting | true |
| `RATE_LIMIT_PER_MINUTE` | Requests per minute | 60 |

See `.env.example` for all available configuration options.

## 📊 Project Structure

```
.
├── alembic/                    # Database migrations
│   ├── versions/              # Migration versions
│   └── env.py                 # Migration environment
├── app/
│   ├── api/                   # API routes
│   │   ├── routes/
│   │   │   └── v1/           # API version 1
│   │   │       ├── auth.py   # Authentication endpoints
│   │   │       ├── users.py  # User management endpoints
│   │   │       ├── profile.py # Profile endpoints
│   │   │       └── health.py # Health check
│   │   └── deps.py           # Shared dependencies
│   ├── core/                  # Core configuration
│   │   ├── config.py         # Application settings
│   │   ├── security.py       # Security utilities
│   │   └── logging.py        # Logging configuration
│   ├── db/                    # Database
│   │   ├── models/           # SQLAlchemy models
│   │   ├── base.py           # Database base
│   │   └── session.py        # Database session
│   ├── schemas/               # Pydantic schemas
│   │   ├── user.py           # User schemas
│   │   └── common.py         # Common schemas
│   ├── services/              # Business logic
│   │   ├── user_service.py   # User service
│   │   └── redis_service.py  # Redis service
│   └── main.py               # Application entry point
├── tests/                     # Test suite
│   ├── conftest.py           # Test configuration
│   ├── test_auth.py          # Authentication tests
│   ├── test_users.py         # User management tests
│   ├── test_profile.py       # Profile tests
│   └── test_health.py        # Health check tests
├── docker-compose.yml         # Docker Compose configuration
├── Dockerfile                 # Docker image definition
├── requirements.txt           # Python dependencies
├── pytest.ini                 # Pytest configuration
├── alembic.ini               # Alembic configuration
└── .env.example              # Environment variables template
```

## 🔒 Security Best Practices

1. **Change the SECRET_KEY**: Always use a strong, unique secret key in production
2. **Use HTTPS**: Enable SSL/TLS in production environments
3. **Environment Variables**: Never commit `.env` files to version control
4. **Password Policy**: Enforce strong password requirements
5. **Rate Limiting**: Enable rate limiting to prevent abuse
6. **Regular Updates**: Keep dependencies updated for security patches
7. **Audit Logging**: Monitor security logs for suspicious activity

## 🚀 Production Deployment

### Using Docker

1. **Build production image**
   ```bash
   docker build -t user-management-api:latest .
   ```

2. **Set production environment variables**
   ```bash
   export ENV=production
   export DEBUG=False
   export SECRET_KEY=<strong-random-secret>
   export DATABASE_URL=<production-database-url>
   ```

3. **Run container**
   ```bash
   docker run -d \
     -p 8000:8000 \
     -e ENV=production \
     -e SECRET_KEY=$SECRET_KEY \
     -e DATABASE_URL=$DATABASE_URL \
     user-management-api:latest
   ```

### Production Checklist

- [ ] Set strong `SECRET_KEY`
- [ ] Configure production database
- [ ] Enable HTTPS/SSL
- [ ] Configure proper CORS origins
- [ ] Set up monitoring and logging
- [ ] Configure database backups
- [ ] Enable rate limiting
- [ ] Set up health checks
- [ ] Configure email service for password resets
- [ ] Review and update security settings

## 📈 Performance Considerations

- **Database Indexing**: Indexes are configured on frequently queried fields
- **Connection Pooling**: Optimized pool size for concurrent connections
- **Caching**: Redis caching for frequently accessed data
- **Async Operations**: Full async/await for non-blocking I/O
- **Query Optimization**: Efficient queries to avoid N+1 problems

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

For issues, questions, or contributions, please open an issue on GitHub.

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Redis Documentation](https://redis.io/documentation)

## 🎯 Roadmap

- [ ] Email verification for new users
- [ ] Two-factor authentication (2FA)
- [ ] OAuth integration (Google, GitHub, etc.)
- [ ] User avatar upload and storage
- [ ] Advanced user search filters
- [ ] User activity logging
- [ ] API rate limiting per user
- [ ] WebSocket support for real-time notifications
- [ ] Admin dashboard
- [ ] Metrics and analytics

---

**Version**: 1.0.0  
**Author**: Your Name  
**Last Updated**: 2025-10-17
