# Import APIRouter to handle the endpoints for this specific module.
from fastapi import APIRouter
# Import HTTPException to return specific HTTP error status codes to clients.
from fastapi import HTTPException

# Import the data validation models used for processing incoming request payloads.
from app.schemas.task_schema import TaskCreate, TaskUpdate

# Import the business logic layer to handle backend task workflows.
from app.services.task_service import TaskService

# Initialize an isolated router instance specifically for task-related endpoints.
router = APIRouter()


# Define a POST endpoint for creating tasks that returns an HTTP 201 status.
@router.post("/tasks", status_code=201)
# Define the controller function that validates incoming data against the TaskCreate schema.
def create_task(task: TaskCreate):

    # Start a try block to catch potential business logic validation errors.
    try:

        # Delegate task creation to the service layer and capture the generated ID.
        task_id = TaskService.create(task)

        # Return a success message alongside the new task ID upon successful creation.
        return {"message": "Task Created", "task_id": task_id}

    # Catch ValueError exceptions raised by the service layer, such as invalid statuses.
    except ValueError as e:

        # Raise an HTTP 400 Bad Request error containing the specific exception message.
        raise HTTPException(status_code=400, detail=str(e))


# Define a GET endpoint to fetch the collection of all available tasks.
@router.get("/tasks")
# Define the controller function to handle incoming requests for retrieving all tasks.
def get_tasks():

    # Call the service layer to retrieve the complete list of tasks and return it.
    return TaskService.get_all()


# Define a GET endpoint to fetch a single specific task using a path parameter.
@router.get("/tasks/{task_id}")
# Define the controller function, enforcing that the incoming path parameter must be an integer.
def get_task(task_id: int):

    # Request the specific task data from the service layer using its identifier.
    task = TaskService.get_by_id(task_id)

    # Check if the service layer failed to find a matching task record.
    if not task:

        # Raise an HTTP 404 Not Found error if the requested record does not exist.
        raise HTTPException(status_code=404, detail="Task not found")

    # Return the retrieved task data back to the client if found.
    return task
