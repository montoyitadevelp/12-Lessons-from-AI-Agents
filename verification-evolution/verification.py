import subprocess
from langchain_core.tools import tool

@tool
def run_tests(test_command: str = "pytest tests/ -v") -> dict:
    """Run the test suite and return results.
    
    Use this after making code changes to verify they work correctly.
    
    Args:
        test_command: The test command to execute.
    
    Returns:
        Test results including pass/fail counts and error messages.
    """
    result = subprocess.run(
        test_command.split(), capture_output=True, text=True, timeout=120
    )
    passed = result.stdout.count("PASSED")
    failed = result.stdout.count("FAILED")
    return {
        "passed": passed,
        "failed": failed,
        "all_passing": failed == 0,
        "output": result.stdout[-2000:] if failed > 0 else "All tests passed",
        "errors": result.stderr[-1000:] if result.returncode != 0 else None
    }

@tool
def validate_output(expected_schema: dict, actual_output: dict) -> dict:
    """Validate that output matches the expected schema.
    
    Args:
        expected_schema: Dictionary describing expected fields and types.
        actual_output: The output to validate.
    
    Returns:
        Validation result with any errors found.
    """
    errors = []
    for field, expected_type in expected_schema.items():
        if field not in actual_output:
            errors.append(f"Missing field: {field}")
        elif not isinstance(actual_output[field], expected_type):
            errors.append(
                f"Wrong type for {field}: expected {expected_type.__name__}, "
                f"got {type(actual_output[field]).__name__}"
            )
    return {"valid": len(errors) == 0, "errors": errors}