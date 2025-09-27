import re
from datetime import datetime

def parse_message(message: str) -> dict:
    """
    Very simple rule-based parser for bank SMS/email.
    You can expand this later with AI/ML/NLP.
    """
    result = {
        "transaction_type": None,
        "amount": None,
        "date": None,
        "merchant": None,
        "account": None,
        "balance": None,
    }

    # Detect debit/credit
    if "debited" in message.lower():
        result["transaction_type"] = "debit"
    elif "credited" in message.lower():
        result["transaction_type"] = "credit"

    # Extract amount
    amt_match = re.search(r"INR\s?([\d,]+)", message)
    if amt_match:
        result["amount"] = int(amt_match.group(1).replace(",", ""))

    # Extract account number (last 4 digits)
    acc_match = re.search(r"account\s+(\w+)", message, re.IGNORECASE)
    if acc_match:
        result["account"] = acc_match.group(1)

    # Extract balance
    bal_match = re.search(r"Avl bal[:\s]+INR\s?([\d,]+)", message, re.IGNORECASE)
    if bal_match:
        result["balance"] = int(bal_match.group(1).replace(",", ""))

    # Extract date (very basic)
    date_match = re.search(r"on\s+(\d{1,2}-[A-Za-z]{3})", message)
    if date_match:
        try:
            parsed_date = datetime.strptime(date_match.group(1) + "-2025", "%d-%b-%Y")
            result["date"] = parsed_date.strftime("%Y-%m-%d")
        except:
            pass

    # Extract merchant
    merchant_match = re.search(r"at\s+([A-Za-z0-9 ]+)", message)
    if merchant_match:
        result["merchant"] = merchant_match.group(1).strip()

    return result
