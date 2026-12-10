import asyncio

from mcp_client import *

async def main():
    client = await connect()
    tools = await discover_tools(client)
    print("Available tools:")
    for tool in tools:
        print(tool.name + ": " + tool.description)
        
    result = await execute_tool(client, "roll_dice")
    print("Result of roll_dice: " + str(result.data))
    
    await disconnect(client)
    
asyncio.run(main())
        
        