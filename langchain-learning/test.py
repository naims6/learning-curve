import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY"),
)

response = model.invoke("Tell me about Naim Sorker youtuber with two lines")

print("\nRESPONSE Content")
print(response.content[0]["text"])
# print(response)
print("\nRESPONSE TYPE")
print(type(response))
print("\nRESPONSE USAGE METADATA")
print(response.usage_metadata)
print("\nRESPONSE RESPONSE METADATA")
print(response.response_metadata)
