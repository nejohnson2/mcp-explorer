"""
A minimal MCP server with one tool.
Run with: python server_basic.py
"""
from mcp.server.fastmcp import FastMCP

# Create the server — the name is used during capability negotiation
mcp = FastMCP("workshop-demo")


# ── TOOLS ──────────────────────────────────────────────────
# Decorated functions become MCP tools automatically.
# - The function name becomes the tool name
# - The docstring becomes the tool description
# - Type hints become the JSON Schema for parameters

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


if __name__ == "__main__":
    # Start the server using stdio transport (reads from stdin, writes to stdout)
    mcp.run(transport="stdio")
