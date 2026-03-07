import sqlite3
import os
from typing import List, Optional
from contextlib import contextmanager

DATABASE_NAME = os.getenv("DATABASE_NAME", "tasks.db")


@contextmanager
def get_db_connection():
    """Context manager para conexão com o banco de dados"""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    """Inicializa o banco de dados"""
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done BOOLEAN NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
