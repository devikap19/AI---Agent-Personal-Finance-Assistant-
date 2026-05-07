from utils.llm import call_llm
import json
import re
from datetime import datetime

VALID_CATEGORIES = ["food", "transport", "entertainment", "bills", "other"]

def tracking_agent(state):
    message = state["user_message"]
    today = datetime.today().strftime("%Y-%m-%d")

    prompt = f"""
Extract expense details.

Return ONLY valid JSON. No explanation.

Format:
{{
  "amount": number,
  "category": "food|transport|entertainment|bills|other",
  "merchant": "string",
  "date": "YYYY-MM-DD"
}}

Today is: {today}

Message: {message}
"""

    result = call_llm(prompt)

    if result.get("error"):
        return {**state, "error": "LLM failed"}

    text = result["response"]

    # Clean markdown
    text = text.replace("```json", "").replace("```", "").strip()

    # Extract JSON
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if not match:
        return {**state, "error": "Invalid extraction"}

    try:
        data = json.loads(match.group())
    except:
        return {**state, "error": "Invalid extraction"}

    # Validation
    if not data.get("amount"):
        return {**state, "error": "Amount missing"}

    if data.get("category") not in VALID_CATEGORIES:
        data["category"] = "other"

    return {
        **state,
        "extracted_data": data,
        "llm_provider": result["provider"]
    }