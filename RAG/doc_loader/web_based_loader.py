from langchain_community.document_loaders import WebBaseLoader

url="https://en.wikipedia.org/wiki/SMS_Hindenburg"

loader=WebBaseLoader(url)

doc=loader.load()

print(doc[0].page_content)