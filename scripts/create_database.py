import sqlite3
from pathlib import Path


def create_database():
    database_path = Path("database/tree_of_life.db")
    schema_path = Path("schema/schema.sql")
    
    with sqlite3.connect(database_path) as conn: 
        cursor = conn.cursor()
        with open(schema_path, "r", encoding="utf-8") as file:
            sql_script = file.read()
            cursor.executescript(sql_script)
            
    print("Database created successfully!")


if __name__ == "__main__":
    create_database()