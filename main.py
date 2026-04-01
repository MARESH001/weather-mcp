from mcp.server.fastmcp import FastMCP
from tools.weather import get_weather

mcp = FastMCP("wheather")


@mcp.tool()
def weather(location: str) -> str:
    """Fetches weather related information from the provided location.

    Args:
        location: the city or location name (eg: "new york", "london")
    """
    return get_weather(location)


if __name__ == "__main__":
    mcp.run()
