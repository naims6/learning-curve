import uuid

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from lgraph_backend import chatbot


# ********************************* UTILITY FN ****************
def extract_text_chunks(stream):
    for message_chunk, _metadata in stream:
        content = getattr(message_chunk, "content", None)

        if isinstance(content, str):
            if content:
                yield content
        elif isinstance(content, list):
            for block in content:
                if isinstance(block, str):
                    if block:
                        yield block
                elif isinstance(block, dict) and block.get("type") == "text":
                    text = block.get("text")
                    if text:
                        yield text


def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id


def reset_chat():
    thread_id = generate_thread_id()
    st.session_state["thread_id"] = thread_id
    add_thread(st.session_state["thread_id"])
    st.session_state["message_history"] = []


def add_thread(thread_id):
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)


def load_conversation(thread_id):
    state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}})

    if not state or "messages" not in state.values:
        return []

    return state.values["messages"]


# *****************************************************

# ************************************* Session Setup **********************
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = []

add_thread(st.session_state["thread_id"])

# *****************************************************

user_input = st.chat_input("Type Here")

# ********************************* SIDEBAR UI **************************
st.sidebar.title("LangGraph Chatbot")
if st.sidebar.button("New Chat"):
    reset_chat()

st.sidebar.header("Conversation")

for thread_id in st.session_state["chat_threads"][::-1]:
    if st.sidebar.button(thread_id):
        st.session_state["thread_id"] = thread_id
        messages = load_conversation(thread_id)
        temp_messages = []

        for message in messages:
            if isinstance(message, HumanMessage):
                role = "user"
                content = message.content
            elif isinstance(message, AIMessage):
                role = "assistant"
                content = message.content[0]["text"]
            temp_messages.append({"role": role, "content": content})

        st.session_state["message_history"] = temp_messages


# *****************************************************


for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.text(message["content"])

CONFIG = {"configurable": {"thread_id": st.session_state["thread_id"]}}

if user_input:
    st.session_state["message_history"].append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.text(user_input)

    # ai message
    with st.chat_message("assistant"):
        ai_message = st.write_stream(
            extract_text_chunks(
                chatbot.stream(
                    {"messages": [HumanMessage(content=user_input)]},
                    config=CONFIG,
                    stream_mode="messages",
                )
            )
        )
    print(ai_message)

    st.session_state["message_history"].append(
        {"role": "assistant", "content": ai_message}
    )
