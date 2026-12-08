import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY"),
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an experienced programming teacher."),
        ("human", "Explain {topic} using a practical Python example. in two lines"),
    ]
)

parser = StrOutputParser()


chain = prompt | model | parser

for chunk in chain.stream({"topic": "Redis Caching"}):
    print(chunk, end="", flush=True)
