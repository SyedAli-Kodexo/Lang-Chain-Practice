# LangChain Practice Workspace

This repository contains a collection of experiments and utilities for working with [LangChain](https://github.com/langchain-ai/langchain) and related LLM (Large Language Model) tools. It demonstrates chatbot development, document loading, RAG (Retrieval-Augmented Generation) pipelines, prompt engineering, vector search, and more, using Python and popular AI/ML libraries.

## Features

- **Chatbots**: Interactive chatbots using OpenAI, HuggingFace, and other LLMs.
- **Chains**: Examples of simple, sequential, parallel, and conditional chains for LLM workflows.
- **RAG Pipelines**: Document loaders, text splitters, and vector store utilities for retrieval-augmented generation.
- **Prompt Engineering**: Dynamic and static prompt templates for various tasks.
- **Output Parsers**: Structured and unstructured output parsing using Pydantic and custom logic.
- **Embeddings & Similarity**: Embedding generation and cosine similarity search.
- **Multi-Model Support**: Integrations for OpenAI, Anthropic, Google Gemini, and HuggingFace models.

## Project Structure

```
chains/           # LLM chain examples (simple, sequential, parallel, conditional)
chatbot/          # Chatbot implementations and message handling
RAG/              # Retrieval-Augmented Generation utilities (doc loaders, splitters, vectorstore)
Model/            # Embedding and language model wrappers
output_parser/    # Output parsing utilities
Prompts/          # Prompt templates and generators
runnable/         # Runnable chain utilities
structure_output/ # Structured output demos
dir_test/         # Sample documents for testing loaders
```

## Setup Instructions

1. **Clone the repository**
   ```powershell
   git clone <repo-url>
   cd "Lang Chain Practice"
   ```

2. **Install dependencies**
   - Create a virtual environment (optional but recommended):
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - Install required packages:
     ```powershell
     pip install -r requirement.txt
     ```

3. **Set up environment variables**
   - Create a `.env` file in the root directory and add your API keys (e.g., `OPENAI_API_KEY`, `HUGGINGFACEHUB_API_TOKEN`, etc.)

4. **Run examples**
   - Chatbot: `python chatbot/chatbot.py`
   - Simple chain: `python chains/simple_chain.py`
   - RAG CSV loader: `python RAG/doc_loader/csv_loader.py`
   - Cosine similarity: `python Model/cosine_sim.py`

## Requirements

See `requirement.txt` for a full list of dependencies, including:

- langchain, langchain-core, langchain-community, langchain-experimental
- openai, langchain-openai, langchain-anthropic, langchain-google-genai, langchain-huggingface
- pypdf, numpy, scikit-learn, beautifulsoup4, python-dotenv, transformers, huggingface-hub

## Notes

- This workspace is for educational and experimental purposes.
- Some scripts require valid API keys for external LLM providers.
- Document loaders and RAG utilities expect sample files in the root or `dir_test/` directory.

---
Feel free to explore, modify, and extend the examples!
