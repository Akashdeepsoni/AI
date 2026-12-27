from fastmcp import Client
import os


async def connect(server):

    auth = (
        os.getenv("APIFY_TOKEN")
        if server.startswith("https://mcp.apify.com")
        else None
    )

    client = Client(
        server,
        auth=auth
    )

    await client.__aenter__()

    print(
        f"Connected to: {server}"
    )

    return client


async def disconnect(client):

    await client.__aexit__(
        None,
        None,
        None
    )


async def discover_tools(client):

    return await client.list_tools()


async def execute_tool(
    client,
    tool_name,
    arguments=None
):

    if arguments is None:
        arguments = {}

    return await client.call_tool(
        tool_name,
        arguments
    )

