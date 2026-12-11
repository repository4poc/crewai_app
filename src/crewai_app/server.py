from datetime import datetime
from fastmcp import FastMCP

mcp = FastMCP("Time Server")

@mcp.tool()
def current_time():
    """Return the current date and time."""
    return datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

if __name__ == "__main__":
    print("Starting MCP server..")
    mcp.run()
