"""MCP integration seam; install the official `mcp` package to expose tools."""

from normativa_rag.api import assistant


def create_server() -> object:
    """Create an MCP server when the SDK is installed."""
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError as exc:
        raise RuntimeError("Install the official mcp package to run the MCP server") from exc
    server = FastMCP("normativa-rag")
    server.tool()(assistant.tools.sql_query)
    server.tool()(assistant.tools.search_regulation)
    server.tool()(assistant.tools.get_article)
    server.tool()(assistant.tools.reserve)
    return server
