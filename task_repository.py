# Import the connection helper function from your database module.
from app.db.database import get_connection


# Define a class to handle direct database operations for tasks.
class TaskRepository:

    # Define a static method to insert a new task record.
    @staticmethod
    def create_task(title, description, status, created_at):
        # Open a new connection to the SQLite database file.
        conn = get_connection()
        # Create a database cursor to safely execute SQL queries.
        cursor = conn.cursor()
        # Run the parameterized SQL insert statement to avoid SQL injection.
        cursor.execute(
            """
            INSERT INTO tasks(
                title,
                description,
                status,
                created_at
            )
            VALUES(?,?,?,?)
            """,
            # Provide the tuple of values to inject into the placeholders.
            (title, description, status, created_at),
        )
        # Commit the transaction to save the new record permanently.
        conn.commit()
        # Retrieve the auto-incremented primary key ID of the row.
        task_id = cursor.lastrowid
        # Close the connection to free up database system resources.
        conn.close()
        # Return the new task identifier back to the caller.
        return task_id

    # Define a static method to fetch all task records.
    @staticmethod
    def get_all_tasks():
        # Open a new connection to the SQLite database file.
        conn = get_connection()
        # Create a database cursor to safely execute SQL queries.
        cursor = conn.cursor()
        # Execute an SQL selection statement targeting every row.
        cursor.execute("SELECT * FROM tasks")
        # Fetch every matching row as a list of data tuples.
        tasks = cursor.fetchall()
        # Close the connection to free up database system resources.
        conn.close()
        # Return the complete list of task tuples back.
        return tasks

    # Define a static method to fetch one task by identifier.
    @staticmethod
    def get_task(task_id):
        # Open a new connection to the SQLite database file.
        conn = get_connection()
        # Create a database cursor to safely execute SQL queries.
        cursor = conn.cursor()
        # Execute a parameterized query filtering by the primary key.
        cursor.execute(
            "SELECT * FROM tasks WHERE id=?",
            # Pass the target ID inside a single-element tuple.
            (task_id,),
        )
        # Retrieve the single matching row tuple, or None if empty.
        task = cursor.fetchone()
        # Close the connection to free up database system resources.
        conn.close()
        # Return the specific task tuple back to the caller.
        return task

    # Define a static method to delete a task by identifier.
    @staticmethod
    def delete_task(task_id):
        # Open a new connection to the SQLite database file.
        conn = get_connection()
        # Create a database cursor to safely execute SQL queries.
        cursor = conn.cursor()
        # Execute a parameterized delete statement targeting the specific ID.
        cursor.execute(
            "DELETE FROM tasks WHERE id=?",
            # Pass the target ID inside a single-element tuple.
            (task_id,),
        )
        # Commit the transaction to apply the deletion permanently.
        conn.commit()
        # Close the connection to free up database system resources.
        conn.close()
    