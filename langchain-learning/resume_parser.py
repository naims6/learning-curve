import os

from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field


def extract_text(content: str | list) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "\n".join(parts)
    return str(content)


class ResumeAnalysis(BaseModel):
    candidate_name: str = Field(description="Candidate's Name")
    skills: list[str] = Field(description="Technical Skills")
    experience_level: str = Field(description="Begginer, Intermidiate or Advanced")
    recommendation: str = Field(
        description="Short recommendation what to learn next and where should need improve"
    )
    recomendate_skills: list[str] = Field(description="Recomend 3 skills")


load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY"),
)

parser = PydanticOutputParser(pydantic_object=ResumeAnalysis)

prompt_template = PromptTemplate.from_template(
    """
    Analyze this candidate.

    Candidate information:
    {candidate}

    {format_instructions}
    """,
)

prompt = prompt_template.format(
    candidate="""
    Name: Naim
    Skills: Python, Next.js, NestJS, PostgreSQL
    Experience: Backend Development
    """,
    format_instructions=parser.get_format_instructions(),
)



response = model.invoke(prompt)
raw_text = extract_text(response.content)
result = parser.parse(raw_text)

print(result)
print("\n------")
print(result.skills)



# langchain built in parser
structured_model = model.with_structured_output(ResumeAnalysis)

result = structured_model.invoke(
    """
    Analyze this candidate.

    Candidate information:
    Name: Naim
    Skills: Python, Next.js, NestJS, PostgreSQL
    Experience: Backend Development
    """
)

print("Structured Model langchain")

print(result)
print(result.skills)