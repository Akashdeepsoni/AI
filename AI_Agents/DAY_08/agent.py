import asyncio
from openai import OpenAI
from dotenv import load_dotenv
import os

from mcp_client import *

#Load configuration from .env file
load_dotenv()

#Create client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"))

def build_tool_descriptions(user_request, tools):
    descriptions =""
    for tool in tools:
        descriptions += f"{tool.name}: {tool.description}-----------\n"
    return descriptions


# Step 3: Planner. Take user input. Create tool description. Create prompt combining tool description and user input.
# Send prompt to LLM. Receive plan from LLM.
def planner(user_request, tools):
    # Get all tool descriptions and build prompt for LLM
    tool_descriptions = build_tool_descriptions(user_request, tools)
    
    #Create prompt for LLM with user request and tool descriptions. Ask LLM to select the most appropriate tool for the user request.
    prompt = f""" You are an AI planner
        Available tools:{tool_descriptions}
        Instructions:
        1. Selct the most appropriate tool for the user request.
        2. Return the name of the selected tool only.
        3. Do not return any other text or explanation.
        User request: {user_request}"""
        
    #Model call to get the selected tool name from LLM    
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[{"role": "user", "content": prompt}]
    )
    
    #Return the tool name selected by the LLM
    return response.choices[0].message.content.strip()
        
def generate_response(user_request, tool_result):
    prompt = f"""
    The user asked : {user_request}
    The tool returned the following result: {tool_result}
    Respond directly to the user in a natural & conversational manner.
    Use the tool result as a factual source.
    Transform the tool result into a natural human friendly response.
    Do not copy raw tool result.
    Do not add infomation that is not present in the tool result.
    Do not mention tools, internal processing, or any other internal details.
    Keep the response concise and to the point.
    """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

    
async def main():
    #Step 1: Connect to MCP server
    client = await connect()
    
    #Step 2: Discover available tools
    tools = await discover_tools(client)
    
    print("Available tools:")
    print("----------------")
    for tool in tools:
        print(tool.name)

    user_request=input("User : ")
    tool_name=planner(user_request, tools)
    print(f"Planned selected the tool: {tool_name}")
    
    #Step 5 : Execute the selected tool
    tool_result= await execute_tool(client, tool_name)
    
    #Step 6: Generate a natural language response
    final_answer=generate_response(user_request, tool_result)
    print(f"Final Answer: {final_answer}")

    await disconnect(client)

if __name__ == "__main__":
    asyncio.run(main())
    
  
    
     