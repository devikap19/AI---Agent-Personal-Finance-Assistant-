from utils.llm import call_llm

def goal_agent(state):
    """Simulates financial decisions and affordability questions."""
    user_msg = state.get('user_message')
    user_data = state.get('user_data') # Balance, income, avg_spend
    
    prompt = f"""
    User wants to know: {user_msg}
    Current Financial Context:
    - Balance: Rs. {user_data['balance']}
    - Avg Monthly Savings: Rs. {user_data['avg_savings']}
    
    Calculate if they can afford it now. If not, calculate how many months of 
    savings are needed. provide a brief, actionable explanation.
    Return JSON: {{ "canAfford": bool, "monthsNeeded": int, "monthlySavingsRequired": float, "summary": str }}
    """
    
    response = call_llm(prompt)
    # response['response'] contains the JSON string from Gemini/Groq
    return {
        **state,
        "goal_result": response['response'],
        "llm_provider": response['provider']
    }