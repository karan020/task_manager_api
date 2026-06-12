task_manager_api/
|---->app/
|      |->main.py
|      |->db/
|         |->database.py
|      |->models/
|           |->task_model.py
|      |->schemas/
|           |->task_schema.py
|      |->respositories/
|           |->task_respository.py
|      |->routes/
|           |->task_routes.py
|      |->services/
|           |->task_service.py
|
|
|
|->tasks.db
|
|->requirements.txt
|
|->README.md

Run: uvicorn app.main:app --reload
