from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    """
   You are a {role}.

    Explain {topic} for a {level} student.

    Use {language} for code examples.

    very shortly
    """
)

formated_prompt = prompt.format(
    topic="Redis Cache", role="programing teacher", level="begginer", language="python"
)

print(formated_prompt)
