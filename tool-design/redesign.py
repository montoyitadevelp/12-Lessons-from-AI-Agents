from langchain_core.tools import tool
from pydantic import BaseModel, Field

# Version 1 (failed): Too many responsibilities
@tool
def process_task_v1(task: str, clarifying_question: str = None) -> str:
    """Process a task. Optionally ask a clarifying question first."""
    pass

# Version 2 (failed): Relied on output format parsing
@tool
def process_task_v2(task: str) -> str:
    """Process a task. If unclear, return: QUESTION: [your question]"""
    pass

# Version 3 (works): Dedicated tool with clear purpose
class ClarificationInput(BaseModel):
    question: str = Field(description="The question to ask the user")
    options: list[str] = Field(
        description="2-4 possible answers to choose from",
        min_length=2, max_length=4
    )

@tool(args_schema=ClarificationInput)
def ask_user_clarification(question: str, options: list[str]) -> str:
    """Ask the user a clarifying question before proceeding.
    
    Use this when the task is ambiguous and you need user input
    to choose the right approach. This pauses execution until
    the user responds.
    """
    response = display_question_modal(question, options)
    return response