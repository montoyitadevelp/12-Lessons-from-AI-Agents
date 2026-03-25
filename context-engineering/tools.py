from langchain_core.tools import tool

# Instead of loading 50 tool definitions at once,
# give the agent a search tool to discover tools on demand
@tool
def search_available_tools(query: str) -> list:
    """Search for available tools by description.
    
    Use this when you need a capability not in your current tool set.
    Describe what you need and this tool returns matching options.
    
    Args:
        query: Description of the capability you need
    
    Returns:
        List of matching tool names and their descriptions.
    """
    all_tools = tool_registry.get_all()
    matches = []
    for t in all_tools:
        if is_relevant(t.description, query):
            matches.append({"name": t.name, "description": t.description})
    return matches[:5]  # Return top 5 matches only