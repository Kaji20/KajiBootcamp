"""Tests for the Kaji Agent."""

import datetime

from agent.tools import calculator, get_current_time, get_date_info


class TestCalculatorTool:
    def test_basic_arithmetic(self):
        assert calculator.invoke({"expression": "2 + 2"}) == "4"

    def test_multiplication(self):
        assert calculator.invoke({"expression": "7 * 6"}) == "42"

    def test_sqrt(self):
        assert calculator.invoke({"expression": "sqrt(16)"}) == "4.0"

    def test_invalid_expression(self):
        result = calculator.invoke({"expression": "invalid"})
        assert "Error" in result


class TestGetCurrentTime:
    def test_returns_utc_time(self):
        result = get_current_time.invoke({})
        assert "UTC" in result

    def test_format(self):
        result = get_current_time.invoke({})
        # Should be parseable as a datetime
        time_str = result.replace(" UTC", "")
        parsed = datetime.datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
        assert parsed is not None


class TestGetDateInfo:
    def test_known_date(self):
        result = get_date_info.invoke({"date_str": "2024-01-01"})
        assert "Monday" in result

    def test_invalid_date(self):
        result = get_date_info.invoke({"date_str": "not-a-date"})
        assert "Invalid" in result

    def test_today(self):
        today = datetime.datetime.now(tz=datetime.timezone.utc).strftime("%Y-%m-%d")
        result = get_date_info.invoke({"date_str": today})
        assert "today" in result
