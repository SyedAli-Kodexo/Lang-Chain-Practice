from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
model=ChatOpenAI(model="gpt-4")
prompt=PromptTemplate(
    template="Write a 5 line villanous story on {character}",
    input_variables=['character']
)
parser=StrOutputParser()
chain=prompt|model|parser

result=chain.invoke({'character':'Blake Monroe'})

print(result)

chain.get_graph().print_ascii()