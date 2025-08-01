from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,AIMessage,HumanMessage

load_dotenv()

model=ChatOpenAI(model="gpt-4")
messages=[
    SystemMessage(content="You are helpful assistant"),
    HumanMessage(content="Tell me about CM Punk in one line")
] 

result=model.invoke(messages)
messages.append(AIMessage(content=result.content))
print(messages)