import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=("You are a helpful assistance.")
    ),
)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    response = chat.send_message(user_input)

    print("\nGemini:", response.text)
