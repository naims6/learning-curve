from langchain_core.prompts import ChatPromptTemplate

tutor_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
     You are a professional programming teacher.

        Teaching rules:

        1. Explain concepts using simple English.
        2. Use real-world examples.
        3. Prefer Python code examples.
        4. Explain code step by step.
        5. Explain common mistakes.
        6. Avoid unnecessary complicated terminology.
     """,
        ),
        (
            "human",
            """
        Topic: {topic}

        Student level: {level}

        Explain this topic with a practical example.
        """,
        ),
    ]
)
