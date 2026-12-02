"""
DocuMind API - No Authentication Required
Simple, open API for PDF upload and semantic search
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil
import os
import uuid
from typing import List, Optional
from ml.pdf_processor import extract_text_from_pdf
from ml.text_chunker import chunk_text
from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch

# Initialize FastAPI
app = FastAPI(
    title="DocuMind API",
    description="AI-Powered Document Research Assistant - No Auth Required",
    version="1.0.0"
)

# CORS - Allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Open to all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Storage
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Global search engine (in-memory, shared across requests)
search_engine = DocumentSearch()
current_document = None


# Pydantic models
class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


class SearchResult(BaseModel):
    score: float
    page: int
    text: str


class DocumentInfo(BaseModel):
    filename: str
    pages: int
    chunks: int
    message: str


# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "DocuMind API",
        "version": "1.0.0"
    }


@app.get("/")
def root():
    return {
        "message": "Welcome to DocuMind API",
        "docs": "/docs",
        "health": "/health",
        "endpoints": {
            "upload": "POST /api/upload",
            "search": "POST /api/search",
            "status": "GET /api/status"
        }
    }


@app.post("/api/upload", response_model=DocumentInfo)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload and process a PDF document.
    No authentication required - anyone can upload!
    
    - Extracts text from PDF
    - Creates semantic chunks
    - Generates embeddings
    - Builds search index
    """
    global search_engine, current_document
    
    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )
    
    # Save file
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}.pdf")
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Extract text
        print(f"📄 Processing: {file.filename}")
        text = extract_text_from_pdf(file_path)
        
        if not text or not text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from PDF"
            )
        
        # Chunk text
        print("✂️  Chunking text...")
        chunks = chunk_text(
            text,
            chunk_size=500,
            overlap=100,
            metadata={"filename": file.filename, "file_id": file_id}
        )
        
        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Could not create text chunks"
            )
        
        # Generate embeddings
        print("🧠 Generating embeddings...")
        chunk_texts = [chunk["text"] for chunk in chunks]
        embeddings = generate_embeddings(chunk_texts)
        
        # Build search index
        print("🔍 Building search index...")
        search_engine.build_index(chunks, embeddings)
        
        # Store document info
        current_document = {
            "filename": file.filename,
            "file_id": file_id,
            "pages": len(chunks),  # Approximate page count
            "chunks": len(chunks)
        }
        
        print(f"✅ Document processed: {len(chunks)} chunks")
        
        return DocumentInfo(
            filename=file.filename,
            pages=len(chunks),
            chunks=len(chunks),
            message="Document processed successfully! You can now search it."
        )
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Error processing document: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing document: {str(e)}"
        )
    finally:
        await file.close()


@app.post("/api/search", response_model=List[SearchResult])
async def search_documents(request: SearchRequest):
    """
    Search the uploaded document using semantic similarity.
    No authentication required!
    
    - Uses AI embeddings to understand query meaning
    - Returns most relevant text chunks
    - Includes similarity scores
    """
    global search_engine, current_document
    
    if not current_document:
        raise HTTPException(
            status_code=400,
            detail="No document uploaded yet. Please upload a PDF first."
        )
    
    try:
        # Generate query embedding
        print(f"🔍 Searching: {request.query}")
        query_embedding = generate_embeddings([request.query])[0]
        
        # Search
        results = search_engine.search(
            query_embedding,
            top_k=request.top_k
        )
        
        print(f"✅ Found {len(results)} results")
        
        return [
            SearchResult(
                score=result["score"],
                page=result["page"],
                text=result["text"]
            )
            for result in results
        ]
    
    except Exception as e:
        print(f"❌ Search error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Search error: {str(e)}"
        )


@app.get("/api/status")
def get_status():
    """
    Check if a document is loaded and ready for search.
    """
    global current_document, search_engine
    
    if not current_document:
        return {
            "ready": False,
            "message": "No document loaded",
            "document": None
        }
    
    return {
        "ready": True,
        "message": "Ready to search",
        "document": current_document,
        "index_size": len(search_engine.chunks) if search_engine.chunks else 0
    }


@app.delete("/api/document")
def clear_document():
    """
    Clear the current document and free up memory.
    """
    global current_document, search_engine
    
    current_document = None
    search_engine = DocumentSearch()
    
    return {
        "message": "Document cleared successfully"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
