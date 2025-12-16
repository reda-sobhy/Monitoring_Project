"""
Database Management Functions
"""

import sqlite3
from datetime import datetime
from config.settings import DB_NAME

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS system_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            mode TEXT,
            data TEXT
        )
    """)
    conn.commit()
    conn.close()

def store_in_db(mode, data):
    """Store monitoring data in database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO system_history (timestamp, mode, data) VALUES (?, ?, ?)",
                   (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), mode, str(data)))
    conn.commit()
    conn.close()

def fetch_history(limit=20):
    """Fetch monitoring history from database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, mode, data FROM system_history ORDER BY id DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows