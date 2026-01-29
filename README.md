# LangChain Text Splitters & Vector Databases

This project demonstrates various text splitting techniques and vector database integration using LangChain.

## Overview

Text splitters are crucial for breaking down large documents into manageable chunks for LLM processing. This repository showcases different splitting strategies and vector database operations.

## Features

### Text Splitting Strategies

1. **Character-Based Splitting** (`text_based.py`)
   - Simple character-based chunking
   - Configurable chunk size and overlap
   - Best for general text processing

2. **Recursive Character Splitting** (`text_structure_based.py`)
   - Structure-aware splitting
   - Respects paragraph and sentence boundaries
   - Better context preservation

3. **Python Code Splitting** (`python_code_splitting.py`)
   - Language-specific splitting
   - Preserves code syntax
   - Uses AST for intelligent boundaries

4. **Markdown Splitting** (`markdown_splitting.py`)
   - Markdown-aware splitting
   - Respects heading hierarchy
   - Preserves document structure

5. **Semantic Chunking** (`semantic_meaning_based.py`)
   - Meaning-based splitting
   - Uses embeddings for chunk boundaries
   - Groups semantically related content

### Vector Database (LangChain_Vector_DB)

Implemented with **ChromaDB** for semantic search and document storage.

#### Features
- Document storage with embeddings
- Similarity search
- Metadata filtering
- Document updates and deletion
- Persistent storage

#### Operations Demonstrated
- Adding documents
- Similarity search
- Similarity search with scores
- Metadata-based filtering
- Document updates
- Document deletion

## Installation

```bash
# Core dependencies
pip install langchain langchain-text-splitters langchain-experimental
pip install langchain-chroma langchain-huggingface chromadb

# For embeddings
pip install sentence-transformers
```

## Usage

### Character Text Splitter
```python
from langchain_text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)
chunks = splitter.split_text(text)
```

### Recursive Character Text Splitter
```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0
)
result = splitter.split_text(text)
```

### Python Code Splitter
```python
from langchain_text_splitters import PythonCodeTextSplitter

splitter = PythonCodeTextSplitter(
    chunk_size=100,
    chunk_overlap=0
)
result = splitter.split_text(code)
```

### Semantic Chunker
```python
from langchain_experimental.text_splitters import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1
)
result = splitter.split_text(text)
```

### ChromaDB Vector Store
```python
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory='chroma_db',
    collection_name='my_collection'
)

# Add documents
vector_store.add_documents([doc1, doc2, doc3])

# Search
results = vector_store.similarity_search(
    query="your query here",
    k=3
)

# Search with metadata filter
results = vector_store.similarity_search_with_score(
    query="",
    filter={"category": "sports"}
)
```

## Project Structure

```
LangChain_Text_Splitters/
├── text_based.py                    # Character-based splitting
├── text_structure_based.py          # Recursive splitting
├── python_code_splitting.py         # Code-specific splitting
├── markdown_splitting.py            # Markdown-aware splitting
├── semantic_meaning_based.py        # Semantic chunking
├── sample_code.py                   # Sample Python code
├── sample_document.txt              # Sample text file
├── sample_markdown.md               # Sample markdown file
└── LangChain_Vector_DB/
    └── chroma_db.py                 # Vector database operations
```

## Sample Files

- `sample_document.txt` - Text document for splitting demos
- `sample_code.py` - Python code for code splitter
- `sample_markdown.md` - Markdown document for structure-aware splitting

## Requirements

- Python 3.10+
- langchain
- langchain-text-splitters
- langchain-experimental
- langchain-chroma
- langchain-huggingface
- chromadb
- sentence-transformers

## Configuration

The ChromaDB stores data in the `chroma_db/` directory by default. The database is automatically cleaned and recreated on each run to avoid duplicates.

## Notes

- **Text-based splitters**: Good for general text but may break context
- **Recursive splitters**: Better context preservation with structure awareness
- **Code splitters**: Essential for maintaining valid syntax
- **Semantic chunkers**: Best for maintaining meaning but slower due to embeddings
- **ChromaDB**: Efficient for small to medium datasets, uses HNSW for fast similarity search

