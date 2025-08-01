from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel,RunnableSequence,RunnablePassthrough

load_dotenv()

model=ChatOpenAI(model="gpt-4",temperature=1)
parser=StrOutputParser()
joke_prompt= PromptTemplate(
    template="write a joke about {topic}",
    input_variables={'topic'}
)

explain_prompt=PromptTemplate(
    template="explain the joke for the following text \n {text}",
    input_variables={'text'}
)

joke_gen_chain=RunnableSequence(joke_prompt,model,parser)

parallel_chain=RunnableParallel(
    {
        'joke':RunnablePassthrough(),
        'explanation':RunnableSequence(explain_prompt,model,parser)
    }
)
final_chain=RunnableSequence(joke_gen_chain,parallel_chain)

result=final_chain.invoke({'topic':'Horror'})
print(result)
