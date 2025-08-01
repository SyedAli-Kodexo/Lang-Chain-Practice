from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage,AIMessage,SystemMessage
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model="gpt-4")
chat_hitory=[SystemMessage(content="You are helpful assistant")]


while(True):
    user_input=input("You: ")
    chat_hitory.append(HumanMessage(content=user_input))
    if user_input=="exit":
        break

    result=model.invoke(chat_hitory)
    chat_hitory.append(AIMessage(content=result.content))
    print("AI: ",result.content)

print(chat_hitory)