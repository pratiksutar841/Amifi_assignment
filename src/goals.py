def compute_goal_impact(txn_type: str):
    if txn_type == "credit":
        return 1.0, "Savings increased"
    elif txn_type == "debit":
        return -1.0, "Savings reduced"
    elif txn_type == "bill":
        return -0.5, "Bill due soon"
    else:
        return 0.0, "No major impact"
