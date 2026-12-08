import os
import sqlite3
from contextlib import contextmanager
from collections.abc import Iterator

@contextmanager
def connection() -> Iterator[sqlite3.Connection]:
    db = sqlite3.connect(os.getenv('DB_PATH', 'data.sqlite3'))
    try:
        with db:
            yield db
    finally:
        db.close()

def init_db() -> None:
    with connection() as db:
        db.execute('CREATE TABLE IF NOT EXISTS documents (id TEXT PRIMARY KEY, filename TEXT, strategy TEXT, chunks INTEGER, created_at TEXT DEFAULT CURRENT_TIMESTAMP)')
        db.execute('CREATE TABLE IF NOT EXISTS bookings (id TEXT PRIMARY KEY, session_id TEXT, name TEXT, email TEXT, date TEXT, time TEXT, UNIQUE(date,time))')
