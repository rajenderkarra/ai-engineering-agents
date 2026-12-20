"""Tests for custom LangChain tools."""

import pytest
from pydantic import ValidationError

from tools.custom_tools import (
    add_numbers,
    get_department_info,
    get_employee_info,
    get_leave_balance,
    get_weather,
    multiply_numbers,
)


def test_add_numbers() -> None:
    assert add_numbers.invoke({"left": 2, "right": 3}) == "5"


def test_multiply_numbers() -> None:
    assert multiply_numbers.invoke({"left": 4, "right": 5}) == "20"


def test_weather_rejects_empty_city() -> None:
    with pytest.raises(ValueError):
        get_weather.invoke({"city": ""})


def test_employee_and_leave_lookup() -> None:
    assert "E001" in get_employee_info.invoke({"name": "Alice"})
    assert "8 leave days" in get_leave_balance.invoke({"name": "Bob"})
    assert "No employee" in get_employee_info.invoke({"name": "Nobody"})


def test_department_lookup() -> None:
    assert "Engineering" in get_department_info.invoke({"department": "engineering"})


def test_employee_schema_rejects_missing_name() -> None:
    with pytest.raises(ValidationError):
        get_employee_info.invoke({})
