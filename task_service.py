# Import the datetime class from the built-in datetime module to handle timestamps
from datetime import datetime

# Import the TaskRepository class from the app's repositories layer to handle database operations
from app.repositories.task_repository import (
    TaskRepository
)


# Define a service class to handle the business logic for managing tasks
class TaskService:

    # Define a class-level list containing the only allowed status values for a task
    VALID_STATUS = [
        "pending",
        "completed"
    ]

    # Define a static method to handle the business logic of creating a new task
    @staticmethod
    def create(task):

        # Check if the incoming task's status is not present in the allowed statuses list
        if task.status not in \
                TaskService.VALID_STATUS:

            # Raise a ValueError exception if the status validation fails
            raise ValueError(
                "Invalid Status"
            )

        # Call the repository layer to insert the validated task details into the database
        return TaskRepository.create_task(
            task.title,                      # Pass the task's title
            task.description,                # Pass the task's description
            task.status,                     # Pass the validated task status
            datetime.now().isoformat()       # Generate and pass the current local timestamp in ISO format
        )

    # Define a static method to retrieve all tasks from the system
    @staticmethod
    def get_all():

        # Forward the call to the repository layer to fetch all task records from the database
        return TaskRepository.get_all_tasks()

    # Define a static method to retrieve a single specific task using its unique identifier
    @staticmethod
    def get_by_id(task_id):

        # Forward the call to the repository layer to fetch the task corresponding to the given ID
        return TaskRepository.get_task(
            task_id                          # Pass the unique task identifier
        )