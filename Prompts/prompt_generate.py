from langchain_core.prompts import PromptTemplate

template=PromptTemplate(
    template="""
    Summarize me {paper_input} in a {style_input} way in {length_input} lines
    """,
    input_variables=['paper_input','style_input','length_input'],
    validate_template=True
)

template.save("template.json")