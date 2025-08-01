from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence

load_dotenv()
model=ChatOpenAI(model="gpt-4")
joke_prompt= PromptTemplate(
    template="write a joke about {topic}",
    input_variables={'topic'}
)
explain_prompt=PromptTemplate(
    template="explain the joke for the following text \n {text}",
    input_variables={'text'}
)
parser=StrOutputParser()

chain=RunnableSequence(joke_prompt,model,parser,explain_prompt,model,parser)

result=chain.invoke({'topic':'horror'})

print(result)