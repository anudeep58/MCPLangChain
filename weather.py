from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")


@mcp.tool()
async def get_weather(location: str) -> str:
    """get the weather of a location"""
    return "The weather of california is sunny"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")