from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

emb=OpenAIEmbeddings(model="text-embedding-3-large",dimensions=10)
query="Who is President of Pakistan"

result=emb.embed_query(query)

print(str(result))