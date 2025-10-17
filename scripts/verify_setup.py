#!/usr/bin/env python3
"""Verify the FastAPI application setup."""

import sys
import os
from pathlib import Path


def check_file(path: str, description: str) -> bool:
    """Check if a file exists."""
    if Path(path).exists():
        print(f"✅ {description}")
        return True
    else:
        print(f"❌ {description} - Missing: {path}")
        return False


def main():
    """Run setup verification."""
    print("🔍 Verifying FastAPI User Management API Setup...\n")
    
    checks = [
        # Core files
        ("app/main.py", "Main application file"),
        ("app/__init__.py", "App package initialization"),
        
        # Configuration
        ("app/core/config.py", "Configuration module"),
        ("app/core/security.py", "Security utilities"),
        ("app/core/logging.py", "Logging configuration"),
        
        # Database
        ("app/db/base.py", "Database base"),
        ("app/db/session.py", "Database session"),
        ("app/db/models/user.py", "User model"),
        
        # Schemas
        ("app/schemas/user.py", "User schemas"),
        ("app/schemas/common.py", "Common schemas"),
        
        # Services
        ("app/services/user_service.py", "User service"),
        ("app/services/redis_service.py", "Redis service"),
        
        # API routes
        ("app/api/deps.py", "API dependencies"),
        ("app/api/routes/v1/auth.py", "Authentication routes"),
        ("app/api/routes/v1/users.py", "User routes"),
        ("app/api/routes/v1/profile.py", "Profile routes"),
        ("app/api/routes/v1/health.py", "Health check routes"),
        
        # Migrations
        ("alembic.ini", "Alembic configuration"),
        ("alembic/env.py", "Alembic environment"),
        ("alembic/versions/001_initial_migration.py", "Initial migration"),
        
        # Tests
        ("tests/conftest.py", "Test configuration"),
        ("tests/test_auth.py", "Authentication tests"),
        ("tests/test_users.py", "User tests"),
        ("tests/test_profile.py", "Profile tests"),
        ("tests/test_health.py", "Health check tests"),
        
        # Docker
        ("Dockerfile", "Dockerfile"),
        ("docker-compose.yml", "Docker Compose configuration"),
        (".dockerignore", "Docker ignore file"),
        
        # Configuration files
        ("requirements.txt", "Python dependencies"),
        (".env.example", "Environment variables template"),
        (".gitignore", "Git ignore file"),
        ("pytest.ini", "Pytest configuration"),
        ("Makefile", "Makefile for common commands"),
        
        # Documentation
        ("README.md", "Main documentation"),
        ("QUICKSTART.md", "Quick start guide"),
        ("ARCHITECTURE.md", "Architecture documentation"),
        ("SECURITY.md", "Security documentation"),
    ]
    
    results = [check_file(path, desc) for path, desc in checks]
    
    print(f"\n{'='*60}")
    print(f"Total checks: {len(results)}")
    print(f"Passed: {sum(results)}")
    print(f"Failed: {len(results) - sum(results)}")
    print(f"{'='*60}\n")
    
    if all(results):
        print("✅ All checks passed! The application is properly set up.")
        print("\n📚 Next steps:")
        print("  1. Copy .env.example to .env and configure your settings")
        print("  2. Run 'docker-compose up -d' to start all services")
        print("  3. Visit http://localhost:8000/docs for API documentation")
        print("\nFor more information, see QUICKSTART.md")
        return 0
    else:
        print("❌ Some checks failed. Please review the missing files.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
