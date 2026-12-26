"""Small local tools: current time and compound-interest calculation."""

from datetime import datetime
from math import isfinite


def get_current_time() -> str:
    """Return the current local time in HH:MM:SS format."""
    return datetime.now().astimezone().strftime("%H:%M:%S %Z")


def compound_interest(principal: float, annual_rate: float, years: int) -> float:
    """Return the balance for annual compounding."""
    if isinstance(principal, bool) or not isinstance(principal, (int, float)):
        raise TypeError("principal must be a number")
    if principal < 0:
        raise ValueError("principal must not be negative")
    if not isfinite(principal):
        raise ValueError("principal must be finite")
    if isinstance(annual_rate, bool) or not isinstance(annual_rate, (int, float)):
        raise TypeError("annual_rate must be a number")
    if annual_rate < 0:
        raise ValueError("annual_rate must not be negative")
    if not isfinite(annual_rate):
        raise ValueError("annual_rate must be finite")
    if isinstance(years, bool) or not isinstance(years, int):
        raise TypeError("years must be an integer")
    if years < 0:
        raise ValueError("years must not be negative")
    return principal * (1 + annual_rate) ** years


TOOLS = {
    "get_current_time": {
        "description": "Return the current local time.",
        "parameters": {},
        "function": get_current_time,
    },
    "compound_interest": {
        "description": "Calculate annual compound interest.",
        "parameters": {
            "principal": "number",
            "annual_rate": "decimal fraction",
            "years": "integer",
        },
        "function": compound_interest,
    },
}


if __name__ == "__main__":
    for name, definition in TOOLS.items():
        print(f"{name}: {definition['description']}")
        print(f"  Parameters: {definition['parameters']}")

    time_result = TOOLS["get_current_time"]["function"]()
    balance = TOOLS["compound_interest"]["function"](
        principal=100,
        annual_rate=0.07,
        years=12,
    )
    print(f"\nCurrent time: {time_result}")
    print(f"$100 at 7% for 12 years: ${balance:.2f}")
