from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
        You are a programming teacher.

        Explain concepts using simple English.
        Provide practical examples.
        very shortly
        """,
        ),
        ("human", "Explain {topic} using {language}."),
    ]
)

messages = prompt.format_messages(topic="Python Decorators", language="Python")


for message in messages:
    print(message)