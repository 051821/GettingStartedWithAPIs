from fastapi import APIRouter
import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas  import IssueCreate, IssueOut, IssueUpdate
from app.storage import load_data, save_data
                   #global prefix    documentation

router = APIRouter(prefix="/api/v1/issues",tags=["issues"])

@router.get("/", response_model=list[IssueOut])
def get_issue():
    """Retrive all issues"""
    issues = load_data()
    return issues


@router.get("/{issue_id}", response_model=IssueOut)
def get_issue_by_id(issue_id: str):
    """Retrive issue by id"
    issue_id: str
        - This is a path parameter that identifies which issue to retrieve.
        - It is passed in the URL (e.g., /api/v1/issues/{issue_id})
    The function retrieves the specified issue from data/issues.json file.
    """
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")

# router decorator for POST request
# This endpoint will create a new issue
# "/" means this route is the base route of this router
# response_model ensures the response follows the IssueOut schema
# status_code=201 means a resource was successfully created

@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED)

def create_issue(issue: IssueCreate):
    """
    Create new issue

    issue: IssueCreate
        - FastAPI automatically converts the incoming JSON request
          body into a Pydantic model (IssueCreate).
        - This ensures validation of input data.

    The issue is stored inside data/issues.json file.
    """

    # load_data() reads the existing issues from the JSON file
    # It returns a Python list containing all stored issues
    issues = load_data()

    # Creating a new issue dictionary
    # uuid.uuid4() generates a unique identifier for every issue
    # str() converts the UUID object into string so it can be stored in JSON
    new_issue = {
        "id": str(uuid.uuid4()),  # unique id for each issue

        # getting title from request body
        "title": issue.title,

        # getting description from request body
        "description": issue.description,

        # issue.priority is an Enum object
        # .value extracts the actual string value of the enum
        # Example: Priority.HIGH -> "high"
        "priority": issue.priority.value,

        # setting default status of a newly created issue
        "status": "open"
    }

    # Append the newly created issue to the existing issues list
    issues.append(new_issue)

    # save_data() writes the updated issues list back to issues.json
    save_data(issues)

    # Returning the newly created issue
    # FastAPI will validate this response against IssueOut schema
    # and automatically convert it to JSON response
    return new_issue


@router.put("/{issue_id}", response_model=IssueOut)
def update_issue(issue_id: str, issue: IssueUpdate):
    """
    Update an existing issue

    issue_id: str
        - This is a path parameter that identifies which issue to update.
        - It is passed in the URL (e.g., /api/v1/issues/{issue_id})

    issue: IssueUpdate
        - This is the request body containing fields to update.
        - All fields are optional, so the user can update any subset of fields.

    The function updates the specified issue in data/issues.json file.
    """

    # Load existing issues from storage
    issues = load_data()

    # Find the issue with the given ID
    for i, existing_issue in enumerate(issues):
        if existing_issue["id"] == issue_id:
            # Update fields if they are provided in the request
            if issue.title is not None:
                existing_issue["title"] = issue.title
            if issue.description is not None:
                existing_issue["description"] = issue.description
            if issue.priority is not None:
                existing_issue["priority"] = issue.priority.value
            if issue.status is not None:
                existing_issue["status"] = issue.status.value

            # Save the updated issues list back to storage
            save_data(issues)

            # Return the updated issue
            return existing_issue

    # If no issue with the given ID was found, raise a 404 error
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: str):
    issue = load_data()
    for i, existing_issue in enumerate(issue):
        if existing_issue["id"] == issue_id:
            del issue[i]
            save_data(issue)
            return {"id deleted": issue_id}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")