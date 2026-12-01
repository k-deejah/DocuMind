# DocuMind ML Module

This module provides machine learning capabilities for document embeddings and semantic search.

## Features

- **Text Embeddings**: Convert text documents into numerical vectors using sentence-transformers
- **Semantic Search**: Find similar documents based on meaning, not just keywords
- **Similarity Computation**: Calculate cosine similarity between documents

## Model

We use the `sentence-transformers/all-MiniLM-L6-v2` model:
- **Size**: ~80MB
- **Embedding Dimension**: 384
- **Speed**: Fast inference on CPU
- **Quality**: Good balance between speed and accuracy

## Installation

```bash
pip install sentence-transformers scikit-learn numpy
```

## Usage

### Generate Embeddings

```python
from ml.embeddings import generate_embeddings

texts = [
    "Machine learning is powerful",
    "AI transforms industries"
]

embeddings = generate_embeddings(texts)
# Returns numpy array of shape (2, 384)
```

### Find Similar Documents

```python
from ml.embeddings import generate_embeddings, find_similar_documents

# Your document collection
documents = ["doc1 text", "doc2 text", "doc3 text"]
doc_embeddings = generate_embeddings(documents)

# User query
query = "search query"
query_embedding = generate_embeddings([query])[0]

# Find top 5 similar documents
top_indices = find_similar_documents(
    query_embedding, 
    doc_embeddings, 
    top_k=5
)
```

### Compute Similarity

```python
from ml.embeddings import generate_embeddings, compute_similarity

texts = ["First text", "Second text"]
embeddings = generate_embeddings(texts)

similarity_score = compute_similarity(embeddings[0], embeddings[1])
# Returns float between 0 (different) and 1 (identical)
```

## Testing

Run the test script:

```bash
python test_embeddings.py
```

## Integration with DocuMind API

The embeddings can be integrated into the main API to:

1. **Index documents**: Generate embeddings when documents are uploaded
2. **Semantic search**: Find relevant documents based on natural language queries
3. **Smart recommendations**: Suggest related documents to users
4. **Conversation context**: Retrieve relevant document sections during AI conversations

## Performance

- **CPU**: Works well on standard CPUs
- **GPU**: Automatically uses CUDA if available (much faster)
- **Batch processing**: Efficiently handles multiple documents at once
- **Caching**: Consider caching embeddings to avoid recomputation

## Future Enhancements

- [ ] Store embeddings in database
- [ ] Support for multiple languages
- [ ] Fine-tuning on domain-specific data
- [ ] Vector database integration (Pinecone, Weaviate, etc.)
- [ ] Hybrid search (keyword + semantic)
