from langchain_core.output_parsers import StrOutputParser
from models import model
from prompts import tutor_prompt

parser = StrOutputParser()

tutor_chain = tutor_prompt | model | parser
