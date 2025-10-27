"""Helper functions."""

import re
from typing import Any

def format_currency(amount: float, currency: str = "USD") -> str:
    """Format currency amount."""
    if currency == "USD":
        return f"${amount:.2f}"
    else:
        return f"{amount:.2f} {currency}"

def validate_email(email: str) -> bool:
    """Validate email address."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def safe_divide(numerator: float, denominator: float) -> float:
    """Safely divide two numbers, return 0 if denominator is 0."""
    if denominator == 0:
        return 0.0
    return numerator / denominator