from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Calculate Server")


@mcp.tool()
def calculate(expression: str) -> str:
    """Solves any math expression like 2+2 or 5*10"""
    result = eval(expression)
    return str(result)

if __name__ == "__main__":
    mcp.run()