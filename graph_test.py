from graph.finance_graph import app

# temporary memory (like your earlier list)
transactions_db = []

while True:
    msg = input("\nEnter message (or exit): ")

    if msg.lower() == "exit":
        break

    state = {
        "user_message": msg,
        "intent": None,
        "extracted_data": None,
        "analysis_result": None,
        "nudge": None,
        "transactions": transactions_db,
        "error": None,
        "llm_provider": None,
        "final_response": None
    }

    result = app.invoke(state)

    # 🔥 Save transaction if exists
    if result.get("extracted_data"):
        transactions_db.append(result["extracted_data"])

    print("\nResponse:", result["final_response"])