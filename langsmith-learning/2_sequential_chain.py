import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

os.environ["LANGSMITH_PROJECT"] = "Sequential LLM"

prompt1 = PromptTemplate(
    template="Generate a detailed but small report on {topic}", input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Generate a 2 pointer summary from the following text \n {text}",
    input_variables=["text"],
)

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite", api_key=os.environ["GEMINI_API_KEY"]
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

config = {
    "run_name": "Sequential Chain",
    "customss": "cutom config test",
    "tags": ["llm app", "report generation", "summarization"],
    "metadata": {"model1": "gemini-3.5-flash-lite", "model1_temp": 0.1},
}

result = chain.invoke({"topic": "Unemployment in BD"}, config=config)

print(result)
