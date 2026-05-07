from langgraph.graph import StateGraph, END

from agents.conversation import conversation_agent
from agents.tracking import tracking_agent
from agents.analysis import analysis_agent
from agents.recommendation import recommendation_agent
from agents.assembler import assembler_agent

from graph.state import AgentState


# -----------------------
# ROUTER FUNCTION
# -----------------------
def intent_router(state: AgentState):
    if state.get("error"):
        return "assembler"

    intent = state.get("intent")

    if intent == "add_expense":
        return "tracking"
    elif intent == "analyze":
        return "analysis"
    elif intent == "advice":
        return "recommendation"
    else:
        return "assembler"


# -----------------------
# GRAPH DEFINITION
# -----------------------
builder = StateGraph(AgentState)

# Nodes
builder.add_node("conversation", conversation_agent)
builder.add_node("tracking", tracking_agent)
builder.add_node("analysis", analysis_agent)
builder.add_node("recommendation", recommendation_agent)
builder.add_node("assembler", assembler_agent)

# Entry point
builder.set_entry_point("conversation")

# Routing
builder.add_conditional_edges(
    "conversation",
    intent_router,
    {
        "tracking": "tracking",
        "analysis": "analysis",
        "recommendation": "recommendation",
        "assembler": "assembler",
    }
)

# After tracking → recommendation
builder.add_edge("tracking", "recommendation")

# After recommendation → assembler
builder.add_edge("recommendation", "assembler")

# Terminal nodes
builder.add_edge("analysis", "assembler")
builder.add_edge("assembler", END)

# Compile
app = builder.compile()