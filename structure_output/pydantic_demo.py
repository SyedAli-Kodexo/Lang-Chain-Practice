from pydantic import BaseModel,Field
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import Optional

load_dotenv()
class Review(BaseModel):
    sentiment:str
    rating:int=Field(description="from 1 to 10")
    summary:str=Field(description="It has to one line")
    key_theme:list=Field(description="list all the features")
    pros:Optional[list]=Field(default=None,description="List all of them")
    cons:Optional[list]=Field(default=None,description="List all of them if available")


model=ChatOpenAI(model="gpt-4")

structure_model=model.with_structured_output(Review)
result=structure_model.invoke("""Packed with a 200MP main camera, a 144Hz AMOLED display, and MediaTek’s
                            Dimensity 9200+, the Xiaomi 13T Pro is a powerhouse at a mid-range price. 
                           The 120W charging is blazing fast, though MIUI can feel bloated. If you want 
                           high-end specs without breaking the bank, this is a strong contender.
                    """)
print(result)

struc_dict=dict(result)

print("Summary: ",struc_dict['summary'])
print("Sentiment: ",struc_dict['sentiment'])
print("rating: ",struc_dict['rating'])
print("key theme",struc_dict['key_theme'])