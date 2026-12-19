from openai import OpenAI
from dotenv import load_dotenv
import os

from planner import choose_tool

from tools import (get_current_time, roll_dice, generate_password)

load_dotenv()

client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("Welcome to the AI Planner!")
print("="*40)
while True:
    user_input=input("\n You : ")
    
    if user_input.lower() in ["exit","quit"]:
        print("Exiting the AI Planner. Goodbye!")
        break
    tool=choose_tool(user_input)
    if tool=="get_current_time":
        result=get_current_time()
    elif tool=="roll_dice":
        result=roll_dice()
    elif tool=="generate_password":s
        result=generate_password()
    else:
        result=None
    

    prompt=f"""
    The user asked: {user_input}
     The tool returned: {result}
     Answer the user naturally. Do not add anything from your side in the answer. 
     If the tool returned None, answer the user naturally without using any tool.
     """

    response=client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role":"user",
            "content":prompt
        }
    ]  )

    print(f"\n AI : {response.choices[0].message.content.strip()}")
        