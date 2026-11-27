import asyncio

import pytest

from calculator_mcp.server import mcp
from calculator_mcp.tools.arithmetic import add


def test_adds_two_or_more_numbers() -> None:
    assert add([2, 3]) == 5
    assert add([1, 2.5, 3]) == 6.5


def test_add_requires_at_least_two_numbers() -> None:
    with pytest.raises(ValueError, match="At least two numbers"):
        add([1])


def test_add_rejects_non_numeric_values() -> None:
    with pytest.raises(ValueError, match="All inputs must be numbers"):
        add([1, True])


def test_add_is_registered_as_an_mcp_tool() -> None:
    tools = asyncio.run(mcp.list_tools())

    assert any(tool.name == "add" for tool in tools)
