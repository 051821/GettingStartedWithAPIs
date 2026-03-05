# ------------------------------------------------------------
# Pydantic Schema Explanation (for FastAPI POST/PUT APIs)
#
# In FastAPI, Pydantic models define the structure of data
# coming into the API (request body) and going out of the API
# (response body).
#
# Pydantic automatically:
# - Validates incoming JSON data
# - Converts JSON -> Python objects
# - Enforces type safety
# - Returns validation errors automatically
# - Generates documentation in Swagger UI (/docs)
#
# Example Request Body (JSON):
#
# {
#   "title": "Login bug",
#   "description": "User cannot login",
#   "priority": "high"
# }
#
# FastAPI converts this JSON into a Python object using
# the Pydantic model (IssueCreate).
# ------------------------------------------------------------


# Enum is used to restrict values to a fixed set of choices.
# This prevents invalid values from being passed to the API.
# Example: priority must be only low, medium, or high.
from enum import Enum


# BaseModel is the base class used to create Pydantic models.
# Field is used to define validation rules for fields.
from pydantic import BaseModel, Field


# Optional is used when a field may or may not be present.
# Commonly used for update APIs.
from typing import Optional


# ------------------------------------------------------------
# Issue Status Enum
#
# This defines all possible issue statuses.
# Only these values will be allowed.
# If a user sends anything else, FastAPI returns a validation error.
# ------------------------------------------------------------
class IssueStatus(str, Enum):

    # Issue is newly created
    open = "open"

    # Issue is currently being worked on
    in_progress = "in_progress"

    # Issue is resolved or completed
    closed = "closed"


# ------------------------------------------------------------
# Issue Priority Enum
#
# Restricts priority to only three values.
# Enums improve validation and prevent invalid inputs.
# ------------------------------------------------------------
class IssuePriority(str, Enum):

    # Low priority issue
    low = "low"

    # Medium priority issue
    medium = "medium"

    # High priority issue
    high = "high"


# ------------------------------------------------------------
# IssueCreate Schema
#
# Used when creating a new issue (POST request).
#
# Example endpoint:
# POST /issues
#
# Only the fields defined here are allowed in the request body.
# ------------------------------------------------------------
class IssueCreate(BaseModel):

    # Title of the issue
    # Field() allows validation constraints
    # min_length ensures at least 3 characters
    # max_length prevents extremely long titles
    title: str = Field(min_length=3, max_length=100)

    # Detailed description of the issue
    description: str = Field(min_length=3, max_length=1000)

    # Priority of the issue
    # Default value is "medium" if the client does not send priority
    priority: IssuePriority = IssuePriority.medium


# ------------------------------------------------------------
# IssueUpdate Schema
#
# Used for updating an existing issue (PUT/PATCH request).
#
# All fields are Optional because the user may update
# only one field instead of all fields.
#
# Example request:
# PATCH /issues/123
#
# {
#   "status": "closed"
# }
# ------------------------------------------------------------
class IssueUpdate(BaseModel):

    # Optional title update
    title: Optional[str] = Field(default=None, max_length=100)

    # Optional description update
    description: Optional[str] = Field(default=None, max_length=1000)

    # Optional priority update
    priority: Optional[IssuePriority] = IssuePriority.medium

    # Optional status update
    status: Optional[IssueStatus] = None


# ------------------------------------------------------------
# IssueOut Schema
#
# This schema defines the structure of the response returned
# by the API when sending issue data back to the client.
#
# It ensures the response always follows this format.
#
# Example Response:
#
# {
#   "id": "8a0d3b4f-2f2a-4a6a-92e1-bf63c8e12345",
#   "title": "Login bug",
#   "description": "User cannot login",
#   "priority": "high",
#   "status": "open"
# }
# ------------------------------------------------------------
class IssueOut(BaseModel):

    # Unique identifier for the issue (UUID string)
    id: str

    # Issue title
    title: str

    # Issue description
    description: str

    # Issue priority
    priority: IssuePriority

    # Issue status
    status: IssueStatus