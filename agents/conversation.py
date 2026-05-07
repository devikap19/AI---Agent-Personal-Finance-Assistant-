from utils.llm import call_llm
import json
import re

def conversation_agent(state):
    message = state["user_message"]

    prompt = f"""
Classify the user message into ONE intent:
add_expense, analyze, goal, advice

Return ONLY JSON:
{{ "intent": "..." }}

Message: {message}
"""

    result = call_llm(prompt)

    if result.get("error"):
        return {**state, "error": "LLM failed"}

    text = result["response"]

    # Clean + extract JSON
    text = text.replace("```json", "").replace("```", "").strip()
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if not match:
        return {**state, "error": "Invalid intent"}

    try:
        intent = json.loads(match.group())["intent"]
    except:
        return {**state, "error": "Invalid intent JSON"}

    return {
        **state,
        "intent": intent,
        "llm_provider": result["provider"]
    }