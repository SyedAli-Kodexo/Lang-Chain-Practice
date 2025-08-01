from langchain_community.document_loaders import CSVLoader

loader=CSVLoader(file_path='csv_loader_test.csv')

doc=loader.load()

print(doc[0].page_content)