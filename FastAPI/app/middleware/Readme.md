# FastAPI Middleware – Complete Guide

## 1. What is Middleware?

Middleware is a function that runs **before and/or after every request** in a FastAPI application.

It sits between the **client request** and the **API endpoint**.

Middleware can:

* inspect requests
* modify responses
* add headers
* log requests
* measure execution time
* handle authentication
* implement security checks

---

# 2. Request Lifecycle with Middleware

When a request hits a FastAPI application, it follows this flow:

```text
Client Request
      ↓
Middleware (Before Request)
      ↓
Route / Endpoint Function
      ↓
Middleware (After Response)
      ↓
Response Sent to Client
```

This means middleware can run **both before and after** the endpoint logic.

---

# 3. Basic Middleware Example

FastAPI provides a decorator to create middleware.

```python
from fastapi import FastAPI
import time

app = FastAPI()

@app.middleware("http")
async def timer_middleware(request, call_next):

    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time

    response.headers["X-Process-Time"] = str(process_time)

    return response
```

### What this middleware does

1. Runs before the endpoint executes
2. Records start time
3. Calls the endpoint using `call_next`
4. Calculates execution time
5. Adds a custom header in the response

Response header example:

```text
X-Process-Time: 0.0234
```

---

# 4. Middleware Function Parameters

### request

Represents the incoming HTTP request.

Contains:

* headers
* body
* query parameters
* path parameters
* cookies

Example:

```python
request.url
request.method
request.headers
```

---

### call_next

`call_next` passes the request to the **next step in the pipeline**.

It executes the endpoint function and returns the response.

Example:

```python
response = await call_next(request)
```

Without `call_next`, the request **will never reach the endpoint**.

---

# 5. Middleware Execution Order

If multiple middleware are used, they execute in order.

Example:

```text
Middleware A (Before)
Middleware B (Before)
Endpoint
Middleware B (After)
Middleware A (After)
```

Example code:

```python
app.middleware("http")(middleware_a)
app.middleware("http")(middleware_b)
```

---

# 6. Common Use Cases of Middleware

Middleware is used for many backend tasks.

### Logging

Log incoming requests.

```python
@app.middleware("http")
async def log_requests(request, call_next):

    print(f"Request: {request.method} {request.url}")

    response = await call_next(request)

    return response
```

---

### Authentication

Check tokens before allowing access.

Example:

```python
@app.middleware("http")
async def auth_middleware(request, call_next):

    token = request.headers.get("Authorization")

    if not token:
        return JSONResponse(status_code=401, content={"error":"Unauthorized"})

    return await call_next(request)
```

---

### Performance Monitoring

Measure request execution time.

Example:

```python
response.headers["X-Process-Time"]
```

Used in production monitoring tools.

---

### Security

Middleware can enforce:

* API key validation
* rate limiting
* IP blocking

---

# 7. Built-in Middleware in FastAPI

FastAPI provides several built-in middleware components.

---

## CORS Middleware

CORS stands for **Cross-Origin Resource Sharing**.

Browsers block requests from different domains by default.

Example:

Frontend:

```text
http://localhost:3000
```

Backend:

```text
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
    allow_headers=["*"]
)
```

---

## Trusted Host Middleware

Protects against host header attacks.

```python
from starlette.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["example.com", "*.example.com"]
)
```

---

## GZip Middleware

Compresses response data to reduce payload size.

```python
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZipMiddleware, minimum_size=1000)
```

---

## HTTPS Redirect Middleware

Redirects HTTP requests to HTTPS.

```python
from starlette.middleware.httpsredirect import HTTPSRedirectMiddleware

app.add_middleware(HTTPSRedirectMiddleware)
```

---

# 8. Custom Middleware vs Built-in Middleware

| Type                | Description                     |
| ------------------- | ------------------------------- |
| Custom Middleware   | Developer-defined logic         |
| Built-in Middleware | Provided by FastAPI / Starlette |

Example:

Custom middleware:

```python
@app.middleware("http")
```

Built-in middleware:

```python
app.add_middleware(CORSMiddleware)
```

---

# 9. Adding Middleware in FastAPI

There are two ways to add middleware.

---

### Method 1 – Decorator Style

```python
@app.middleware("http")
async def custom_middleware(request, call_next):
    response = await call_next(request)
    return response
```

---

### Method 2 – add_middleware()

Used for built-in middleware.

```python
app.add_middleware(CORSMiddleware)
```

---

# 10. Middleware vs Dependency Injection

Both run before endpoints but serve different purposes.

| Feature                 | Middleware        | Dependency                 |
| ----------------------- | ----------------- | -------------------------- |
| Runs for all routes     | Yes               | No                         |
| Runs per endpoint       | No                | Yes                        |
| Access request/response | Yes               | Limited                    |
| Best for                | logging, security | authentication, DB session |

---

# 11. Example Project Structure

Typical FastAPI middleware setup:

```text
app/
│
├── main.py
│
├── middleware/
│   └── timer.py
│
├── routes/
│   └── issues.py
│
├── schemas/
│   └── issue_schema.py
│
└── data/
    └── issues.json
```

Example middleware file:

```python
# middleware/timer.py

import time

async def timing_middleware(request, call_next):

    start = time.time()

    response = await call_next(request)

    process_time = time.time() - start

    response.headers["X-Process-Time"] = str(process_time)

    return response
```

Registering middleware:

```python
app.middleware("http")(timing_middleware)
```

---

# 12. When to Use Middleware

Middleware is useful for:

* request logging
* authentication
* performance monitoring
* header modification
* security enforcement
* analytics
* rate limiting

---

# 13. Summary

Middleware is an important part of FastAPI's request handling system.

It allows developers to intercept and modify requests and responses globally across the application.

FastAPI supports:

* custom middleware
* built-in middleware
* integration with Starlette middleware

This makes it powerful for building scalable and secure APIs.

---

# Key Takeaway

```text
Client Request
      ↓
Middleware
      ↓
API Endpoint
      ↓
Middleware
      ↓
Client Response
```

Middleware acts as a **processing layer around API requests and responses**.

---
