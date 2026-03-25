import json
import os
from langchain_core.tools import tool

@tool
def save_research(topic: str, content: str) -> str:
    """Save research findings to a file for later reference.
    
    Use this when you have gathered information that you may need
    later but do not need in your active working memory.
    
    Args:
        topic: Short label for the research (used as filename).
        content: The research findings to save.
    
    Returns:
        Confirmation message with the file path.
    """
    filepath = f"/tmp/agent_research/{topic.replace(' ', '_')}.json"
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        json.dump({"topic": topic, "content": content}, f)
    return f"Saved research on '{topic}' to {filepath}"

@tool
def load_research(topic: str) -> str:
    """Load previously saved research findings.
    
    Args:
        topic: The topic label used when saving.
    
    Returns:
        The saved research content, or an error if not found.
    """
    filepath = f"/tmp/agent_research/{topic.replace(' ', '_')}.json"
    if not os.path.exists(filepath):
        return f"No saved research found for '{topic}'"
    with open(filepath, "r") as f:
        data = json.load(f)
    return data["content"]