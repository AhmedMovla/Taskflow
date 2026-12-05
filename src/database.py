
import sqlite3
from pathlib import Path
from contextlib import closing


class Database:
    def __init__(self, db_path="data/taskflow.db"):
        self._db_path = Path(db_path)
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def initialize(self):
        with closing(sqlite3.connect(self._db_path)) as connection:
            with connection:
                connection.execute("""
                    CREATE TABLE IF NOT EXISTS tasks (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL
                            CHECK(length(trim(title)) > 0),
                        description TEXT,
                        assignee TEXT,
                        priority TEXT NOT NULL DEFAULT 'Medium'
                            CHECK(priority IN ('Low', 'Medium', 'High')),
                        status TEXT NOT NULL DEFAULT 'Open'
                            CHECK(status IN ('Open', 'In Progress', 'Completed')),
                        created_at TEXT NOT NULL
                    );
                """)

    def execute(self, query, params=()):
        with closing(sqlite3.connect(self._db_path)) as connection:
            with connection:
                cursor = connection.cursor()
                cursor.execute(query, params)
                return cursor.lastrowid

    def fetch_all(self, query, params=()):
        with closing(sqlite3.connect(self._db_path)) as connection:
            cursor = connection.cursor()
            cursor.execute(query, params)
            return cursor.fetchall()

    def fetch_one(self, query, params=()):
        with closing(sqlite3.connect(self._db_path)) as connection:
            cursor = connection.cursor()
            cursor.execute(query, params)
            return cursor.fetchone()


if __name__ == "__main__":
    Database()
