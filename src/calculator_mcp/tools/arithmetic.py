from calculator_mcp.services.add_services import add_numbers
from calculator_mcp.services.validation_service import validate_result


def add(numbers: list[int | float]) -> int | float:
    """Add two or more numbers and return the validated result."""
    result = add_numbers(*numbers)
    if not validate_result(result):
        raise ValueError("The addition result is not a valid number.")

    return result