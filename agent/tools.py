"""Tools available to the Kaji Agent."""

import datetime
import math

from langchain_core.tools import tool


@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression. Supports basic arithmetic and common math functions.

    Args:
        expression: A mathematical expression to evaluate, e.g. '2 + 2', 'sqrt(16)', 'sin(3.14)'
    """
    allowed_names = {
        "abs": abs,
        "round": round,
        "min": min,
        "max": max,
        "sum": sum,
        "pow": pow,
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log,
        "log10": math.log10,
        "pi": math.pi,
        "e": math.e,
        "ceil": math.ceil,
        "floor": math.floor,
    }
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)  # noqa: S307
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"


@tool
def get_current_time() -> str:
    """Get the current date and time."""
    now = datetime.datetime.now(tz=datetime.timezone.utc)
    return now.strftime("%Y-%m-%d %H:%M:%S UTC")


@tool
def get_date_info(date_str: str) -> str:
    """Get information about a specific date (day of week, days from today, etc.).

    Args:
        date_str: A date string in YYYY-MM-DD format
    """
    try:
        target = datetime.datetime.strptime(date_str, "%Y-%m-%d").replace(
            tzinfo=datetime.timezone.utc
        )
        now = datetime.datetime.now(tz=datetime.timezone.utc)
        delta = (target.date() - now.date()).days

        day_name = target.strftime("%A")
        if delta == 0:
            relative = "today"
        elif delta == 1:
            relative = "tomorrow"
        elif delta == -1:
            relative = "yesterday"
        elif delta > 0:
            relative = f"{delta} days from now"
        else:
            relative = f"{abs(delta)} days ago"

        return f"{date_str} is a {day_name}, {relative}"
    except ValueError:
        return "Invalid date format. Please use YYYY-MM-DD."


ALL_TOOLS = [calculator, get_current_time, get_date_info]
