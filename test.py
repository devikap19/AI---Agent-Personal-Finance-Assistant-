from agents.conversation import conversation_agent
from agents.tracking import tracking_agent
from agents.analysis import analysis_agent
from agents.recommendation import recommendation_agent
from agents.assembler import assembler_agent

transactions_db = []


def run_test(message):
    global transactions_db

    state = {
        "user_message": message,
        "intent": None,
        "extracted_data": None,
        "analysis_result": None,
        "nudge": None,
        "error": None,
        "llm_provider": None
    }

    state = conversation_agent(state)

    if state.get("error"):
        return assembler_agent(state)["final_response"]

    if state["intent"] == "add_expense":
        state = tracking_agent(state)

        if state.get("extracted_data"):
            transactions_db.append(state["extracted_data"])

    elif state["intent"] == "analyze":
        state["transactions"] = transactions_db
        state = analysis_agent(state)

    elif state["intent"] == "advice":
        state = recommendation_agent(state)

    state = assembler_agent(state)

    return state["final_response"]


# 🔥 CLI loop
while True:
    user_input = input("\nEnter message (or type 'exit'): ")

    if user_input.lower() == "exit":
        break

    result = run_test(user_input)
    print("\nResponse:", result)