from langchain_core.tools import tool

# Bad: Returns everything, floods the context
@tool
def get_all_employees_bad() -> list:
    """Get all employee records from the database."""
    return database.query("SELECT * FROM employees")  # Could be 10,000 rows

# Good: Filter at the tool level, return only what matters
@tool
def get_employees_over_budget(budget_limit: float) -> list:
    """Get employees whose expenses exceed the given budget limit.
    
    Args:
        budget_limit: The maximum allowed expense amount.
    
    Returns:
        List of employee names and their total expenses that exceed the limit.
    """
    results = database.query(
        "SELECT name, total_expenses FROM employees WHERE total_expenses > ?",
        [budget_limit]
    )
    # Return only the relevant fields, not entire employee records
    return [{"name": r["name"], "over_by": r["total_expenses"] - budget_limit} 
            for r in results]