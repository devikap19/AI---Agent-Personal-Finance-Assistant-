def analysis_agent(state):
    transactions = state.get("transactions", [])

    if not transactions:
        return {
            **state,
            "analysis_result": {
                "total_spent": 0,
                "breakdown": {}
            }
        }

    breakdown = {}
    total = 0

    for txn in transactions:
        total += txn["amount"]
        cat = txn["category"]
        breakdown[cat] = breakdown.get(cat, 0) + txn["amount"]

    return {
        **state,
        "analysis_result": {
            "total_spent": total,
            "breakdown": breakdown
        }
    }