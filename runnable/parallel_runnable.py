from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel,RunnableSequence

load_dotenv()
tweet_model=ChatOpenAI(model="gpt-4")
post_model=ChatOpenAI(model="gpt-4")

post_prompt=PromptTemplate(
    template="Generate a post for linkedIn for {topic}",
    input_variables={'topic'}
)
tweet_prompt=PromptTemplate(
    template="Write a tweet for the following {topic}",
    input_variables={'topic'}
)

parser=StrOutputParser()
parallel_chain=RunnableParallel({
    'tweet':RunnableSequence(tweet_prompt,tweet_model,parser),
    'LinkedIn':RunnableSequence(post_prompt,post_model,parser)
}
)


result=parallel_chain.invoke({'topic':'AI'})

print(result)