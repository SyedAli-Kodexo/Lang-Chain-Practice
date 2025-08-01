from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
prompt=PromptTemplate(
    template="Summarize this text into 2 lines\n{text}",
    input_variables={'text'}
)
loader=PyPDFLoader('py_pdf_test.pdf')
doc=loader.load()
model=ChatOpenAI(model='gpt-4')
parser=StrOutputParser()
chain=prompt|model|parser

result=chain.invoke({'text':doc[0].page_content})

print(result)