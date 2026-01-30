import sqlite3

DB_NAME = "database.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            description TEXT,
            analysis TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_memory(name, description, analysis):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO memory (name, description, analysis) VALUES (?, ?, ?)",
        (name, description, analysis)
    )
    conn.commit()
    conn.close()

def fetch_past_insights(name):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "SELECT analysis FROM memory WHERE name = ? ORDER BY id DESC LIMIT 3",
        (name,)
    )
    rows = cur.fetchall()
    conn.close()
    return [row[0] for row in rows]
