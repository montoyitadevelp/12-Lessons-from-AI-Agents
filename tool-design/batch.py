from langchain_core.tools import tool

# Traditional approach: agent calls this tool 20 times
@tool
def check_single_employee_expenses(employee_id: str) -> dict:
    """Check expenses for a single employee."""
    return database.query(
        "SELECT * FROM expenses WHERE employee_id = ?", [employee_id]
    )

# Better approach: agent calls this once with batch logic
@tool  
def check_budget_compliance(employee_ids: list[str], budget_limit: float) -> list:
    """Check which employees exceeded their expense budget.
    
    Processes all employees in a single call and returns only
    those who exceeded the limit, saving multiple round-trips.
    
    Args:
        employee_ids: List of employee IDs to check.
        budget_limit: Maximum allowed expense amount.
    
    Returns:
        List of employees who exceeded the budget with details.
    """
    results = []
    for emp_id in employee_ids:
        total = database.query(
            "SELECT SUM(amount) as total FROM expenses WHERE employee_id = ?",
            [emp_id]
        )[0]["total"]
        if total > budget_limit:
            results.append({
                "employee_id": emp_id,
                "total_expenses": total,
                "over_by": total - budget_limit
            })
    return results