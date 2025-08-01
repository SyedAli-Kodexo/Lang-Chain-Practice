from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
model=ChatOpenAI(model="gpt-4")
loader=TextLoader('doc_loader_testing.txt')
doc=loader.load()

prompt=PromptTemplate(
    template="write a 2 line summary on the following lines \n {lines}",
    input_variables={'lines'}
)

print("-------------------DOC LOADING-------------------")
print(doc)
print("--------------------DOC ENDED--------------------")
parser=StrOutputParser()
chain=prompt|model|parser

result=chain.invoke({'lines':doc[0].page_content})
print("-------------------Result-------------------")
print(result)
print("-------------------Result-------------------")
print(doc[0].page_content)