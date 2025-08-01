from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain.schema.runnable import RunnableParallel

load_dotenv()

model1=ChatOpenAI(model="gpt-4")
model2=ChatOpenAI(model="gpt-4")

prompt1=PromptTemplate(
    template="Write short story villainous story where villain won\n{villain}",
    input_variables=['villain']
)

prompt2=PromptTemplate(
    template="Write short story heroic story where hero won\n {hero}",
    input_variables=['hero']
)

prompt3=PromptTemplate(
    template="Now both villain and hero both got into war with eachother where miracullously villain won \n villain -> {villain} and hero -> {hero}",
    input_variables=['villain','hero']
)

parser=StrOutputParser()
parallel_chain=RunnableParallel(
    {
        'villain':prompt1|model1|parser,
        'hero':prompt2|model2|parser
    }
)
merge_chain=prompt3|model1|parser

chain=parallel_chain|merge_chain

result=chain.invoke({'villain':'Tony Black','hero':'Blak Monroe'})
print(result)

chain.get_graph().print_ascii()

