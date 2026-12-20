"""Deterministic custom tools used by the educational examples."""

from typing import Literal

from langchain.tools import tool
from pydantic import BaseModel, Field


class ArithmeticInput(BaseModel):
    """Validated input for arithmetic operations."""

    left: float = Field(description="The first number.")
    right: float = Field(description="The second number.")


@tool
def add_numbers(left: float, right: float) -> str:
    """Add two numbers. Use this tool for addition questions."""
    if not isinstance(left, (int, float)) or not isinstance(right, (int, float)):
        raise ValueError("Both values must be numbers.")
    return f"{left + right:g}"


@tool
def multiply_numbers(left: float, right: float) -> str:
    """Multiply two numbers. Use this tool for multiplication questions."""
    if not isinstance(left, (int, float)) or not isinstance(right, (int, float)):
        raise ValueError("Both values must be numbers.")
    return f"{left * right:g}"


@tool
def get_weather(city: str) -> str:
    """Get a deterministic weather example for a named city.

    Use this tool for learning questions about weather. It is mock data, not
    live weather.
    """
    city = city.strip()
    if not city:
        raise ValueError("city cannot be empty.")
    return f"The mock weather in {city} is sunny and 28 degrees Celsius."


EMPLOYEES: dict[str, dict[str, object]] = {
    "alice": {"employee_id": "E001", "department": "Engineering", "leave": 12},
    "bob": {"employee_id": "E002", "department": "Finance", "leave": 8},
    "charlie": {"employee_id": "E003", "department": "People", "leave": 15},
}


class EmployeeInput(BaseModel):
    """Validated employee lookup input."""

    name: str = Field(min_length=1, description="The employee's first name.")


@tool(args_schema=EmployeeInput)
def get_employee_info(name: str) -> str:
    """Get an employee's ID and department from the mock directory."""
    record = EMPLOYEES.get(name.strip().lower())
    if record is None:
        return f"No employee named {name!r} was found."
    return f"{name.title()} ({record['employee_id']}) works in {record['department']}."


@tool(args_schema=EmployeeInput)
def get_leave_balance(name: str) -> str:
    """Get an employee's remaining leave balance from the mock directory."""
    record = EMPLOYEES.get(name.strip().lower())
    if record is None:
        return f"No leave balance was found for {name!r}."
    return f"{name.title()} has {record['leave']} leave days remaining."


class DepartmentInput(BaseModel):
    """Validated department lookup input."""

    department: Literal["engineering", "finance", "people"]


@tool(args_schema=DepartmentInput)
def get_department_info(department: str) -> str:
    """Get a short description of a known department."""
    descriptions = {
        "engineering": "Engineering builds and operates software products.",
        "finance": "Finance manages budgets, planning, and accounting.",
        "people": "People supports hiring, benefits, and employee experience.",
    }
    return descriptions[department.lower()]
