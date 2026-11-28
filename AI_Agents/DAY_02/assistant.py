from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration from .env file
load_dotenv()

# Create a client that communicates with the OpenAI API
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("      Ny AI Assistant")
print("="*40)

messages = []

while True:
    user_input = input("\nYou : ")

    #save user input to messages
    messages.append({"role": "user", "content": user_input})

    if user_input.lower()=="quit":
        print("Exiting the AI Assistant. Goodbye!")
        break

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )
    ai_repl = response.choices[0].message.content
    print("\n AI : ", ai_repl)

    messages.append({"role": "assistant", "content": ai_repl})

    print("\n================= CONVERSATION HISTORY   ========================")
    for message in messages:
        print(f"{message['role'].title()} : {message['content']}")
    print("===================================================================")