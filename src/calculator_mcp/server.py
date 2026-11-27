import mcp.server.fastmcp

from calculator_mcp.tools.arithmetic import add

mcp = mcp.server.fastmcp.FastMCP("calculator-mcp")
mcp.tool()(add)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()