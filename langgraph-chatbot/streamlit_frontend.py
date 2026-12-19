import streamlit as st
from langchain_core.messages import HumanMessage
from lgraph_backend import chatbot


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


user_input = st.chat_input("Type Here")

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []


for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.text(message["content"])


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
                    config={"configurable": {"thread_id": "4"}},
                    stream_mode="messages",
                )
            )
        )

    st.session_state["message_history"].append(
        {"role": "assistant", "content": ai_message}
    )
