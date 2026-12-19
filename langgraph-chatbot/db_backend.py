import os
import sqlite3
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

load_dotenv()
conn = sqlite3.connect(database="chatbot.db", check_same_thread=False)


class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite", api_key=os.getenv("GEMINI_API_KEY")
)


def chat_node(state: ChatState):
    # take user query from state
    messages = state["messages"]

    # send to llm
    response = llm.invoke(messages)

    # reponse store state
    return {"messages": [response]}


checkpointer = SqliteSaver(conn=conn)

graph = StateGraph(ChatState)

# add nodes
graph.add_node("chat_node", chat_node)

# add edegs
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

initial_state = {"messages": [HumanMessage(content="Hi, I am Tawhid.")]}

chatbot = graph.compile(checkpointer=checkpointer)


def retrive_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint.config["configurable"]["thread_id"])

    print(list(all_threads))
    return list(all_threads)

# v1
# for message_chunk, metadata in chatbot.stream(
#     initial_state,
#     config={"configurable": {"thread_id": "thread-2"}},
#     stream_mode="messages",
# ):
#     # print({"message_chunk": message_chunk, "metadata": metadata})
#     if message_chunk.content:
#         print(message_chunk.content[0]["text"], end="", flush=True)

# v2

# for chunk in chatbot.stream(
#     initial_state,
#     config={"configurable": {"thread_id": "thread-1"}},
#     stream_mode="messages",
#     version="v2",
# ):
#     # print({"Chunkkk": chunk})
#     # print("\n\n")
#     if chunk["type"] == "messages":
#         message_chunk, metadata = chunk["data"]
#         if message_chunk.content:
#             print(message_chunk.content[0]["text"], end="|", flush=True)


# result = chatbot.invoke(initial_state)["messages"][-1].content

# print(result[0]["text"])

# thread_id = '1'

# while True:
#     user_message = input("Type  here: ")

#     print("User", user_message)

#     if user_message.strip().lower() in ["exit", "quit", "bye"]:
#         break

#     config = {'configurable': {'thread_id': thread_id}}
#     response = chatbot.invoke({"messages": [HumanMessage(content=user_message)]}, config=config)

#     print("AI : ", response["messages"][-1].content[0]['text'])
