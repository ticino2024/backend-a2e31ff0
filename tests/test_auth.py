"""Tests for authentication endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_user(client: AsyncClient, sample_user_data):
    """Test user registration."""
    response = await client.post("/api/v1/auth/register", json=sample_user_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == sample_user_data["email"]
    assert data["name"] == sample_user_data["name"]
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_register_duplicate_email(client: AsyncClient, sample_user, sample_user_data):
    """Test registering with duplicate email."""
    response = await client.post("/api/v1/auth/register", json=sample_user_data)
    
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_register_invalid_password(client: AsyncClient):
    """Test registration with weak password."""
    user_data = {
        "email": "test@example.com",
        "name": "Test User",
        "password": "weak"
    }
    
    response = await client.post("/api/v1/auth/register", json=user_data)
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_login_success(client: AsyncClient, sample_user):
    """Test successful login."""
    login_data = {
        "email": "test@example.com",
        "password": "Test123!@#"
    }
    
    response = await client.post("/api/v1/auth/login", json=login_data)
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


@pytest.mark.asyncio
async def test_login_invalid_password(client: AsyncClient, sample_user):
    """Test login with invalid password."""
    login_data = {
        "email": "test@example.com",
        "password": "wrongpassword"
    }
    
    response = await client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_login_nonexistent_user(client: AsyncClient):
    """Test login with non-existent user."""
    login_data = {
        "email": "nonexistent@example.com",
        "password": "Test123!@#"
    }
    
    response = await client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_refresh_token(client: AsyncClient, sample_user):
    """Test token refresh."""
    # First login to get tokens
    login_data = {
        "email": "test@example.com",
        "password": "Test123!@#"
    }
    
    login_response = await client.post("/api/v1/auth/login", json=login_data)
    login_data_response = login_response.json()
    
    # Refresh token
    refresh_data = {
        "refresh_token": login_data_response["refresh_token"]
    }
    
    response = await client.post("/api/v1/auth/refresh", json=refresh_data)
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data


@pytest.mark.asyncio
async def test_forgot_password(client: AsyncClient, sample_user):
    """Test forgot password request."""
    response = await client.post(
        "/api/v1/auth/forgot-password",
        json={"email": "test@example.com"}
    )
    
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_forgot_password_nonexistent_user(client: AsyncClient):
    """Test forgot password with non-existent email."""
    response = await client.post(
        "/api/v1/auth/forgot-password",
        json={"email": "nonexistent@example.com"}
    )
    
    # Should still return 200 for security reasons
    assert response.status_code == 200
