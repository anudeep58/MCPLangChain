from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """sum of two numbers"""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """product of two numbers"""
    return a * b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """difference of two numbers"""
    return a - b

@mcp.tool()
def divide(a: int, b: int) -> int:
    """quotient of two numbers"""
    return a / b

if __name__ == "__main__":
    mcp.run(transport="stdio")