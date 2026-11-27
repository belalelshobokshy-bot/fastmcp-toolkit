def validate_numbers(*numbers: int | float) -> None:
    if len(numbers) < 2:
        raise ValueError("At least two numbers are required.")

    if any(isinstance(n, bool) or not isinstance(n, (int, float)) for n in numbers):
        raise ValueError("All inputs must be numbers.")
    
def add_numbers(*numbers: int | float) -> int | float:
    """Return the sum of two or more numbers."""
    validate_numbers(*numbers)

    return sum(numbers)