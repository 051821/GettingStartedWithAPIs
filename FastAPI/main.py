# Import FastAPI class used to create the API application
from fastapi import FastAPI

# Import the router that contains all issue-related endpoints
# We rename it to issues_router for clarity
from app.routes.issues import router as issues_router


# Import custom middleware that measures request processing time
from app.middleware.timer import timing_middleware

# Import CORS middleware provided by FastAPI / Starlette
from fastapi.middleware.cors import CORSMiddleware


# Create the FastAPI application instance
app = FastAPI()


# Register custom middleware
# "http" means this middleware will run for every HTTP request
# timing_middleware will execute before and after each request
# It is commonly used to measure request processing time
app.middleware("http")(timing_middleware)


# Register the issues router
# This connects all endpoints defined in routes/issues.py to the main app
# Example:
# If issues.py contains:
# @router.get("/issues")
# Then the final endpoint becomes:
# http://localhost:8000/issues
app.include_router(issues_router)


# Add CORS middleware
# CORS (Cross-Origin Resource Sharing) allows frontend apps
# from different domains to call this API

app.add_middleware(
    CORSMiddleware,

    # allow_origins specifies which domains can access the API
    # "*" means allow all domains (good for development, not recommended for production)
    allow_origins=["*"],

    # allow_credentials allows cookies or authentication headers
    allow_credentials=True,

    # allow_methods specifies which HTTP methods are allowed
    # "*" means allow all methods (GET, POST, PUT, DELETE etc.)
    allow_methods=["*"],

    # allow_headers specifies which headers can be included in requests
    allow_headers=["*"],
)





## The following code snippets are examples of how to use the requests library to make HTTP requests to an API. They demonstrate how to send a GET request, check the status code, and access specific fields from the JSON response.


# dic = [
#     {"c_id":1,"AI" : "Artificial Intelligence"}, 
#     {"c_id":2,"Ml" : "Machine Learning"}, 
#     {"c_id":3," DL ":"Deep Learning"},
#     ]

# #var.method(endpoint like home)

# @app.get("/")
# def home_page():
#     return{"this is home page" : "ok"}

# @app.get("/health")
# def health_check():
#     return {"status": "ok"}

# @app.get("/dict")
# def get_dict():
#     return dic
#         #path param
# @app.get("/dict/{c_id}")
#                 #python type hit
# def get_cid(id: int):
#     for i in dic:
#         if i["c_id"] == id:
#             return i
#     return {"error" : "not found"}



# #post req

# @app.post("/items")
# def create_item(item: dict):
#     dic.append(item)
#     return item

