from langchain_community.document_loaders import TextLoader,PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter

loader=PyPDFLoader(file_path='py_pdf_test.pdf')

doc=loader.load()
splitter=CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=" "
)

result=splitter.split_documents(doc)
print(result)