from langchain.text_splitter import RecursiveCharacterTextSplitter,Language


split=RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=250,
    chunk_overlap=0
)

text="""
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader

# Load environment variables
load_dotenv()

# Optional: set USER_AGENT manually if not in .env
os.environ["USER_AGENT"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"

# Load from web
url = "https://en.wikipedia.org/wiki/SMS_Hindenburg"
loader = WebBaseLoader(url)
doc = loader.load()

print(f"Loaded {len(doc)} document(s).")
print(doc[0].page_content[:500])  # Print first 500 characters

"""


result=split.split_text(text)
print(result)

print(len(result))
