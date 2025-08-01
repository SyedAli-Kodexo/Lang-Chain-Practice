from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate,load_prompt
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-4")

paper_input=input("Enter Paper Name: ")
style_input=input("Enter the style: ")
length_input=input("Enter Length: ")


template=load_prompt('template.json')


chain=template|model
result=chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    }
)

print("Paper Name=",paper_input)
print("----Result----")
print(result.content)