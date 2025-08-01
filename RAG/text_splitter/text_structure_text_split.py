from langchain_community.document_loaders import TextLoader,PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

pdfloader=PyPDFLoader(file_path='py_pdf_test.pdf')
txtloader=TextLoader(file_path='doc_loader_testing.txt')

txtdoc=txtloader.load()
pdfdoc=pdfloader.load()

split=RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=0
)

txtresult=split.split_text(txtdoc[0].page_content)
print(txtresult)

print(len(txtresult))
print("---------------------------------------------------------------------------------------------------------")
pdfresult=split.split_documents(pdfdoc)
print(pdfresult)

print(len(pdfresult))
