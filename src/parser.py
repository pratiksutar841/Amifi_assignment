import re
from datetime import datetime
import hashlib

def parse_message(message: str, channel="sms"):
    # Unique hash for idempotency
    msg_hash = hashlib.sha256(message.encode()).hexdigest()

    # Extract amount
    amount_match = re.search(r"INR\s?([\d,]+\.?\d*)", message)
    amount = float(amount_match.group(1).replace(",", "")) if amount_match else 0.0

    # Extract timestamp (fallback = now)
    ts_match = re.search(r"(\d{2}-\d{2}-\d{4} \d{2}:\d{2})", message)
    ts = datetime.now().isoformat()
    if ts_match:
        ts = datetime.strptime(ts_match.group(1), "%d-%m-%Y %H:%M").isoformat()

    return {
        "hash": msg_hash,
        "amount": amount,
        "currency": "INR",
        "ts": ts,
        "channel": channel,
        "raw": message
    }
