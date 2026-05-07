def assembler_agent(state):
    """The final node before the graph ends[cite: 139]."""
    
    # Handle Errors first [cite: 64]
    if state.get("error"):
        return {
            **state,
            "final_response": {
                "success": False,
                "message": state["error"],
                "data": {},
                "provider": state.get("llm_provider")
            }
        }

    # Tracking Result [cite: 97]
    if state.get("extracted_data"):
        return {
            **state,
            "final_response": {
                "success": True,
                "message": state.get("nudge", "Expense recorded!"), # Include nudge here [cite: 135]
                "data": state["extracted_data"],
                "provider": state.get("llm_provider")
            }
        }

    # Analysis Result [cite: 109]
    if state.get("analysis_result"):
        return {
            **state,
            "final_response": {
                "success": True,
                "message": "Analysis complete.",
                "data": state["analysis_result"],
                "provider": state.get("llm_provider")
            }
        }
        
    # NEW: Goal/Affordability Result [cite: 123]
    if state.get("goal_result"):
        return {
            **state,
            "final_response": {
                "success": True,
                "message": "Simulation ready.",
                "data": state["goal_result"],
                "provider": state.get("llm_provider")
            }
        }

    # Recommendation/Advice Only [cite: 162]
    if state.get("nudge"):
        return {
            **state,
            "final_response": {
                "success": True,
                "message": state["nudge"],
                "data": {},
                "provider": state.get("llm_provider")
            }
        }

    return {
        **state,
        "final_response": {
            "success": False,
            "message": "Something went wrong",
            "data": {},
            "provider": state.get("llm_provider")
        }
    }