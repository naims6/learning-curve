import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite", api_key=os.getenv("GEMINI_API_KEY")
)


class JokeState(TypedDict):
    topic: str
    joke: str
    explanation: str


def generate_joke(state: JokeState):
    prompt = f"generate a joke on the topic {state['topic']}"
    response = llm.invoke(prompt).content

    return {"joke": response[0]["text"]}


def generate_explanation(state: JokeState):
    prompt = f"write an very short explanation for the joke - {state['joke']} in two line"
    response = llm.invoke(prompt).content

    return {"explanation": response[0]["text"]}


checkpointer = InMemorySaver()

graph = StateGraph(JokeState)

graph.add_node("generate_joke", generate_joke)
graph.add_node("generate_explanation", generate_explanation)

# edges
graph.add_edge(START, "generate_joke")
graph.add_edge("generate_joke", "generate_explanation")
graph.add_edge("generate_explanation", END)

workflow = graph.compile(checkpointer=checkpointer)


config1 = {"configurable": {"thread_id": "1"}}
config2 = {"configurable": {"thread_id": "2"}}
result = workflow.invoke({"topic": "cat"}, config=config2)

# print(result)
print(list(workflow.get_state_history(config2)))
