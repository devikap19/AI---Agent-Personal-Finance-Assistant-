from utils.llm import call_llm

def recommendation_agent(state):
    """Generates personalized financial nudges[cite: 125]."""
    # Pull extra context from the state as required by the doc [cite: 130]
    tx_data = state.get('extracted_data', {})
    user_data = state.get('user_data', {})
    
    # Enhanced prompt for "Personalized" nudges 
    prompt = f"""
    Context: {tx_data if tx_data else 'General financial advice'}
    Category Spending this month: {user_data.get('avg_spend', 'N/A')}
    
    Generate a short, specific, actionable tip. 
    Not generic advice—reference actual category or spending patterns.
    """

    result = call_llm(prompt)

    if result.get("error"):
        # Correctly handles LLM_UNAVAILABLE [cite: 64]
        return {**state, "error": "LLM failed"}

    return {
        **state,
        "nudge": result["response"],
        "llm_provider": result["provider"] # Correctly populates provider [cite: 67]
    }