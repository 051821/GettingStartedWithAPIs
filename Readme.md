## JSON VS JSONIFY


# JSON Cheat Sheet (Quick Reference)

## 1. What is JSON?

**JSON (JavaScript Object Notation)** is a lightweight data format used for **data exchange between client and server**.

It is:

* Easy for humans to read and write
* Easy for machines to parse and generate
* Language-independent

JSON is commonly used in:

* REST APIs
* Web applications
* Configuration files
* Data storage
* Microservices communication

Example JSON:

```json
{
  "name": "Anushka",
  "age": 21,
  "skills": ["Python", "FastAPI", "Machine Learning"]
}
```

---

# 2. JSON Data Types

| Type    | Example                          |
| ------- | -------------------------------- |
| String  | `"name": "Anushka"`              |
| Number  | `"age": 21`                      |
| Boolean | `"is_student": true`             |
| Object  | `"address": { "city": "Delhi" }` |
| Array   | `"skills": ["Python","AI"]`      |
| Null    | `"middle_name": null`            |

---

# 3. JSON Structure Rules

### Objects

Objects are enclosed in `{ }`.

```json
{
 "name": "Anushka",
 "age": 21
}
```

---

### Arrays

Arrays are enclosed in `[ ]`.

```json
{
 "skills": ["Python", "C++", "AI"]
}
```

---

### Nested JSON

```json
{
 "user": {
   "name": "Anushka",
   "age": 21
 },
 "skills": ["Python", "ML"]
}
```

---

# 4. JSON vs Python Dictionary

| JSON                    | Python                |
| ----------------------- | --------------------- |
| `{ "name": "Anushka" }` | `{"name": "Anushka"}` |
| `true`                  | `True`                |
| `false`                 | `False`               |
| `null`                  | `None`                |

---

# 5. Python JSON Commands (Most Important)

Python uses the **json module** to work with JSON data.

```python
import json
```

---

## json.loads()

Convert **JSON string → Python dictionary**

```python
import json

data = '{"name": "Anushka", "age": 21}'
result = json.loads(data)

print(result["name"])
```

Output:

```
Anushka
```

---

## json.dumps()

Convert **Python dictionary → JSON string**

```python
import json

data = {"name": "Anushka", "age": 21}

json_data = json.dumps(data)

print(json_data)
```

Output:

```
{"name": "Anushka", "age": 21}
```

---

## json.load()

Read JSON **from a file**

```python
import json

with open("data.json","r") as f:
    data = json.load(f)

print(data)
```

---

## json.dump()

Write JSON **to a file**

```python
import json

data = {"name":"Anushka","age":21}

with open("data.json","w") as f:
    json.dump(data,f)
```

---

# 6. JSON Formatting Options

## indent

Makes JSON readable.

```python
json.dumps(data, indent=2)
```

Output:

```json
{
  "name": "Anushka",
  "age": 21
}
```

---

## sort_keys

Sort JSON keys alphabetically.

```python
json.dumps(data, indent=2, sort_keys=True)
```

---

# 7. JSON Pipeline

Typical API workflow:

```
Client sends JSON
        ↓
FastAPI receives request
        ↓
Pydantic validates data
        ↓
Python dictionary/object created
        ↓
Backend processes data
        ↓
Response returned as JSON
```

---

# 8. Common JSON Errors

### Invalid JSON (missing quotes)

❌ Wrong

```json
{
 name: "Anushka"
}
```

✅ Correct

```json
{
 "name": "Anushka"
}
```

---

### Trailing comma

❌ Wrong

```json
{
 "name": "Anushka",
}
```

---

# 9. JSON in APIs

Example request:

```
POST /users
```

Body:

```json
{
 "name": "Anushka",
 "age": 21
}
```

Response:

```json
{
 "id": 1,
 "name": "Anushka"
}
```

---

# 10. Quick Summary

| Command        | Purpose                   |
| -------------- | ------------------------- |
| `json.loads()` | JSON string → Python dict |
| `json.dumps()` | Python dict → JSON string |
| `json.load()`  | Read JSON file            |
| `json.dump()`  | Write JSON file           |

---

# 11. Simple Rule to Remember

```
loads  → string
dumps  → string

load   → file
dump   → file
```

---

# 12. Where JSON is Used

* REST APIs
* FastAPI / Flask backends
* configuration files
* microservices communication
* frontend-backend data exchange
* machine learning model APIs

---

# 13. Example Full Workflow

Python API Example:

```python
import json

data = {"title":"Login bug","priority":"high"}

json_string = json.dumps(data)

parsed = json.loads(json_string)

print(parsed)
```

---

# Final Tip

If you remember just this, you can handle most JSON tasks:

```
dict ↔ json.dumps() ↔ string ↔ json.loads() ↔ dict
```

---



**jsonify (from Flask):**
jsonify is a function provided by the Flask web framework (flask.jsonify).
Its primary purpose is to simplify the process of returning JSON responses from a Flask application.
When you use jsonify, it takes Python data (like dictionaries or lists), serializes it into a JSON string,
 and then wraps this JSON string within a flask.Response object.
Crucially, jsonify automatically sets the Content-Type HTTP header to application/json, 
which is essential for web clients to correctly interpret the incoming data as JSON. 


Key Differences:
Scope:
JSON is a general data format, while jsonify is a specific function within the Flask framework.
Purpose:
json.dumps() converts Python data to a JSON string. jsonify converts Python data to a JSON string and packages 
it into a complete Flask Response object with the correct headers for an HTTP response.



### REQUEST

**Requests (with an 's'):**

Library:
requests is a popular, third-party Python library designed to simplify making HTTP requests. It provides a user-friendly API for sending various types of requests (GET, POST, PUT, DELETE, etc.) to web servers and handling their responses.
Functionality:
It handles many complexities of HTTP communication, such as connection pooling, cookie handling, authentication, and redirects, making web interaction easier for developers.
Usage:
You need to install it using pip install requests and then import it into your script using import requests.


**request (without an 's'):**
Concept:
In a broader sense, "request" refers to the act of sending a query or data to a server or an API. It's a general term describing the action of initiating communication.
Context in web frameworks:
Within web frameworks like Flask or Django, request often refers to an object that encapsulates the incoming HTTP request data received by the server. This object contains information about the client's request, such as the method, headers, URL, and any submitted form data or query parameters.
Usage:
In these frameworks, the request object is typically made available within view functions or handlers to allow you to access and process the client's request.
In summary:
requests (library): A specific Python library for making HTTP requests from your Python code.
request (concept/object): A general term for an HTTP request, and specifically, an object within web frameworks that represents an incoming HTTP request to your server-side application.




# Client-Side Errors (4xx)

These errors happen because the client (frontend, Postman, another service) did something wrong.

Code	Name	                  Cause
400	  Bad Request	        Invalid request format, missing required data, malformed JSON.
401	 Unauthorized	        Client is not authenticated or missing API key/token.
403	  Forbidden	            Client is authenticated but doesn’t have permission to access resource.
404	  Not Found	            Endpoint or resource does not exist.
405	  Method Not Allowed	Tried using POST on a GET-only endpoint (or vice versa).
408	 Request Timeout	    Server didn’t receive complete request in time.
429	 Too Many Requests	    Rate limit exceeded.

Example: Sending POST /new without JSON data → returns 400 Bad Request.

# Server-Side Errors (5xx)

These errors happen due to issues on the server/API side.

Code	      Name	                                 Cause
500	    Internal Server Error	       Something went wrong on the server (code exception, database failure).
501	    Not Implemented                API does not support the requested functionality.
502	    Bad Gateway	                   API server received invalid response from upstream server.
503     Service Unavailable	           Server is overloaded or under maintenance.
504	    Gateway Timeout	               Server didn’t get a timely response from upstream server.

Example: If your Flask app crashes when appending to data or sending to JSONPlaceholder → 500 Internal Server Error.

# Network / Connection Errors

These occur when the client or server cannot communicate due to network issues.

DNS lookup failure

Connection timeout

SSL certificate errors

Proxy/firewall blocking

