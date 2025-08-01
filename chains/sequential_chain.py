from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
model=ChatOpenAI(model="gpt-4.1")

promp1=PromptTemplate(
    template="Write a detailed villainous story on {person}",
    input_variables=['person']
)

promp2=PromptTemplate(
    template="summarize it into 5 lines from the following text\n{text}",
    input_variables=['text']   
)

parser=StrOutputParser()

chain=promp1|model|parser|promp2|model|parser
result=chain.invoke({'person':'Tony Black'})

print(result)