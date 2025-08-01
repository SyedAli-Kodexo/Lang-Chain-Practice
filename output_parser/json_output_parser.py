from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
model=ChatOpenAI()
parser=JsonOutputParser()
format_instruction=parser.get_format_instructions()
template1=PromptTemplate(
    template="Write gime 5 facts on {topic} \n {format_instruction}",
    input_variables=['topic'],
    partial_variables={'format_instruction':format_instruction}
)
chain=template1|model|parser

result=chain.invoke({'topic':'blackhole'})

print(result)