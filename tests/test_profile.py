"""Tests for profile endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_get_profile(client: AsyncClient, sample_user, auth_headers):
    """Test getting current user profile."""
    response = await client.get("/api/v1/profile", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == sample_user.id
    assert data["email"] == sample_user.email
    assert data["name"] == sample_user.name


@pytest.mark.asyncio
async def test_update_profile(client: AsyncClient, auth_headers):
    """Test updating current user profile."""
    update_data = {"name": "Updated Profile Name"}
    
    response = await client.put(
        "/api/v1/profile",
        json=update_data,
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Profile Name"


@pytest.mark.asyncio
async def test_get_profile_unauthorized(client: AsyncClient):
    """Test getting profile without authentication."""
    response = await client.get("/api/v1/profile")
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_upload_avatar(client: AsyncClient, auth_headers):
    """Test avatar upload endpoint."""
    response = await client.post("/api/v1/profile/avatar", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
