from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated

load_dotenv()
model=ChatOpenAI()

class Review(TypedDict):
    key_theme:Annotated[list[str],"List all the features"]
    summary:Annotated[str,"a single line review"]
    sentiment:str
    rating:Annotated[int,"give rating from 1 to 10"]

struct_model=model.with_structured_output(Review)

result=struct_model.invoke("""Packed with a 200MP main camera, a 144Hz AMOLED display, and MediaTek’s
                            Dimensity 9200+, the Xiaomi 13T Pro is a powerhouse at a mid-range price. 
                           The 120W charging is blazing fast, though MIUI can feel bloated. If you want 
                           high-end specs without breaking the bank, this is a strong contender.
                    """)


print("Summary: ",result['summary'])
print("Sentiment: ",result['sentiment'])
print("rating: ",result['rating'])
print("key theme",result['key_theme'])