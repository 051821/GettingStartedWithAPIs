# FastAPI Project Documentation

## 1. What is FastAPI

**FastAPI** is a modern, high-performance web framework used to build APIs with **Python 3.7+**.

It is designed to make API development **fast, easy, and production-ready** by using modern Python features like **type hints**.

FastAPI is built on top of two powerful libraries:

* **Starlette** → handles web functionality (routing, middleware, requests, responses)
* **Pydantic** → handles data validation and serialization

FastAPI also follows the **ASGI (Asynchronous Server Gateway Interface)** standard, which allows handling many requests at the same time using asynchronous programming.

Typical server used with FastAPI:

* **Uvicorn** (ASGI server)

---

# 2. WSGI vs ASGI

### WSGI (Web Server Gateway Interface)

Traditional Python web frameworks like **Flask** and **Django** use WSGI.

Characteristics:

* Synchronous
* Processes one request at a time
* Not ideal for high-concurrency applications

Example:
If 100 users send requests, the server processes them sequentially.

---

### ASGI (Asynchronous Server Gateway Interface)

FastAPI uses ASGI.

Characteristics:

* Asynchronous
* Can process multiple requests concurrently
* Better for real-time systems, APIs, and microservices

Example:
If 100 users send requests, the server can handle many simultaneously.

Common ASGI servers:

* Uvicorn
* Hypercorn
* Daphne

---

# 3. Key Features of FastAPI

## 3.1 High Performance

FastAPI is one of the **fastest Python web frameworks**, comparable to NodeJS and Go.

Reasons:

* ASGI architecture
* asynchronous support
* efficient request handling

---

## 3.2 Automatic Data Validation

FastAPI uses **Pydantic models** for validating incoming data.

Example request body:

```json
{
 "title": "Login bug",
 "description": "User cannot login",
 "priority": "high"
}
```

Example schema:

```python
from pydantic import BaseModel

class Issue(BaseModel):
    title: str
    description: str
    priority: str
```

FastAPI automatically:

* validates data types
* returns validation errors
* converts JSON → Python objects

---

## 3.3 Type Hints

FastAPI heavily relies on **Python type hints**.

Type hints allow developers to specify expected types.

Example:

```python
def add(a: int, b: int) -> int:
    return a + b
```

Benefits:

* better code readability
* automatic validation
* improved IDE support
* automatic API documentation

---

## 3.4 Automatic Interactive Documentation

FastAPI automatically generates **API documentation using OpenAPI**.

Two interfaces are provided:

### Swagger UI

URL:

```
/docs
```

Features:

* interactive API testing
* try requests directly from browser
* view request and response schemas

Example actions:

* GET
* POST
* PUT
* DELETE

---

### ReDoc

URL:

```
/redoc
```

Features:

* clean documentation layout
* detailed API description
* easier for reading large APIs

---

# 4. What is OpenAPI

**OpenAPI** is a standard specification used to describe REST APIs.

FastAPI automatically generates an **OpenAPI schema** based on:

* routes
* request models
* response models
* type hints

The OpenAPI JSON is available at:

```
/openapi.json
```

This schema powers:

* Swagger UI
* ReDoc
* API client generation tools

---

# 5. Dependency Injection

FastAPI provides a powerful **dependency injection system**.

Dependencies are functions that FastAPI automatically runs before an endpoint.

Example use cases:

* authentication
* database connections
* request validation
* security checks

Example:

```python
from fastapi import Depends

def get_current_user():
    return {"user": "admin"}

@app.get("/profile")
def read_profile(user = Depends(get_current_user)):
    return user
```

FastAPI automatically executes the dependency.

---

# 6. Middleware

Middleware is a function that runs **before and after every request**.

It can be used for:

* logging
* authentication
* request timing
* modifying responses

Example:

```python
@app.middleware("http")
async def timer_middleware(request, call_next):

    start = time.time()

    response = await call_next(request)

    process_time = time.time() - start
    response.headers["X-Process-Time"] = str(process_time)

    return response
```

Purpose:

* measure API response time
* add custom headers
* monitor requests

---

# 7. CORS Middleware

CORS stands for **Cross-Origin Resource Sharing**.

Browsers block requests from different domains by default.

Example:

Frontend:

```
http://localhost:3000
```

Backend:

```
http://localhost:8000
```

To allow cross-origin requests:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Production usually restricts origins:

```python
allow_origins=["https://myfrontend.com"]
```

---

# 8. Security Features

FastAPI provides built-in utilities for implementing authentication systems.

Supported methods:

* OAuth2
* JSON Web Tokens (JWT)
* API Keys
* HTTP Basic Authentication

Example:

```python
from fastapi.security import OAuth2PasswordBearer
```

Used in:

* secure APIs
* authentication systems
* user authorization

---

# 9. WebSocket Support

FastAPI supports **WebSockets** for real-time communication.

Used in:

* chat applications
* live dashboards
* real-time notifications

Example:

```python
@app.websocket("/ws")
async def websocket_endpoint(websocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(data)
```

---

# 10. FastAPI Project Structure

Typical production structure:

```
app/
│
├── main.py
│
├── routes/
│   └── issues.py
│
├── schemas/
│   └── issue_schema.py
│
├── middleware/
│   └── timer.py
│
├── storage.py
│
└── data/
    └── issues.json
```

---

# 11. Advantages of FastAPI

* Very high performance
* Automatic API documentation
* Built-in validation
* Async support
* Easy to learn
* Production ready
* Excellent developer experience

---
# FastAPI + JSON Cheat Sheet (Backend / AI Engineer Quick Guide)

## 1. JSON in FastAPI

FastAPI automatically works with **JSON** for both requests and responses.

Typical API flow:

```
Client → JSON Request → FastAPI → Python Object → Process → JSON Response
```

Example request:

```json
{
 "title": "Login bug",
 "description": "User cannot login",
 "priority": "high"
}
```

FastAPI converts this automatically into a **Python object** using Pydantic.

---

# 2. Request Body (POST)

When sending data to the API, we define a **Pydantic schema**.

Example:

```python
from pydantic import BaseModel

class IssueCreate(BaseModel):
    title: str
    description: str
    priority: str
```

Endpoint:

```python
from fastapi import FastAPI

app = FastAPI()

@app.post("/issues")
def create_issue(issue: IssueCreate):
    return issue
```

Request:

```json
{
 "title": "Login bug",
 "description": "User cannot login",
 "priority": "high"
}
```

FastAPI automatically:

* parses JSON
* validates fields
* converts JSON → Python object

---

# 3. Response Models

Response models control **what the API returns**.

Example:

```python
class IssueOut(BaseModel):
    id: str
    title: str
    description: str
```

Endpoint:

```python
@app.post("/issues", response_model=IssueOut)
def create_issue(issue: IssueCreate):
    return {
        "id": "123",
        "title": issue.title,
        "description": issue.description
    }
```

FastAPI ensures the response matches the schema.

---

# 4. Automatic Validation

Example schema:

```python
from pydantic import Field

class IssueCreate(BaseModel):

    title: str = Field(min_length=3, max_length=100)
    description: str
```

Invalid request:

```json
{
 "title": "A"
}
```

Response:

```json
{
 "detail": [
  {
   "msg": "String should have at least 3 characters"
  }
 ]
}
```

FastAPI returns **422 Validation Error automatically**.

---

# 5. Query Parameters

Parameters in function signature become query parameters.

Example:

```python
@app.get("/items")
def get_items(limit: int):
    return {"limit": limit}
```

Request:

```
GET /items?limit=10
```

---

# 6. Path Parameters

Dynamic parts of URLs.

Example:

```python
@app.get("/issues/{issue_id}")
def get_issue(issue_id: int):
    return {"issue_id": issue_id}
```

Request:

```
GET /issues/5
```

FastAPI automatically converts `"5"` → `int`.

---

# 7. JSON Serialization

FastAPI automatically converts Python objects to JSON.

Example:

```python
@app.get("/user")
def get_user():
    return {"name": "Anushka", "age": 21}
```

Response:

```json
{
 "name": "Anushka",
 "age": 21
}
```

---

# 8. Enums in JSON APIs

Used to restrict values.

Example:

```python
from enum import Enum

class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
```

Schema:

```python
class IssueCreate(BaseModel):
    title: str
    priority: Priority
```

Invalid request:

```json
{
 "priority": "urgent"
}
```

FastAPI returns validation error.

---

# 9. Optional Fields

Used for **update APIs**.

Example:

```python
from typing import Optional

class IssueUpdate(BaseModel):

    title: Optional[str] = None
    description: Optional[str] = None
```

Request:

```json
{
 "title": "Updated title"
}
```

---

# 10. File JSON Storage Example

Example save data:

```python
import json

def save_data(data):

    with open("issues.json","w") as f:
        json.dump(data,f,indent=2)
```

Load data:

```python
def load_data():

    with open("issues.json","r") as f:
        return json.load(f)
```

---

# 11. Automatic API Documentation

FastAPI generates documentation automatically.

Swagger UI:

```
http://localhost:8000/docs
```

ReDoc:

```
http://localhost:8000/redoc
```

These are generated using **OpenAPI schema**.

---

# 12. Dependency Injection

Used for reusable logic like authentication.

Example:

```python
from fastapi import Depends

def get_user():
    return "admin"

@app.get("/profile")
def profile(user = Depends(get_user)):
    return {"user": user}
```

---

# 13. Middleware Example

Middleware runs before and after every request.

Example:

```python
@app.middleware("http")
async def timer(request, call_next):

    response = await call_next(request)

    response.headers["X-App"] = "FastAPI"

    return response
```

---

# 14. CORS Middleware

Used when frontend calls backend.

Example:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
```

---

# 15. FastAPI Request Flow

```
Client Request (JSON)
        ↓
FastAPI Router
        ↓
Pydantic Validation
        ↓
Endpoint Function
        ↓
Python Response
        ↓
FastAPI converts → JSON
        ↓
Client receives response
```

---

# 16. Most Important FastAPI Concepts

| Concept         | Purpose                       |
| --------------- | ----------------------------- |
| Pydantic Models | Request & Response validation |
| Type Hints      | Define expected data types    |
| Response Model  | Control API output            |
| Depends()       | Dependency injection          |
| Middleware      | Request/response processing   |
| CORS            | Allow frontend access         |
| OpenAPI         | API documentation             |

---

# 12. Summary

FastAPI is a powerful framework for building modern APIs in Python.

It combines:

* ASGI performance
* automatic validation
* interactive documentation
* clean architecture

This makes FastAPI one of the most popular frameworks for building:

* backend services
* microservices
* AI/ML APIs
* high-performance web applications.

---
