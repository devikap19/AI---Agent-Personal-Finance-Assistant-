"""
INTEGRATION SNIPPET FOR pages/4_Chat.py
Person 3 owns this section inside Chat.py.

This is the code that runs AFTER graph.invoke() returns.
It saves the transaction to MongoDB and updates the user's balance.

─────────────────────────────────────────────────────────────────────
WHERE THIS GOES IN Chat.py:

    result = graph.invoke({ ...state... })
    response = result["final_response"]

    # ← Person 3's integration code goes here (paste the function below)

    # Then Person 4 renders the response in the UI
─────────────────────────────────────────────────────────────────────
"""

from datetime import datetime
from bson import ObjectId
from utils.db import get_db


def save_transaction_from_response(response: dict, user_id: str) -> dict:
    """
    If the agent response contains a tracked transaction, save it to MongoDB
    and update the user's balance.

    Args:
        response:  the final_response dict from graph.invoke()
        user_id:   str user id from session state

    Returns:
        The same response dict (unmodified — just reads from it)
    """
    if not response.get("success"):
        return response

    transaction_data = response.get("data", {}).get("transaction")

    if not transaction_data:
        # No transaction in this response (analysis, goal, advice flows)
        return response

    try:
        db = get_db()

        # Build the transaction document
        txn_doc = {
            "user_id":         user_id,
            "amount":          float(transaction_data.get("amount", 0)),
            "category":        transaction_data.get("category", "other"),
            "merchant":        transaction_data.get("merchant", "unknown"),
            "date":            _parse_date(transaction_data.get("date")),
            "input_method":    transaction_data.get("input_method", "manual"),
            "is_suspicious":   False,    # fraud check runs during analysis, not tracking
            "is_subscription": False,
            "note":            transaction_data.get("note", ""),
        }

        # Insert transaction
        result = db.transactions.insert_one(txn_doc)
        txn_id = str(result.inserted_id)

        # Update user balance (subtract the amount)
        amount = txn_doc["amount"]
        db.users.update_one(
            {"_id": ObjectId(user_id)},
            {"$inc": {"balance": -amount}}
        )

        # Update session state balance immediately so UI reflects change
        # (Person 4 reads st.session_state["balance"] in the dashboard)
        import streamlit as st
        st.session_state["balance"] = st.session_state.get("balance", 0) - amount

        print(f"[DB] Saved transaction {txn_id}: ₹{amount} at {txn_doc['merchant']}")

    except Exception as e:
        print(f"[DB] Failed to save transaction: {e}")
        # Don't raise — transaction save failure shouldn't crash the chat

    return response


def _parse_date(date_value) -> datetime:
    """
    Parse a date value from agent output into a datetime object.
    Handles: datetime, "YYYY-MM-DD" string, None (defaults to now).
    """
    if isinstance(date_value, datetime):
        return date_value

    if isinstance(date_value, str):
        try:
            return datetime.strptime(date_value, "%Y-%m-%d")
        except ValueError:
            pass
        try:
            return datetime.strptime(date_value[:10], "%Y-%m-%d")
        except ValueError:
            pass

    return datetime.utcnow()


# ─────────────────────────────────────────────────────────────────────────────
# FULL Chat.py USAGE EXAMPLE
# This is how Person 3's code plugs into Person 4's Chat.py
# ─────────────────────────────────────────────────────────────────────────────
"""
# In pages/4_Chat.py — after graph.invoke():

from graph.finance_graph import graph
from graph.state import initial_state
from chat_integration import save_transaction_from_response

# ... (Person 4's chat UI setup above)

if prompt := st.chat_input("Try: I spent Rs.500 on Zomato"):

    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.spinner("Thinking..."):
        # Run the agent graph
        result = graph.invoke({
            **initial_state,
            "user_message": prompt,
            "user_id":      st.session_state["user_id"],
            "user_data": {
                "balance":            st.session_state.get("balance", 0),
                "income":             st.session_state.get("income", 0),
                "avg_monthly_spend":  st.session_state.get("avg_monthly_spend", 5000),
            }
        })

        response = result["final_response"]

        # ← Person 3's integration: save to DB if it's a transaction
        response = save_transaction_from_response(response, st.session_state["user_id"])

    # Person 4's UI rendering continues below...
    with st.chat_message("assistant"):
        st.write(response["message"])

        if response.get("data", {}).get("transaction"):
            txn = response["data"]["transaction"]
            st.success(f"✅ Recorded: ₹{txn['amount']:,.0f} on {txn['category']} at {txn['merchant']}")

        if response.get("data", {}).get("nudge"):
            st.info(f"💡 {response['data']['nudge']}")

        st.caption(f"Answered by {response.get('provider', 'AI')}")
"""
