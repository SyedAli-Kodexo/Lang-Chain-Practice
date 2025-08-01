from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity as cs
import numpy as np

load_dotenv()

emb=OpenAIEmbeddings(model="text-embedding-3-large")
doc=[
    "Who is the President of USA",
    "Who is the President of Pakistan",
    "Who is the President of KSA",
    "Who is the President of Iran"
]

query="tell me about Iran"
doc_emb=emb.embed_documents(doc)
quer=emb.embed_query(query)

cos=cs([quer],doc_emb)[0]
index,sort=sorted(list(enumerate(cos)),key=lambda x:x[1])[-1]

print(query)
print(doc[index])

print("cosine sim is ",sort)