from typing import TypedDict, Optional, Dict

class AgentState(TypedDict):
    user_message: str
    intent: Optional[str]

    extracted_data: Optional[Dict]
    analysis_result: Optional[Dict]
    nudge: Optional[str]

    transactions: Optional[list]

    error: Optional[str]
    llm_provider: Optional[str]

    final_response: Optional[Dict]