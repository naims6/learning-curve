import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

conversation_history = []


def chat(user_message: str):

    conversation_history.append(
        types.Content(role="user", parts=[types.Part.from_text(text=user_message)])
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=conversation_history,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful assistant for everyone",
                max_output_tokens=150,
            ),
        )

        answer = response.text
    except Exception as e:  # noqa: BLE001
        print("Error", e)
        
    if answer:
        conversation_history.append(
            types.Content(role="assistant", parts=[types.Part.from_text(text=answer)])
        )

    return answer


while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    answer = chat(user_input)

    print("\nGemini:", answer)
