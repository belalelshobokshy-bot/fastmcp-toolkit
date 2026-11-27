class CalculatorError(Exception):
    """Base exception for calculator errors."""


class ValidationError(CalculatorError):
    """Raised when input validation fails."""


class CalculationError(CalculatorError):
    """Raised when a calculation fails."""
