# Testing DocuMind API Endpoints

## New Endpoints Added

### 1. **Process Document** (Generate Embeddings)
```bash
POST /api/documents/{document_id}/process
```

Processes a document to extract text, create chunks, and generate embeddings.

**Example:**
```bash
curl -X POST "http://localhost:8000/api/documents/1/process" \
  -H "Authorization: Bearer <your_token>"
```

**Response:**
```json
{
  "message": "Document processed successfully",
  "document_id": 1,
  "pages": 3,
  "chunks": 4,
  "status": "ready"
}
```

### 2. **Semantic Search**
```bash
POST /api/documents/search?query=<search_query>&top_k=5
```

Search documents using semantic similarity.

**Example:**
```bash
curl -X POST "http://localhost:8000/api/documents/search?query=machine+learning&top_k=3" \
  -H "Authorization: Bearer <your_token>"
```

**Response:**
```json
{
  "results": [
    {
      "chunk_id": 1,
      "document_id": 1,
      "document_name": "sample.pdf",
      "page_number": 2,
      "text": "The system uses machine learning techniques...",
      "similarity": 0.8542,
      "upload_date": "2024-11-30T15:30:00"
    }
  ],
  "count": 3,
  "query": "machine learning"
}
```

### 3. **Get Document Chunks**
```bash
GET /api/documents/{document_id}/chunks
```

Get all chunks for a specific document.

**Example:**
```bash
curl "http://localhost:8000/api/documents/1/chunks" \
  -H "Authorization: Bearer <your_token>"
```

**Response:**
```json
{
  "document_id": 1,
  "document_name": "sample.pdf",
  "chunks": [
    {
      "chunk_id": 0,
      "page_number": 1,
      "text": "Document Intelligence and Research...",
      "has_embedding": true
    }
  ],
  "count": 4
}
```

## Complete Workflow

### Step 1: Register/Login
```bash
# Register
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword",
    "full_name": "Test User"
  }'

# Login
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword"
  }'
```

**Save the token from the response!**

### Step 2: Upload Document
```bash
curl -X POST "http://localhost:8000/api/documents/upload" \
  -H "Authorization: Bearer <your_token>" \
  -F "file=@sample.pdf"
```

**Note the document_id from the response**

### Step 3: Process Document (Generate Embeddings)
```bash
curl -X POST "http://localhost:8000/api/documents/1/process" \
  -H "Authorization: Bearer <your_token>"
```

This will:
- Extract text from the PDF
- Create intelligent chunks
- Generate embeddings for each chunk
- Store everything in the database

### Step 4: Search Documents
```bash
# Search for content
curl -X POST "http://localhost:8000/api/documents/search?query=AI+technology&top_k=5" \
  -H "Authorization: Bearer <your_token>"
```

### Step 5: View Document Chunks
```bash
curl "http://localhost:8000/api/documents/1/chunks" \
  -H "Authorization: Bearer <your_token>"
```

## Testing with Frontend

Once both servers are running:
- Backend: http://localhost:8000
- Frontend: http://localhost:5173

1. Open http://localhost:5173
2. Sign up / Sign in
3. Upload a PDF document
4. The system will automatically process it
5. Use the search feature to find content semantically

## Database Schema Updates

### New Table: `document_chunks`
```sql
CREATE TABLE document_chunks (
    id INTEGER PRIMARY KEY,
    document_id INTEGER,
    chunk_id INTEGER,
    page_number INTEGER,
    text TEXT,
    embedding BLOB,  -- Stores the 384-dimensional vector
    start_char INTEGER,
    end_char INTEGER,
    created_at DATETIME,
    FOREIGN KEY (document_id) REFERENCES documents(id)
);
```

### Updated `documents` table:
```sql
ALTER TABLE documents ADD COLUMN embedding BLOB;
```

## Performance Notes

- **First Run**: Model download (~90MB) may take a few minutes
- **Subsequent Runs**: Near-instant (model is cached)
- **Embedding Generation**: ~50-100ms per chunk on CPU
- **Search**: < 10ms for typical queries
- **Storage**: ~1.5KB per chunk (384 floats × 4 bytes)

## Error Handling

### Common Errors:

1. **"No documents with embeddings found"**
   - Solution: Call `/api/documents/{id}/process` first

2. **"Model still downloading"**
   - Solution: Wait for the sentence-transformers model to download

3. **"Query must be at least 3 characters"**
   - Solution: Provide a longer search query

4. **"Document not found"**
   - Solution: Check document_id and user ownership
