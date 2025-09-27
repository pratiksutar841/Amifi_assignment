'''
from fastapi import FastAPI
import uuid
import sqlite3
from src.parser import parse_message
from src.classifier import classify
from src.goals import compute_goal_impact
from src.models import create_tables

from datetime import datetime

app = FastAPI()
create_tables()

def insert_transaction(data, txn_type, category, confidence, impact):
    conn = sqlite3.connect("transactions.db")
    cur = conn.cursor()

    txn_id = str(uuid.uuid4())
    cur.execute("""
    INSERT OR IGNORE INTO transactions
    (id, user_id, ts, amount, currency, account_ref, channel,
     raw_msg_id, hash, type, category, confidence, meta)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        txn_id, "demo-user", data["ts"], data["amount"], data["currency"],
        "demo-account", data["channel"], data["hash"], data["hash"],
        txn_type, category, confidence, "{}"
    ))

    # Impact table
    impact_id = str(uuid.uuid4())
    cur.execute("""
    INSERT INTO goal_impacts
    (id, transaction_id, goal_id, impact_score, message, created_at)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        impact_id, txn_id, "demo-savings", impact[0], impact[1], datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()

@app.post("/ingest/")
def ingest_message(message: str, channel: str = "sms"):
    data = parse_message(message, channel)
    txn_type, category, confidence = classify(message)
    impact = compute_goal_impact(txn_type)

    insert_transaction(data, txn_type, category, confidence, impact)

    return {"status": "success", "txn_type": txn_type, "impact": impact[1]}

@app.get("/transactions/")
def get_transactions():
    conn = sqlite3.connect("transactions.db")
    cur = conn.cursor()
    rows = cur.execute("SELECT * FROM transactions").fetchall()
    conn.close()
    return {"transactions": rows}
'''


from fastapi import FastAPI
from src.message_parser import parse_message

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Amifi Assignment API 🚀"}

# Parse a single text message
@app.post("/parse/")
def parse_text(message: str):
    return parse_message(message)

# Parse all messages from email_sms.text
@app.get("/parse_all/")
def parse_all():
    results = []
    with open("data/email_sms.text", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                results.append({
                    "raw": line,
                    "parsed": parse_message(line)
                })
    return results
