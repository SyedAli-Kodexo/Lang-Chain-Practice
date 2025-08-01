from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel,RunnableBranch,RunnableLambda
from pydantic import BaseModel,Field
from typing import Literal

load_dotenv()
model=ChatOpenAI(model='gpt-4')
class Feedback(BaseModel):
    sentiment:Literal['positive','negative']=Field(description="Give me the sentiment of the feedback")
str_parser=StrOutputParser()
parser=PydanticOutputParser(pydantic_object=Feedback)
prompt=PromptTemplate(
    template="Classify the senstimentof the following feedback text into negative and postive\n {feedback} \n {format_instruction}",
    input_variables={'feedback'},
    partial_variables={'format_instruction':parser.get_format_instructions()}
)
classifier_chain=prompt|model|parser

pos_prompt=PromptTemplate(
    template="write an appropriate response for positive feedback \n {feedback}",
    input_variables={'feedback'})

neg_prompt=PromptTemplate(
    template="write an appropriate response for negative feedback \n {feedback}",
    input_variables={'feedback'}
)
branch_chain=RunnableBranch(
    (lambda x:x.sentiment=='positive',pos_prompt|model|str_parser),
    (lambda x:x.sentiment=='negative',neg_prompt|model|str_parser),
    RunnableLambda(lambda x:"could not find sentiment")
)

chain=classifier_chain|branch_chain

result=chain.invoke({'feedback':'This is a good place'})

print(result)