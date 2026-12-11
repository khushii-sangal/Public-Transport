import os
import sqlite3
from contextlib import contextmanager

DB_TYPE = os.getenv("DB_TYPE", "sqlite").lower()


SQLITE_PATH = os.getenv("SQLITE_PATH", "transport.db")

@contextmanager
def get_db():
    if DB_TYPE == "mysql":
        import mysql.connector
        conn = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            port=int(os.getenv("MYSQL_PORT", "3306")),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", ""),
            database=os.getenv("MYSQL_DATABASE", "transport_db"),
        )
        try:
            yield conn
        finally:
            conn.close()
        return

    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                line_id TEXT,
                stop_id TEXT,
                stop_position REAL,
                trip_direction TEXT,
                vehicle_seats REAL,
                trip_departure_hour REAL,
                trip_arrival_hour REAL,
                arrival_hour REAL,
                departure_hour REAL,
                year INTEGER,
                month INTEGER,
                day_of_month INTEGER,
                week_of_year INTEGER,
                day_of_week TEXT,
                is_weekend TEXT,
                is_peak_hour TEXT,
                predicted_passengers REAL,
                predicted_load_factor REAL,
                crowd_level TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
