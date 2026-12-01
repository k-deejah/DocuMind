# ML Integration Guide for DocuMind

## Overview

This guide explains how to integrate the ML embeddings module into DocuMind's existing API to enable semantic search and document similarity features.

## What We Added

### 1. **ML Module** (`ml/`)
- `embeddings.py`: Core embedding generation and similarity computation
- `__init__.py`: Module exports
- `README.md`: Detailed documentation

### 2. **Dependencies**
- `sentence-transformers`: Pre-trained models for text embeddings
- `scikit-learn`: Machine learning utilities
- `numpy`: Numerical computations (already installed)

### 3. **Test Script**
- `test_embeddings.py`: Demonstrates embedding functionality

## Installation Status

```bash
# In virtual environment (.venv)
cd Backend
.\.venv\Scripts\Activate.ps1
pip install sentence-transformers scikit-learn
```

## Integration Steps

### Step 1: Update Document Model

Add an `embedding` field to store document embeddings in the database:

```python
# models.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, LargeBinary
from sqlalchemy.orm import relationship
from database import Base

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    file_path = Column(String)
    file_type = Column(String)
    file_size = Column(Integer)
    user_id = Column(Integer, ForeignKey("users.id"))
    upload_date = Column(DateTime)
    
    # NEW: Store embedding as binary data
    embedding = Column(LargeBinary, nullable=True)
    
    user = relationship("User", back_populates="documents")
```

### Step 2: Generate Embeddings on Upload

Modify the document upload endpoint to generate embeddings:

```python
# main_v2.py
from ml.embeddings import generate_embeddings
import numpy as np
import pymupdf  # For PDF text extraction

@app.post("/api/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # ... existing upload logic ...
    
    # Extract text from document
    text_content = extract_text_from_file(file_path, file.content_type)
    
    # Generate embedding
    if text_content:
        embedding = generate_embeddings([text_content])[0]
        # Convert to bytes for storage
        embedding_bytes = embedding.tobytes()
    else:
        embedding_bytes = None
    
    # Create document record
    doc = Document(
        filename=file.filename,
        file_path=file_path,
        file_type=file.content_type,
        file_size=file_size,
        user_id=current_user.id,
        upload_date=datetime.utcnow(),
        embedding=embedding_bytes  # Store embedding
    )
    
    db.add(doc)
    db.commit()
    
    return {"message": "Document uploaded successfully"}


def extract_text_from_file(file_path: str, content_type: str) -> str:
    """Extract text from various file types."""
    if content_type == "application/pdf":
        doc = pymupdf.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    elif content_type == "text/plain":
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    # Add more file types as needed
    return ""
```

### Step 3: Add Semantic Search Endpoint

Create a new endpoint for semantic document search:

```python
# main_v2.py
from ml.embeddings import generate_embeddings, find_similar_documents

@app.post("/api/documents/search")
async def search_documents(
    query: str,
    top_k: int = 5,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Search documents using semantic similarity.
    """
    # Generate query embedding
    query_embedding = generate_embeddings([query])[0]
    
    # Get all user's documents with embeddings
    documents = db.query(Document).filter(
        Document.user_id == current_user.id,
        Document.embedding.isnot(None)
    ).all()
    
    if not documents:
        return {"documents": [], "count": 0}
    
    # Convert stored embeddings back to numpy arrays
    doc_embeddings = []
    for doc in documents:
        emb = np.frombuffer(doc.embedding, dtype=np.float32)
        doc_embeddings.append(emb)
    
    doc_embeddings = np.array(doc_embeddings)
    
    # Find similar documents
    top_indices = find_similar_documents(
        query_embedding,
        doc_embeddings,
        top_k=min(top_k, len(documents))
    )
    
    # Return top documents
    similar_docs = [documents[i] for i in top_indices]
    
    return {
        "documents": [
            {
                "id": doc.id,
                "filename": doc.filename,
                "upload_date": doc.upload_date,
                "similarity": float(np.dot(query_embedding, doc_embeddings[i]))
            }
            for i, doc in zip(top_indices, similar_docs)
        ],
        "count": len(similar_docs)
    }
```

### Step 4: Add Migration for Database

Create a migration to add the `embedding` column:

```bash
alembic revision -m "Add embedding column to documents"
```

Edit the generated migration file:

```python
def upgrade():
    op.add_column('documents', sa.Column('embedding', sa.LargeBinary(), nullable=True))

def downgrade():
    op.drop_column('documents', 'embedding')
```

Apply migration:

```bash
alembic upgrade head
```

### Step 5: Update Frontend

Add a semantic search component:

```typescript
// src/services/api.ts
export const searchDocuments = async (query: string, topK: number = 5) => {
  const response = await api.post('/api/documents/search', null, {
    params: { query, top_k: topK }
  });
  return response.data;
};
```

```tsx
// src/pages/Dashboard.tsx
const handleSemanticSearch = async (query: string) => {
  setLoading(true);
  try {
    const results = await searchDocuments(query);
    setDocuments(results.documents);
  } catch (error) {
    console.error('Search failed:', error);
  } finally {
    setLoading(false);
  }
};
```

## Testing

1. **Test embeddings module:**
   ```bash
   python test_embeddings.py
   ```

2. **Test through API:**
   ```bash
   # Upload a document
   curl -X POST http://localhost:8000/api/documents/upload \
     -H "Authorization: Bearer <token>" \
     -F "file=@document.pdf"
   
   # Search documents
   curl -X POST "http://localhost:8000/api/documents/search?query=machine%20learning&top_k=5" \
     -H "Authorization: Bearer <token>"
   ```

## Performance Considerations

1. **Model Loading**: Model loads once at startup (~2-3 seconds)
2. **Embedding Generation**: ~50ms per document on CPU
3. **Search**: Very fast (milliseconds) once embeddings are generated
4. **Storage**: Each embedding is ~1.5KB (384 floats × 4 bytes)

## Future Enhancements

- **Background Processing**: Generate embeddings asynchronously
- **Vector Database**: Use specialized databases (Pinecone, Weaviate) for large-scale search
- **Re-ranking**: Combine semantic search with keyword search
- **Multi-language**: Support documents in multiple languages
- **Fine-tuning**: Train on domain-specific documents

## Troubleshooting

### Model Download Issues
The model (~80MB) downloads automatically on first use. If you have connection issues:
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
```

### Memory Issues
If running out of memory with large documents:
- Process documents in chunks
- Use a smaller model
- Enable GPU acceleration

### Slow Performance
- Use GPU if available
- Batch process multiple documents
- Cache embeddings in database
