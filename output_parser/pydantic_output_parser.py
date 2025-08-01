from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel,Field
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
model=ChatOpenAI(model="gpt-4")

class Person(BaseModel):
    name:str=Field(description="Name of a person")
    age:int=Field(ge=19,description="age of a person")
    city:str=Field(description="name of a city where the person lives in")
    country:str=Field(description="name of a country where city is located")
    background:str=Field(description="Give 3 line background story of a person")

parser=PydanticOutputParser(pydantic_object=Person)
template=PromptTemplate(
    template="Generate me age name and city of a fictional {place} \n {format_instructions}",
    input_variables=['place'],
    partial_variables={'format_instructions':parser.get_format_instructions()}
    )

"""

prompt=template.invoke({'place':'Mexico'})
result=model.invoke(prompt)
final=parser.parse(result.content)
print(final)
"""
chain=template|model|parser
result=chain.invoke({'place':'Mars'})

print(result)