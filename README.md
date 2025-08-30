# AI RAG Agent for Restaurant Reviews

A Retrieval-Augmented Generation (RAG) application that answers questions about restaurant reviews using LangChain, Ollama, and ChromaDB.

## Overview

This project creates an intelligent Q&A system that can answer questions about restaurant reviews. It uses vector embeddings to find relevant reviews and a local LLM (Llama 3.2) to generate contextual answers.

## Features

- **Vector Database**: Uses ChromaDB to store and retrieve restaurant review embeddings
- **Local LLM**: Powered by Ollama running Llama 3.2 for answer generation
- **Semantic Search**: Finds the most relevant reviews based on question similarity
- **Interactive CLI**: Simple command-line interface for asking questions
- **Persistent Storage**: Vector database persists between sessions

## Prerequisites

- Python 3.8+
- [uv](https://docs.astral.sh/uv/) for dependency management
- [Ollama](https://ollama.ai/) with the following models:
  - `llama3.2` (for text generation)
  - `mxbai-embed-large` (for embeddings)

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd ai-rag-agent
```

2. Install dependencies using uv:
```bash
uv pip install -r requirements.txt
```

3. Make sure Ollama is running with the required models:
```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

## Project Structure

```
ai-rag-agent/
├── main.py                          # Main application entry point
├── vector.py                        # Vector database setup and retriever
├── realistic_restaurant_reviews.csv # Dataset of restaurant reviews
├── requirements.txt                 # Python dependencies
└── README.md                       # This file
```

## Usage

### Running the Application

```bash
# Using uv (recommended)
uv run python main.py

# Or activate virtual environment first
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
python main.py
```

### Asking Questions

The application will start an interactive session where you can ask questions about the restaurant reviews:

```
Ask me a question about Pizza restaurant: How was the service?
Ask me a question about Pizza restaurant: What do people think about the gluten-free options?
Ask me a question about Pizza restaurant: q  # Type 'q' to quit
```

## How It Works

1. **Data Loading**: Restaurant reviews are loaded from `realistic_restaurant_reviews.csv`
2. **Vector Storage**: Reviews are converted to embeddings using Ollama's `mxbai-embed-large` model and stored in ChromaDB
3. **Question Processing**: When you ask a question, the system:
   - Converts your question to an embedding
   - Searches for the 5 most similar review embeddings
   - Retrieves the corresponding review text
   - Sends the reviews + question to Llama 3.2 for answer generation
4. **Response**: The LLM generates a contextual answer based on the relevant reviews

## Configuration

- **LLM Model**: Change the model in `main.py` (line 5)
- **Embedding Model**: Change the model in `vector.py` (line 8)
- **Search Results**: Modify the number of retrieved reviews in `vector.py` (line 36)
- **Database Location**: Change the ChromaDB storage path in `vector.py` (line 10)

## Dependencies

- `langchain`: Core LangChain framework
- `langchain-ollama`: Ollama integration for LangChain
- `langchain-chroma`: ChromaDB integration for LangChain
- `pandas`: Data manipulation for CSV processing

## Dataset

The included dataset (`realistic_restaurant_reviews.csv`) contains sample restaurant reviews with:
- **Title**: Review headline
- **Date**: Review date
- **Rating**: Star rating (1-5)
- **Review**: Full review text

## Troubleshooting

### Common Issues

1. **Module not found errors**: Make sure you're using the virtual environment where packages are installed
2. **Ollama connection errors**: Ensure Ollama is running and models are downloaded
3. **First run slow**: Initial setup creates the vector database - subsequent runs are faster

### Performance Tips

- The vector database is created only on the first run
- Increase/decrease the number of retrieved reviews (`k` parameter) based on your needs
- Consider using different embedding models for better semantic search

## License

This project is open source and available under the MIT License.
