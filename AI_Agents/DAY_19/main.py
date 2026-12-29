from model import model
from prompt import prompt
from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()
chain = (prompt | model | parser)

response = chain.invoke(
    {
        "question": "What is an autonomous AI agent?"
    }
)

print(response) 