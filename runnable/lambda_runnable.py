from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel,RunnableSequence,RunnablePassthrough,RunnableLambda

load_dotenv()
parser=StrOutputParser()
model=ChatOpenAI(model="gpt-4",temperature=1)
passthrough=RunnablePassthrough()
parser=StrOutputParser()
joke_prompt=PromptTemplate(
    template="Write me a joke on this {topic} \n {topic}",
    input_variables={'topic'}
)

explain_prompt=PromptTemplate(
    template="Explain me a joke on this {text} \n {text}",
    input_variables={'text'}
)

def word_counter(text):
    return len(text.split())


joke_gen=RunnableSequence(joke_prompt,model,parser)

paralle_runnable=RunnableParallel(
    {
        'joke':passthrough,
        'length':RunnableLambda(word_counter),
        'explanation':RunnableSequence(explain_prompt,model,parser)
    }
)

final_chain=RunnableSequence(joke_gen,paralle_runnable)

result=final_chain.invoke({'topic':'AI'})

print(result)