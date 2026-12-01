# DocuMind Simple API

A simplified FastAPI application for document processing and semantic search.

## Features

- ✅ PDF upload and processing
- ✅ Automatic text extraction and chunking
- ✅ Semantic embedding generation
- ✅ FAISS-powered fast search
- ✅ RESTful API endpoints

## Quick Start

### 1. Start the API

```bash
cd Backend
.\.venv\Scripts\Activate.ps1
python simple_api.py
```

The API will be available at:
- **API**: http://localhost:8001
- **Interactive Docs**: http://localhost:8001/docs
- **Alternative Docs**: http://localhost:8001/redoc

### 2. Upload a Document

```bash
curl -X POST "http://localhost:8001/upload" \
  -F "file=@sample.pdf"
```

**Response:**
```json
{
  "message": "Document processed successfully",
  "filename": "sample.pdf",
  "pages": 3,
  "chunks": 4
}
```

### 3. Search Documents

```bash
curl -X POST "http://localhost:8001/search?query=malaria&top_k=3"
```

**Response:**
```json
{
  "query": "malaria",
  "results": [
    {
      "score": 0.7043,
      "page": 3,
      "text": "Mosquito bites can transmit malaria parasites to humans.",
      "chunk_id": 2
    }
  ],
  "count": 3
}
```

### 4. Check Status

```bash
curl "http://localhost:8001/status"
```

**Response:**
```json
{
  "status": "ready",
  "total_chunks": 4,
  "ready": true
}
```

## API Endpoints

### GET `/`
Home endpoint - returns welcome message.

**Response:**
```json
{
  "message": "Welcome to DocuMind API"
}
```

### POST `/upload`
Upload and process a PDF document.

**Parameters:**
- `file`: PDF file (multipart/form-data)

**Response:**
```json
{
  "message": "Document processed successfully",
  "filename": "document.pdf",
  "pages": 5,
  "chunks": 12
}
```

**Errors:**
- `400`: Invalid file format or no text found
- `500`: Processing error

### POST `/search`
Search for relevant document chunks.

**Query Parameters:**
- `query` (required): Search query text (min 3 characters)
- `top_k` (optional): Number of results to return (default: 3)

**Response:**
```json
{
  "query": "How do humans get malaria?",
  "results": [
    {
      "score": 0.7043,
      "page": 3,
      "text": "Mosquito bites can transmit malaria parasites to humans.",
      "chunk_id": 2
    }
  ],
  "count": 3
}
```

**Errors:**
- `400`: Invalid query or no documents uploaded
- `500`: Search error

### GET `/status`
Get the current status of the document store.

**Response:**
```json
{
  "status": "ready",
  "total_chunks": 12,
  "ready": true
}
```

## Testing

### Run the Python test:
```bash
python test_search.py
```

This will:
1. Create sample document chunks
2. Generate embeddings
3. Build search index
4. Run a sample query
5. Display results

**Expected Output:**
```
🧪 Testing Document Search

📄 Document Chunks:
  1. Page 1: Malaria is transmitted through infected female Anopheles mosquitoes.
  2. Page 2: The human immune system protects the body against infections.
  3. Page 3: Mosquito bites can transmit malaria parasites to humans.

⚙️  Generating embeddings...
✅ Generated 3 embeddings

🔧 Building search index...
✓ Built FAISS index with 3 chunks

🔍 Searching...
Question: "How do humans get malaria?"

📊 Search Results:

Result 1:
  Page: 3
  Similarity: 0.7043
  Text: Mosquito bites can transmit malaria parasites to humans.

Result 2:
  Page: 1
  Similarity: 0.6972
  Text: Malaria is transmitted through infected female Anopheles mosquitoes.

Result 3:
  Page: 2
  Similarity: 0.4026
  Text: The human immune system protects the body against infections.
```

## Architecture

```
Client Request
     ↓
FastAPI Endpoint
     ↓
PDF Processor (PyMuPDF)
     ↓
Text Chunker (smart chunking)
     ↓
Embeddings (sentence-transformers)
     ↓
FAISS Vector Store
     ↓
Search Results
```

## Configuration

- **Port**: 8001 (configurable in `simple_api.py`)
- **Upload Directory**: `uploads/` (auto-created)
- **Chunk Size**: 1000 characters
- **Chunk Overlap**: 150 characters
- **Embedding Model**: sentence-transformers/all-MiniLM-L6-v2
- **Vector Dimensions**: 384

## Performance

- **Upload + Processing**: ~2-5 seconds for typical PDFs
- **Search Query**: <10ms
- **Embedding Generation**: ~50-100ms per chunk
- **Model Load**: One-time (cached)

## Differences from main_v2.py

This simplified API:
- ✅ No database required (in-memory storage)
- ✅ No authentication needed
- ✅ Single document at a time
- ✅ Faster to test and deploy
- ✅ Perfect for demos and prototypes

For production with:
- Multiple users
- Persistent storage
- Authentication
- Multiple documents

Use `main_v2.py` instead.

## Troubleshooting

### "No module named 'ml'"
Make sure you're in the Backend directory and the virtual environment is activated.

### "Model still downloading"
First run downloads the sentence-transformers model (~90MB). Wait for completion.

### "No documents uploaded"
Upload a PDF via `/upload` endpoint before searching.

### Port already in use
Change the port in `simple_api.py` or stop the conflicting service.

## Next Steps

1. Upload a PDF document via the `/upload` endpoint
2. Use the `/search` endpoint to find relevant content
3. Integrate with your frontend application
4. Scale up to `main_v2.py` for production use
