# Import the main FastAPI class to instantiate your web application.
from fastapi import FastAPI

# Import the database function to initialize your SQLite database table setup.
from app.db.database import create_table

# Import the router instance containing all your task-specific endpoints.
from app.routes.task_routes import router

# Initialize the FastAPI app instance and configure its interactive documentation title.
app = FastAPI(title="Task Management API")

# Execute the database setup logic to guarantee the tasks table exists at startup.
create_table()

# Register the task routes into the main application routing table for handling requests.
app.include_router(router)
