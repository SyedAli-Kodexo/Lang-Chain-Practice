from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai.embeddings import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

text="""
Machine learning algorithms are transforming the way businesses analyze data and make decisions. These algorithms help detect patterns in large datasets that humans might miss. Climate change continues to pose serious challenges to global ecosystems. Rising sea levels, extreme weather, and biodiversity loss are just a few of its alarming effects.


Space exploration has entered a new era of innovation and competition. Governments and private companies alike are investing in lunar missions and Mars colonization. Breakthroughs in propulsion and satellite technology are accelerating progress. This renewed interest in space promises to reshape humanity’s future beyond Earth.
"""

split=SemanticChunker(
    OpenAIEmbeddings(),breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=-0.19
    )


doc=split.create_documents([text])

print(doc)

print(len(doc))