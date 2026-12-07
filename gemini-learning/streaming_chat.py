import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def send_message(user_message: str):
    try:
        streaming_response = client.models.generate_content_stream(
            model="gemini-3.5-flash-lite", contents=user_message
        )

        for chunk in streaming_response:
            if chunk.text:
                print(chunk.text, end="", flush=True)

    except KeyboardInterrupt:
        print("\n\nGeneration interrupted by user.")

    except Exception as e:
        print("\nStreaming failed:", e.message)


while True:
    user_input = input("\nYou:")

    if user_input.lower() == "exit":
        break

    send_message(user_message=user_input)
