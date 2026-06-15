"""
backend/db.py
-------------
SQLite database operations for the Plant Disease Detection app.

Schema:
  predictions(
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    filename    TEXT NOT NULL,
    predicted_class TEXT NOT NULL,
    display_name    TEXT NOT NULL,
    plant_name      TEXT,
    confidence      REAL NOT NULL,
    is_healthy      INTEGER,        -- 0 or 1
    severity        TEXT,
    timestamp   DATETIME DEFAULT CURRENT_TIMESTAMP
  )

Functions:
  init_db()          - Create tables if they don't exist
  save_prediction()  - Insert a new prediction record
  get_recent()       - Fetch last N predictions
  get_stats()        - Aggregate stats for dashboard
"""

import sqlite3
import os
from datetime import datetime

# Path to the SQLite database file
DB_DIR = os.path.join(os.path.dirname(__file__), '..', 'database')
DB_PATH = os.path.join(DB_DIR, 'plant_disease.db')


def get_connection():
    """Return a new SQLite connection with row_factory for dict-like rows."""
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    Initialize the database.
    Creates the predictions table if it does not already exist.
    Called once at application startup.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            filename        TEXT    NOT NULL,
            predicted_class TEXT    NOT NULL,
            display_name    TEXT    NOT NULL,
            plant_name      TEXT,
            confidence      REAL    NOT NULL,
            is_healthy      INTEGER DEFAULT 0,
            severity        TEXT    DEFAULT 'Unknown',
            timestamp       DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()
    print("[DB] Database initialized at:", DB_PATH)


def save_prediction(filename: str, predicted_class: str, display_name: str,
                    plant_name: str, confidence: float,
                    is_healthy: bool, severity: str) -> int:
    """
    Insert a new prediction record into the database.

    Returns:
        int: The row ID of the inserted record.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO predictions
            (filename, predicted_class, display_name, plant_name, confidence, is_healthy, severity)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        filename,
        predicted_class,
        display_name,
        plant_name,
        round(confidence, 2),
        1 if is_healthy else 0,
        severity,
    ))
    conn.commit()
    row_id = cursor.lastrowid
    conn.close()
    return row_id


def get_recent(limit: int = 10) -> list:
    """
    Fetch the most recent `limit` predictions, newest first.

    Returns:
        list[dict]: List of prediction records as dictionaries.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, filename, display_name, plant_name, confidence, is_healthy, severity, timestamp
        FROM predictions
        ORDER BY timestamp DESC
        LIMIT ?
    """, (limit,))
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


def get_stats() -> dict:
    """
    Aggregate statistics for the dashboard.

    Returns:
        dict with keys:
          - total_predictions (int)
          - healthy_count (int)
          - diseased_count (int)
          - disease_frequency (list of {disease, count})
          - recent (list of recent predictions)
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Total count
    cursor.execute("SELECT COUNT(*) as cnt FROM predictions")
    total = cursor.fetchone()['cnt']

    # Healthy vs diseased
    cursor.execute("SELECT COUNT(*) as cnt FROM predictions WHERE is_healthy = 1")
    healthy_count = cursor.fetchone()['cnt']
    diseased_count = total - healthy_count

    # Disease frequency (top 10 diseases, excluding healthy)
    cursor.execute("""
        SELECT display_name as disease, COUNT(*) as count
        FROM predictions
        WHERE is_healthy = 0
        GROUP BY display_name
        ORDER BY count DESC
        LIMIT 10
    """)
    disease_frequency = [dict(row) for row in cursor.fetchall()]

    # Plant distribution
    cursor.execute("""
        SELECT plant_name, COUNT(*) as count
        FROM predictions
        GROUP BY plant_name
        ORDER BY count DESC
        LIMIT 8
    """)
    plant_distribution = [dict(row) for row in cursor.fetchall()]

    # Recent predictions
    cursor.execute("""
        SELECT id, filename, display_name, plant_name, confidence, is_healthy, severity, timestamp
        FROM predictions
        ORDER BY timestamp DESC
        LIMIT 6
    """)
    recent = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return {
        "total_predictions": total,
        "healthy_count": healthy_count,
        "diseased_count": diseased_count,
        "disease_frequency": disease_frequency,
        "plant_distribution": plant_distribution,
        "recent": recent,
    }
