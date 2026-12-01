"""
Simplified DocuMind API with upload and search endpoints
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid
from ml.pdf_processor import extract_text_from_pdf
from ml.text_chunker import create_chunks
from ml.embeddings import generate_embeddings
from ml.vector_store import DocumentSearch

app = FastAPI(title="DocuMind API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary storage for uploaded documents
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Store the active document search index
document_store = DocumentSearch()


@app.get("/")
def home():
    return {"message": "Welcome to DocuMind API"}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload and process a PDF document.
    Extracts text, creates chunks, generates embeddings, and builds search index.
    """
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    file_path = os.path.join(
        UPLOAD_DIR,
        f"{uuid.uuid4()}.pdf"
    )

    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract text from the PDF
        pages = extract_text_from_pdf(file_path)
        
        if not pages:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this PDF."
            )

        # Split extracted text into chunks
        chunks = create_chunks(pages)

        # Generate embeddings
        texts = [chunk["text"] for chunk in chunks]
        embeddings = generate_embeddings(texts)

        # Build semantic search index
        document_store.build_index(chunks, embeddings)

        return {
            "message": "Document processed successfully",
            "filename": file.filename,
            "pages": len(pages),
            "chunks": len(chunks)
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
    finally:
        await file.close()


@app.post("/search")
async def search_documents(query: str, top_k: int = 3):
    """
    Search for relevant document chunks using semantic similarity.
    
    Args:
        query: Search query text
        top_k: Number of top results to return (default: 3)
    """
    if not query or len(query.strip()) < 3:
        raise HTTPException(
            status_code=400,
            detail="Query must be at least 3 characters long"
        )
    
    if document_store.index is None:
        raise HTTPException(
            status_code=400,
            detail="No documents have been uploaded yet. Please upload a PDF first."
        )
    
    try:
        # Generate query embedding
        query_embedding = generate_embeddings([query])
        
        # Search the index
        results = document_store.search(query_embedding, top_k=top_k)
        
        return {
            "query": query,
            "results": results,
            "count": len(results)
        }
    
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {str(error)}"
        )


@app.get("/status")
def get_status():
    """Get the current status of the document store."""
    stats = document_store.get_stats()
    return {
        "status": stats.get("status", "not_initialized"),
        "total_chunks": stats.get("total_chunks", 0),
        "ready": stats.get("status") == "ready"
    }


if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting DocuMind Simple API...")
    print("📍 API will be available at: http://localhost:8001")
    print("📖 Docs available at: http://localhost:8001/docs")
    uvicorn.run(app, host="0.0.0.0", port=8001)
