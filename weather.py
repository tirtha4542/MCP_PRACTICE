from mcp.server.fastmcp import FastMCP
mcp = FastMCP("Weather")
@mcp.tool()
def get_weather(city: str) -> str:
    # This is a placeholder implementation. In a real implementation, you would call a weather API.
    return f"The weather in {city} is sunny with a high of 25°C and a low of 15°C."

if __name__ == "__main__":
    mcp.run(transport = "streamable-http")