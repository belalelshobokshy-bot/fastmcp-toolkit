import math


def validate_numbers(*numbers: int | float) -> None:
    if len(numbers) < 2:
        raise ValueError("At least two numbers are required.")

    for n in numbers:
        if isinstance(n, bool) or not isinstance(n, (int, float)):
            raise ValueError("All inputs must be numbers.")

        if isinstance(n, float) and not math.isfinite(n):
            raise ValueError("Numbers must be finite.")


def validate_result(result: object) -> bool:
    """Return whether a result is a finite integer or floating-point number."""
    if isinstance(result, bool) or not isinstance(result, (int, float)):
        return False

    return not isinstance(result, float) or math.isfinite(result)
