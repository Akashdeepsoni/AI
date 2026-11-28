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


while True:
    user_input = input("\nYou : ")

    if user_input.lower()=="quit":
        print("Exiting the AI Assistant. Goodbye!")
        break

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
             "role": "user",
             "content": user_input
             }
        ]
    )
    print("\n AI : ", response.choices[0].message.content)
