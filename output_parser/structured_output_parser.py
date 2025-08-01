from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser,ResponseSchema

load_dotenv()

model=ChatOpenAI(model="gpt-4")

schema=[
    ResponseSchema(name='fact_1',description="Fact 1 on topic"),
    ResponseSchema(name='fact_2',description="Fact 2 on topic"),
    ResponseSchema(name='fact_3',description="Fact 3 on topic")
]
parser=StructuredOutputParser.from_response_schemas(schema)

template=PromptTemplate(
    template="give 3 facts about the {topic}\n {format_instructions}",
    input_variables=['topic'],
    partial_variables={'format_instructions':parser.get_format_instructions()}
)
chain=template|model|parser

#prompt=template.invoke({'topic':'black hole'})

result=chain.invoke({'topic':'black hole'})
print(result)