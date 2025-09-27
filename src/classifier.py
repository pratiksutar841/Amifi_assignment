def classify(message: str):
    msg = message.lower()

    if "credited" in msg or "interest" in msg:
        return "credit", "income", 0.9
    elif "spent" in msg or "paid" in msg:
        return "debit", "expense", 0.9
    elif "reminder" in msg or "due" in msg:
        return "bill", "bill", 0.8
    else:
        return "other", "misc", 0.5
