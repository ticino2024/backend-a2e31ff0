# API Usage Examples

This document provides practical examples for using the User Management API.

## Authentication

### Register a New User

```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe@example.com",
    "name": "John Doe",
    "password": "SecurePass123!@#"
  }'
```

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "john.doe@example.com",
  "name": "John Doe",
  "role": "user",
  "is_active": true,
  "email_verified": false,
  "created_at": "2025-10-17T12:00:00Z",
  "updated_at": null,
  "last_login": null
}
```

### Login

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe@example.com",
    "password": "SecurePass123!@#"
  }'
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

### Refresh Token

```bash
curl -X POST "http://localhost:8000/api/v1/auth/refresh" \
  -H "Content-Type: application/json" \
  -d '{
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }'
```

### Forgot Password

```bash
curl -X POST "http://localhost:8000/api/v1/auth/forgot-password" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe@example.com"
  }'
```

## User Profile

### Get Current User Profile

```bash
curl -X GET "http://localhost:8000/api/v1/profile" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "john.doe@example.com",
  "name": "John Doe",
  "role": "user",
  "is_active": true,
  "email_verified": false,
  "created_at": "2025-10-17T12:00:00Z",
  "updated_at": null,
  "last_login": "2025-10-17T12:30:00Z"
}
```

### Update Current User Profile

```bash
curl -X PUT "http://localhost:8000/api/v1/profile" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Smith"
  }'
```

## User Management (Admin Only)

### List All Users

```bash
curl -X GET "http://localhost:8000/api/v1/users?page=1&size=10" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Response:**
```json
{
  "data": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "email": "john.doe@example.com",
      "name": "John Doe",
      "role": "user",
      "is_active": true,
      "email_verified": false,
      "created_at": "2025-10-17T12:00:00Z",
      "updated_at": null,
      "last_login": "2025-10-17T12:30:00Z"
    }
  ],
  "total": 1,
  "page": 1,
  "size": 10,
  "pages": 1
}
```

### Get User by ID

```bash
curl -X GET "http://localhost:8000/api/v1/users/123e4567-e89b-12d3-a456-426614174000" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### Create User (Admin)

```bash
curl -X POST "http://localhost:8000/api/v1/users" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "email": "newuser@example.com",
    "name": "New User",
    "password": "NewUser123!@#"
  }'
```

### Update User

```bash
curl -X PUT "http://localhost:8000/api/v1/users/123e4567-e89b-12d3-a456-426614174000" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Name",
    "role": "moderator"
  }'
```

### Delete User (Admin)

```bash
curl -X DELETE "http://localhost:8000/api/v1/users/123e4567-e89b-12d3-a456-426614174000" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### Search Users

```bash
curl -X GET "http://localhost:8000/api/v1/users/search?q=john&page=1&size=10" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

## Health Check

### Check API Health

```bash
curl -X GET "http://localhost:8000/api/v1/health"
```

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "database": "healthy",
  "redis": "healthy"
}
```

## Python Examples

### Using `requests` Library

```python
import requests

BASE_URL = "http://localhost:8000/api/v1"

# Register a user
def register_user():
    response = requests.post(
        f"{BASE_URL}/auth/register",
        json={
            "email": "test@example.com",
            "name": "Test User",
            "password": "Test123!@#"
        }
    )
    return response.json()

# Login
def login():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "email": "test@example.com",
            "password": "Test123!@#"
        }
    )
    return response.json()

# Get profile
def get_profile(access_token):
    response = requests.get(
        f"{BASE_URL}/profile",
        headers={"Authorization": f"Bearer {access_token}"}
    )
    return response.json()

# Example usage
if __name__ == "__main__":
    # Register
    user = register_user()
    print(f"User registered: {user['email']}")
    
    # Login
    tokens = login()
    access_token = tokens['access_token']
    print(f"Access token: {access_token[:20]}...")
    
    # Get profile
    profile = get_profile(access_token)
    print(f"Profile: {profile['name']}")
```

### Using `httpx` (Async)

```python
import asyncio
import httpx

BASE_URL = "http://localhost:8000/api/v1"

async def register_and_login():
    async with httpx.AsyncClient() as client:
        # Register
        register_response = await client.post(
            f"{BASE_URL}/auth/register",
            json={
                "email": "async@example.com",
                "name": "Async User",
                "password": "Async123!@#"
            }
        )
        user = register_response.json()
        print(f"Registered: {user['email']}")
        
        # Login
        login_response = await client.post(
            f"{BASE_URL}/auth/login",
            json={
                "email": "async@example.com",
                "password": "Async123!@#"
            }
        )
        tokens = login_response.json()
        
        # Get profile
        profile_response = await client.get(
            f"{BASE_URL}/profile",
            headers={"Authorization": f"Bearer {tokens['access_token']}"}
        )
        profile = profile_response.json()
        print(f"Profile: {profile['name']}")

# Run
asyncio.run(register_and_login())
```

## JavaScript/TypeScript Examples

### Using `fetch` API

```javascript
const BASE_URL = 'http://localhost:8000/api/v1';

// Register user
async function registerUser() {
  const response = await fetch(`${BASE_URL}/auth/register`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      email: 'user@example.com',
      name: 'User Name',
      password: 'Password123!@#',
    }),
  });
  return response.json();
}

// Login
async function login() {
  const response = await fetch(`${BASE_URL}/auth/login`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      email: 'user@example.com',
      password: 'Password123!@#',
    }),
  });
  return response.json();
}

// Get profile
async function getProfile(accessToken) {
  const response = await fetch(`${BASE_URL}/profile`, {
    headers: {
      'Authorization': `Bearer ${accessToken}`,
    },
  });
  return response.json();
}

// Usage
(async () => {
  const user = await registerUser();
  console.log('User registered:', user.email);
  
  const tokens = await login();
  console.log('Access token:', tokens.access_token);
  
  const profile = await getProfile(tokens.access_token);
  console.log('Profile:', profile.name);
})();
```

### Using `axios`

```javascript
const axios = require('axios');

const BASE_URL = 'http://localhost:8000/api/v1';

// Create axios instance
const api = axios.create({
  baseURL: BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Register user
async function registerUser() {
  const response = await api.post('/auth/register', {
    email: 'user@example.com',
    name: 'User Name',
    password: 'Password123!@#',
  });
  return response.data;
}

// Login
async function login() {
  const response = await api.post('/auth/login', {
    email: 'user@example.com',
    password: 'Password123!@#',
  });
  return response.data;
}

// Get profile
async function getProfile(accessToken) {
  const response = await api.get('/profile', {
    headers: {
      'Authorization': `Bearer ${accessToken}`,
    },
  });
  return response.data;
}

// Usage
(async () => {
  try {
    const user = await registerUser();
    console.log('User registered:', user.email);
    
    const tokens = await login();
    console.log('Logged in successfully');
    
    const profile = await getProfile(tokens.access_token);
    console.log('Profile:', profile.name);
  } catch (error) {
    console.error('Error:', error.response?.data || error.message);
  }
})();
```

## Error Handling Examples

### Python Error Handling

```python
import requests

def safe_api_call():
    try:
        response = requests.post(
            "http://localhost:8000/api/v1/auth/login",
            json={
                "email": "wrong@example.com",
                "password": "wrongpassword"
            }
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 401:
            print("Invalid credentials")
        elif e.response.status_code == 422:
            print("Validation error:", e.response.json())
        else:
            print(f"HTTP error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
```

### JavaScript Error Handling

```javascript
async function safeLogin() {
  try {
    const response = await fetch('http://localhost:8000/api/v1/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: 'wrong@example.com',
        password: 'wrongpassword',
      }),
    });
    
    if (!response.ok) {
      const error = await response.json();
      
      switch (response.status) {
        case 401:
          console.error('Invalid credentials');
          break;
        case 422:
          console.error('Validation error:', error.detail);
          break;
        case 429:
          console.error('Rate limit exceeded');
          break;
        default:
          console.error('Error:', error.detail);
      }
      return null;
    }
    
    return response.json();
  } catch (error) {
    console.error('Network error:', error);
    return null;
  }
}
```

## Common Response Codes

- **200 OK**: Request successful
- **201 Created**: Resource created successfully
- **204 No Content**: Resource deleted successfully
- **400 Bad Request**: Invalid request data
- **401 Unauthorized**: Authentication required or invalid credentials
- **403 Forbidden**: Insufficient permissions
- **404 Not Found**: Resource not found
- **409 Conflict**: Resource already exists (e.g., duplicate email)
- **422 Unprocessable Entity**: Validation errors
- **429 Too Many Requests**: Rate limit exceeded
- **500 Internal Server Error**: Server error

## Rate Limiting

The API implements rate limiting (default: 60 requests per minute per endpoint). If you exceed the limit, you'll receive:

```json
{
  "detail": "Rate limit exceeded. Please try again later."
}
```

**HTTP Status**: 429 Too Many Requests

## Best Practices

1. **Store tokens securely**: Never expose access tokens in client-side code
2. **Refresh tokens**: Use refresh tokens to get new access tokens
3. **Handle errors**: Always implement proper error handling
4. **Use HTTPS**: In production, always use HTTPS
5. **Validate inputs**: Validate data before sending to API
6. **Set timeouts**: Configure appropriate request timeouts
7. **Retry logic**: Implement exponential backoff for retries
8. **Cache responses**: Cache responses when appropriate

---

For more examples and interactive documentation, visit: http://localhost:8000/docs
