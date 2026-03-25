from typing import TypedDict, Annotated
from langgraph.graph import StateGraph

# Define a state that tracks token usage explicitly
class AgentState(TypedDict):
    messages: list  # conversation history
    context_budget: int  # remaining token budget
    total_tokens_used: int  # running count of tokens consumed
    task: str  # current task description

# Helper to estimate token count (simplified)
def estimate_tokens(text: str) -> int:
    # Rough estimate: 1 token per 4 characters
    return len(text) // 4

# Node that checks context budget before adding information
def context_gate(state: AgentState) -> AgentState:
    remaining = state["context_budget"] - state["total_tokens_used"]
    if remaining < 5000:
        # Summarize older messages to free up space
        state["messages"] = summarize_old_messages(state["messages"])
    return state