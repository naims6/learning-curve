import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# for checking available models name
# for m in client.models.list():
#     print(m.name)


response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Tell me about Naim Sorker shortly with 2 line",
    config=types.GenerateContentConfig(
        system_instruction="You are a helpful assistant for everyone",
        max_output_tokens=100,
    ),
)

print("\n========== RESPONSE ==========")

print("Response ID:", response.response_id)
print("Model:", response.model_version)

print("\n========== GENERATED TEXT ==========")

print(response.text)

print("\n========== CANDIDATES ==========")

if response.candidates:
    for index, candidate in enumerate(response.candidates):
        print(f"\nCandidate {index + 1}")
        print("Finish reason:", candidate.finish_reason)
        print("Safety ratings:", candidate.safety_ratings)
else:
    print("No candidates returned.")

print("\n========== TOKEN USAGE ==========")

usage = response.usage_metadata

if usage:
    print("Input:", usage.prompt_token_count)
    print("Output:", usage.candidates_token_count)
    print("Total:", usage.total_token_count)
else:
    print("Usage metadata unavailable.")
