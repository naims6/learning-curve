import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash-lite"

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction="You are helpful assistance.",
    ),
)


def stream_chat(message: str):
    chunks = []

    start_time = time.perf_counter()

    first_output_time = None

    status = "streaming"

    try:
        stream = chat.send_message_stream(message)

        for chunk in stream:
            if not chunk.text:
                continue

            now = time.perf_counter()

            if first_output_time is None:
                first_output_time = now

                ttft = first_output_time - start_time

                print(f"\n[TTFT: {ttft:.3f}s]\n")

            chunks.append(chunk.text)
            print(chunk.text, end="", flush=True)
        status = "completed"

        total_latency = time.perf_counter() - start_time
        complete_text = "".join(chunks)
        print("\n\n========== METRICS ==========")

        print("Status:", status)

        print(
            "TTFT:",
            round(first_output_time - start_time, 3)
            if first_output_time
            else "No output",
        )

        print("Total latency:", round(total_latency, 3))

        print("Chunks:", len(chunks))

        print("Characters:", len(complete_text))

        print("=============================")

        return complete_text, status
    except KeyboardInterrupt:
        status = "cancelled"
        print("\n\nGeneration interrupted.")
    except Exception as e:
        status = "failed"
        print(f"\n\nAPI error: {e}")


def main():

    print("Gemini Streaming Chatbot")
    print("Type 'exit' to quit.")
    print("Press Ctrl+C to interrupt generation.")

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() == "exit":
                break

            if not user_input:
                continue

            print("\nGemini: ", end="", flush=True)

            stream_chat(user_input)

        except KeyboardInterrupt:
            print("\nApplication closed.")
            break

    client.close()


if __name__ == "__main__":
    main()
