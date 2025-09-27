import sqlite3

def create_tables():
    conn = sqlite3.connect("transactions.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id TEXT PRIMARY KEY,
        user_id TEXT,
        ts TEXT,
        amount REAL,
        currency TEXT,
        account_ref TEXT,
        channel TEXT,
        raw_msg_id TEXT,
        hash TEXT UNIQUE,
        type TEXT,
        category TEXT,
        confidence REAL,
        meta TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS goal_impacts (
        id TEXT PRIMARY KEY,
        transaction_id TEXT,
        goal_id TEXT,
        impact_score REAL,
        message TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()
