from mcp.server.fastmcp import FastMCP

from calculator_mcp.tools.arithmetic import add


def register_tools(mcp: FastMCP) -> None:
    """Register all calculator tools."""
    mcp.tool()(add)
