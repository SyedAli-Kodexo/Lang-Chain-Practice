from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
model=ChatOpenAI(model="gpt-4")

template1=PromptTemplate(
    template="Write a detail prompt on {topic}",
    input_variables=['topic']
)

template2=PromptTemplate(
    template="Write a 5 line sumarry on this {text}",
    input_variables=['text']
)
parser=StrOutputParser()

chain=template1|model|parser|template2|model|parser

result=chain.invoke({'topic':'black hole'})

print(result)