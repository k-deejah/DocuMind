from fastapi import FastAPI, HTTPException, Depends, status, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime, timedelta, UTC
from jose import jwt, JWTError
from passlib.context import CryptContext
import os
from dotenv import load_dotenv

# Import database and models
from database import get_db, engine, Base
import models
from services.storage import storage_service
from services.ai_service import ai_service

load_dotenv()

# Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production-CHANGE-THIS")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="DocuMind API",
    description="AI-Powered Document Research Assistant with Real Database",
    version="2.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "https://*.vercel.app",  # Allow Vercel deployments
        os.getenv("FRONTEND_URL", "")
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

# Pydantic Models
class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    created_at: datetime
    is_active: bool

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class DocumentResponse(BaseModel):
    id: int
    filename: str
    file_size: int
    pages: int
    upload_date: datetime
    status: str

    class Config:
        from_attributes = True

class DocumentListResponse(BaseModel):
    documents: List[DocumentResponse]
    count: int

class MessageCreate(BaseModel):
    content: str

class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
    timestamp: datetime

    class Config:
        from_attributes = True

class ConversationResponse(BaseModel):
    id: int
    title: str
    document_id: Optional[int]
    created_at: datetime
    updated_at: datetime
    messages: List[MessageResponse] = []

    class Config:
        from_attributes = True

class ConversationListResponse(BaseModel):
    conversations: List[ConversationResponse]
    count: int

# Utility Functions
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

# Health Check
@app.get("/")
async def root():
    return {
        "message": "DocuMind API v2.0",
        "status": "running",
        "features": ["Real Database", "AI Processing", "Cloud Storage"]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "database": "connected"}

# Authentication Endpoints
@app.post("/api/auth/register", response_model=Token)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    # Check if user exists
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = get_password_hash(user.password)
    new_user = models.User(
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Create and return access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": new_user.email}, expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/auth/login", response_model=Token)
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == user_data.email).first()

    if not user or not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: models.User = Depends(get_current_user)):
    return current_user

# Document Endpoints
@app.post("/api/documents/upload", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are supported"
        )

    # Read file content
    content = await file.read()
    file_size = len(content)

    # Validate file size (20MB limit)
    if file_size > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File size exceeds 20MB limit"
        )

    # Extract PDF information
    try:
        import pymupdf
        pdf_document = pymupdf.open(stream=content, filetype="pdf")
        page_count = len(pdf_document)
        pdf_document.close()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to process PDF: {str(e)}"
        )

    # Save file to storage
    from io import BytesIO
    file_stream = BytesIO(content)
    file_path = await storage_service.save_file(file_stream, file.filename, current_user.id)

    # Create document record
    document = models.Document(
        user_id=current_user.id,
        filename=file.filename,
        file_path=file_path,
        file_size=file_size,
        pages=page_count,
        status="processing"
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    # Extract text and update document (background task in production)
    try:
        extracted_text = await ai_service.extract_text_from_pdf(content)
        document.extracted_text = extracted_text
        document.status = "ready"
        db.commit()
    except Exception as e:
        document.status = "error"
        db.commit()
        print(f"Error extracting text: {e}")

    return document

@app.get("/api/documents", response_model=DocumentListResponse)
async def get_documents(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    documents = db.query(models.Document).filter(
        models.Document.user_id == current_user.id
    ).order_by(models.Document.upload_date.desc()).all()

    return {"documents": documents, "count": len(documents)}

@app.get("/api/documents/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    document = db.query(models.Document).filter(
        models.Document.id == document_id,
        models.Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    return document

@app.delete("/api/documents/{document_id}")
async def delete_document(
    document_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    document = db.query(models.Document).filter(
        models.Document.id == document_id,
        models.Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    # Delete file from storage
    await storage_service.delete_file(document.file_path)

    # Delete document record
    db.delete(document)
    db.commit()

    return {"message": "Document deleted successfully"}

# Conversation Endpoints
@app.post("/api/conversations", response_model=ConversationResponse)
async def create_conversation(
    document_id: Optional[int] = None,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    conversation = models.Conversation(
        user_id=current_user.id,
        document_id=document_id,
        title="New Conversation"
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation

@app.get("/api/conversations", response_model=ConversationListResponse)
async def get_conversations(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    conversations = db.query(models.Conversation).filter(
        models.Conversation.user_id == current_user.id
    ).order_by(models.Conversation.updated_at.desc()).all()

    return {"conversations": conversations, "count": len(conversations)}

@app.post("/api/conversations/{conversation_id}/messages", response_model=MessageResponse)
async def send_message(
    conversation_id: int,
    message: MessageCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    conversation = db.query(models.Conversation).filter(
        models.Conversation.id == conversation_id,
        models.Conversation.user_id == current_user.id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )

    # Save user message
    user_message = models.Message(
        conversation_id=conversation_id,
        role="user",
        content=message.content
    )
    db.add(user_message)
    db.commit()

    # Get document context if available
    document_text = ""
    if conversation.document_id:
        document = db.query(models.Document).filter(
            models.Document.id == conversation.document_id
        ).first()
        if document and document.extracted_text:
            document_text = document.extracted_text

    # Get conversation history
    messages = db.query(models.Message).filter(
        models.Message.conversation_id == conversation_id
    ).order_by(models.Message.timestamp).all()

    conversation_history = [
        {"role": msg.role, "content": msg.content}
        for msg in messages[:-1]  # Exclude the just-added user message
    ]

    # Generate AI response
    try:
        ai_response = await ai_service.answer_question(
            question=message.content,
            document_text=document_text,
            conversation_history=conversation_history
        )
    except Exception as e:
        ai_response = f"I apologize, but I encountered an error processing your question: {str(e)}"

    # Save AI message
    assistant_message = models.Message(
        conversation_id=conversation_id,
        role="assistant",
        content=ai_response
    )
    db.add(assistant_message)

    # Update conversation timestamp
    conversation.updated_at = datetime.now(UTC)
    db.commit()
    db.refresh(assistant_message)

    return assistant_message

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main_v2:app", host="0.0.0.0", port=8000, reload=True)


# Semantic Search Endpoints
@app.post("/api/documents/search")
async def search_documents(
    query: str,
    top_k: int = 5,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Search documents using semantic similarity.
    Returns the most relevant document chunks based on the query.
    """
    if not query or len(query.strip()) < 3:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Query must be at least 3 characters"
        )
    
    try:
        # Import ML functions (lazy import to avoid startup delays)
        from ml.embeddings import generate_embeddings
        import numpy as np
        
        # Generate query embedding
        query_embedding = generate_embeddings([query])[0]
        
        # Get all document chunks with embeddings for this user
        chunks = db.query(models.DocumentChunk).join(
            models.Document
        ).filter(
            models.Document.user_id == current_user.id,
            models.DocumentChunk.embedding.isnot(None)
        ).all()
        
        if not chunks:
            return {
                "results": [],
                "count": 0,
                "message": "No documents with embeddings found. Upload some documents first."
            }
        
        # Convert stored embeddings back to numpy arrays and calculate similarities
        similarities = []
        for chunk in chunks:
            chunk_embedding = np.frombuffer(chunk.embedding, dtype=np.float32)
            similarity = float(np.dot(query_embedding, chunk_embedding))
            similarities.append((chunk, similarity))
        
        # Sort by similarity (highest first) and get top_k
        similarities.sort(key=lambda x: x[1], reverse=True)
        top_results = similarities[:min(top_k, len(similarities))]
        
        # Format results
        results = []
        for chunk, similarity in top_results:
            # Get document info
            document = db.query(models.Document).filter(
                models.Document.id == chunk.document_id
            ).first()
            
            results.append({
                "chunk_id": chunk.id,
                "document_id": chunk.document_id,
                "document_name": document.filename if document else "Unknown",
                "page_number": chunk.page_number,
                "text": chunk.text,
                "similarity": similarity,
                "upload_date": document.upload_date.isoformat() if document else None
            })
        
        return {
            "results": results,
            "count": len(results),
            "query": query
        }
        
    except Exception as e:
        print(f"Search error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Search failed: {str(e)}"
        )


@app.post("/api/documents/{document_id}/process")
async def process_document_embeddings(
    document_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Process a document to extract text, create chunks, and generate embeddings.
    This can be called after upload or to reprocess existing documents.
    """
    # Get document
    document = db.query(models.Document).filter(
        models.Document.id == document_id,
        models.Document.user_id == current_user.id
    ).first()
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    try:
        # Import ML functions
        from ml.pdf_processor import extract_text_from_pdf
        from ml.text_chunker import create_smart_chunks
        from ml.embeddings import generate_embeddings
        import numpy as np
        
        # Read PDF file
        with open(document.file_path, 'rb') as f:
            pdf_content = f.read()
        
        # Extract text from PDF
        import pymupdf
        pdf_doc = pymupdf.open(stream=pdf_content, filetype="pdf")
        pages = []
        full_text = ""
        
        for page_num in range(len(pdf_doc)):
            page = pdf_doc[page_num]
            text = page.get_text()
            pages.append({"page": page_num + 1, "text": text})
            full_text += text + "\n"
        
        pdf_doc.close()
        
        # Update document with extracted text
        document.extracted_text = full_text
        document.pages = len(pages)
        
        # Create chunks
        chunks = create_smart_chunks(pages, chunk_size=1000, overlap=150)
        
        # Delete existing chunks for this document
        db.query(models.DocumentChunk).filter(
            models.DocumentChunk.document_id == document_id
        ).delete()
        
        # Generate embeddings for all chunks (batch processing)
        chunk_texts = [chunk['text'] for chunk in chunks]
        embeddings = generate_embeddings(chunk_texts)
        
        # Save chunks with embeddings to database
        for i, chunk in enumerate(chunks):
            embedding_bytes = embeddings[i].astype(np.float32).tobytes()
            
            db_chunk = models.DocumentChunk(
                document_id=document_id,
                chunk_id=chunk['chunk_id'],
                page_number=chunk['page'],
                text=chunk['text'],
                embedding=embedding_bytes,
                start_char=chunk.get('start_char'),
                end_char=chunk.get('end_char')
            )
            db.add(db_chunk)
        
        # Update document status
        document.status = "ready"
        db.commit()
        
        return {
            "message": "Document processed successfully",
            "document_id": document_id,
            "pages": len(pages),
            "chunks": len(chunks),
            "status": "ready"
        }
        
    except Exception as e:
        document.status = "error"
        db.commit()
        print(f"Processing error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process document: {str(e)}"
        )


@app.get("/api/documents/{document_id}/chunks")
async def get_document_chunks(
    document_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all chunks for a specific document.
    """
    # Verify document ownership
    document = db.query(models.Document).filter(
        models.Document.id == document_id,
        models.Document.user_id == current_user.id
    ).first()
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    # Get chunks
    chunks = db.query(models.DocumentChunk).filter(
        models.DocumentChunk.document_id == document_id
    ).order_by(models.DocumentChunk.chunk_id).all()
    
    return {
        "document_id": document_id,
        "document_name": document.filename,
        "chunks": [
            {
                "chunk_id": chunk.chunk_id,
                "page_number": chunk.page_number,
                "text": chunk.text,
                "has_embedding": chunk.embedding is not None
            }
            for chunk in chunks
        ],
        "count": len(chunks)
    }
