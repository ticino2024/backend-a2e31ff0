"""Tests for user management endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_users_admin(client: AsyncClient, admin_user, sample_user, admin_headers):
    """Test listing users as admin."""
    response = await client.get("/api/v1/users", headers=admin_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert "total" in data
    assert data["total"] >= 2  # At least admin and sample user


@pytest.mark.asyncio
async def test_list_users_unauthorized(client: AsyncClient, sample_user, auth_headers):
    """Test listing users without admin role."""
    response = await client.get("/api/v1/users", headers=auth_headers)
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_get_user_by_id(client: AsyncClient, sample_user, auth_headers):
    """Test getting user by ID."""
    response = await client.get(f"/api/v1/users/{sample_user.id}", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == sample_user.id
    assert data["email"] == sample_user.email


@pytest.mark.asyncio
async def test_get_nonexistent_user(client: AsyncClient, auth_headers):
    """Test getting non-existent user."""
    response = await client.get("/api/v1/users/nonexistent-id", headers=auth_headers)
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_own_profile(client: AsyncClient, sample_user, auth_headers):
    """Test updating own profile."""
    update_data = {"name": "Updated Name"}
    
    response = await client.put(
        f"/api/v1/users/{sample_user.id}",
        json=update_data,
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Name"


@pytest.mark.asyncio
async def test_update_other_user_forbidden(client: AsyncClient, admin_user, auth_headers):
    """Test updating another user's profile without admin rights."""
    update_data = {"name": "Hacker Name"}
    
    response = await client.put(
        f"/api/v1/users/{admin_user.id}",
        json=update_data,
        headers=auth_headers
    )
    
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_update_user_as_admin(client: AsyncClient, sample_user, admin_headers):
    """Test updating user as admin."""
    update_data = {"name": "Admin Updated Name"}
    
    response = await client.put(
        f"/api/v1/users/{sample_user.id}",
        json=update_data,
        headers=admin_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Admin Updated Name"


@pytest.mark.asyncio
async def test_delete_user_admin(client: AsyncClient, sample_user, admin_headers):
    """Test deleting user as admin."""
    response = await client.delete(
        f"/api/v1/users/{sample_user.id}",
        headers=admin_headers
    )
    
    assert response.status_code == 204


@pytest.mark.asyncio
async def test_delete_user_unauthorized(client: AsyncClient, sample_user, auth_headers):
    """Test deleting user without admin role."""
    response = await client.delete(
        f"/api/v1/users/{sample_user.id}",
        headers=auth_headers
    )
    
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_search_users(client: AsyncClient, sample_user, admin_user, admin_headers):
    """Test searching users."""
    response = await client.get(
        "/api/v1/users/search?q=test",
        headers=admin_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert len(data["data"]) > 0


@pytest.mark.asyncio
async def test_create_user_as_admin(client: AsyncClient, admin_headers):
    """Test creating user as admin."""
    user_data = {
        "email": "newuser@example.com",
        "name": "New User",
        "password": "NewUser123!@#"
    }
    
    response = await client.post(
        "/api/v1/users",
        json=user_data,
        headers=admin_headers
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == user_data["email"]
