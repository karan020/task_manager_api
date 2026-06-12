# Import the built-in SQLite database library.
import sqlite3

# Define a global constant for the database filename.
DB_NAME = "tasks.db"


# Define a function to establish a database connection.
def get_connection():
    # Connect to the SQLite database file and return the connection object.
    return sqlite3.connect(DB_NAME)


# Define a function to create the tasks table.
def create_table():
    # Call get_connection to open a link to the database.
    conn = get_connection()

    # Create a cursor object to execute SQL commands.
    cursor = conn.cursor()

    # Run the SQL command to create the table if it does not exist.
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """
    )

    # Save all changes made during this transaction permanently.
    conn.commit()

    # Close the database connection to free up system resources.
    conn.close()
