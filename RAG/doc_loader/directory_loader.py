from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader,TextLoader


loader=DirectoryLoader(
    path="dir_test",
    glob="*.txt",
    loader_cls=TextLoader
)

doc=loader.load()

print(len(doc))
