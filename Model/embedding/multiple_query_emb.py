
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
emb=OpenAIEmbeddings(model="text-embedding-3-large",dimensions=10)
doc=[
    "Who is the President of USA",
    "Who is the President of Pakistan",
    "Who is the President of KSA",
    "Who is the President of Iran"
]

result=emb.embed_documents(doc)
print(str(result))