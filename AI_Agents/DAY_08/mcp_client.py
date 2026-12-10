from pathlib import Path

from fastmcp import Client

SERVER_PATH = Path(__file__).parent / "server.py"


async def connect():
    """Connect to MCP server"""
    client = Client(SERVER_PATH)
    await client.__aenter__()
    print("Connected to MCP server")
    return client


async def disconnect(client):
    """Disconnect from MCP server"""
    await client.__aexit__(None, None, None)
    print("Disconnected from MCP server")


async def discover_tools(client):
    """Discover available tools on the MCP server"""
    return await client.list_tools()


async def execute_tool(client, tool_name, arguments=None):
    """Execute a tool on the MCP server"""
    return await client.call_tool(tool_name, arguments or {})
