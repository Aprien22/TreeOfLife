from pathlib import Path
import sqlite3


class Database:

    def __init__(self, db_path: str | Path):
        self._db_path: Path = Path(db_path)
        self._connection: sqlite3.Connection | None = None

    def connect(self) -> sqlite3.Connection:
        """Establishes a connection to the SQLite database."""
        if self._connection is None:
            connection = sqlite3.connect(self._db_path)

            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA foreign_keys = ON;")
            
            self._connection = connection
        return self._connection

    def close(self) -> None:
        """Closes the database connection if it exists."""
        if self._connection is not None:
            self._connection.close()
            self._connection = None
