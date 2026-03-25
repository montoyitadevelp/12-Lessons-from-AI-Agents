from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# Each sub-agent gets its own state and its own LLM calls
# In production, these would be separate compiled graphs
class ResearchState(TypedDict):
    query: str
    findings: str

class CodeReviewState(TypedDict):
    code: str
    review_notes: str

class SupervisorState(TypedDict):
    task: str
    research_result: str
    review_result: str
    final_answer: str

# Sub-agent 1: Research specialist
# In production, this would be a compiled StateGraph
# with its own LLM calls and message history
def research_agent(state: ResearchState) -> ResearchState:
    """Searches documents and returns a summary."""
    findings = search_and_summarize(state["query"])
    return {"query": state["query"], "findings": findings}

# Sub-agent 2: Code review specialist
def code_review_agent(state: CodeReviewState) -> CodeReviewState:
    """Reviews code and returns notes."""
    notes = review_code(state["code"])
    return {"code": state["code"], "review_notes": notes}

# Supervisor: delegates and synthesizes
# Only receives final summaries, not raw intermediate data
def supervisor(state: SupervisorState) -> SupervisorState:
    """Routes tasks to specialists."""
    research = research_agent({"query": state["task"]})
    review = code_review_agent({"code": extract_code(state["task"])})
    return {
        **state,
        "research_result": research["findings"],
        "review_result": review["review_notes"],
    }

# Build the supervisor graph
graph = StateGraph(SupervisorState)
graph.add_node("supervisor", supervisor)
graph.add_node("synthesize", synthesize_final_answer)
graph.add_edge(START, "supervisor")
graph.add_edge("supervisor", "synthesize")
graph.add_edge("synthesize", END)
app = graph.compile()