from fastapi import FastAPI, HTTPException, Depends, status, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
import pymupdf
import os
from pathlib import Path

# Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Initialize FastAPI
app = FastAPI(
    title="DocuMind API",
    description="AI-Powered Document Research Assistant",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Data Models
class User(BaseModel):
    email: EmailStr
    full_name: str
    hashed_password: str
    created_at: datetime = datetime.utcnow()
    is_active: bool = True

class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class Document(BaseModel):
    id: str
    user_email: str
    filename: str
    file_size: int
    pages: int
    upload_date: datetime
    status: str  # "processing", "ready", "error"

class Message(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = datetime.utcnow()

class Conversation(BaseModel):
    id: str
    user_email: str
    document_id: str
    title: str
    messages: List[Message]
    created_at: datetime = datetime.utcnow()

# In-memory storage (replace with database in production)
users_db = {}
documents_db = {}
conversations_db = {}

# Utility Functions
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)):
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
        token_data = TokenData(email=email)
    except jwt.PyJWTError:
        raise credentials_exception
    user = users_db.get(token_data.email)
    if user is None:
        raise credentials_exception
    return user

# API Routes

@app.get("/")
async def root():
    return {
        "message": "DocuMind API",
        "version": "1.0.0",
        "status": "active"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Authentication Routes

@app.post("/api/auth/register", response_model=Token)
async def register(user: UserCreate):
    if user.email in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    hashed_password = get_password_hash(user.password)
    user_data = User(
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password
    )
    users_db[user.email] = user_data
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/auth/login", response_model=Token)
async def login(user: UserLogin):
    user_data = users_db.get(user.email)
    if not user_data or not verify_password(user.password, user_data.hashed_password):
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

@app.get("/api/auth/me")
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    return {
        "email": current_user.email,
        "full_name": current_user.full_name,
        "created_at": current_user.created_at,
        "is_active": current_user.is_active
    }

# Document Routes

@app.post("/api/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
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
        pdf_document = pymupdf.open(stream=content, filetype="pdf")
        page_count = len(pdf_document)
        pdf_document.close()
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to process PDF: {str(e)}"
        )
    
    # Create document record
    document_id = f"doc_{len(documents_db) + 1}"
    document = Document(
        id=document_id,
        user_email=current_user.email,
        filename=file.filename,
        file_size=file_size,
        pages=page_count,
        upload_date=datetime.utcnow(),
        status="ready"
    )
    documents_db[document_id] = document
    
    return {
        "id": document_id,
        "filename": file.filename,
        "pages": page_count,
        "status": "ready",
        "message": "Document uploaded successfully"
    }

@app.get("/api/documents")
async def get_documents(current_user: User = Depends(get_current_user)):
    user_documents = [
        doc for doc in documents_db.values()
        if doc.user_email == current_user.email
    ]
    return {
        "documents": user_documents,
        "count": len(user_documents)
    }

@app.get("/api/documents/{document_id}")
async def get_document(
    document_id: str,
    current_user: User = Depends(get_current_user)
):
    document = documents_db.get(document_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    if document.user_email != current_user.email:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return document

@app.delete("/api/documents/{document_id}")
async def delete_document(
    document_id: str,
    current_user: User = Depends(get_current_user)
):
    document = documents_db.get(document_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    if document.user_email != current_user.email:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    del documents_db[document_id]
    return {"message": "Document deleted successfully"}

# Conversation Routes

@app.post("/api/conversations")
async def create_conversation(
    document_id: str,
    title: str,
    current_user: User = Depends(get_current_user)
):
    conversation_id = f"conv_{len(conversations_db) + 1}"
    conversation = Conversation(
        id=conversation_id,
        user_email=current_user.email,
        document_id=document_id,
        title=title,
        messages=[]
    )
    conversations_db[conversation_id] = conversation
    return conversation

@app.get("/api/conversations")
async def get_conversations(current_user: User = Depends(get_current_user)):
    user_conversations = [
        conv for conv in conversations_db.values()
        if conv.user_email == current_user.email
    ]
    return {
        "conversations": user_conversations,
        "count": len(user_conversations)
    }

@app.post("/api/conversations/{conversation_id}/messages")
async def add_message(
    conversation_id: str,
    content: str,
    current_user: User = Depends(get_current_user)
):
    conversation = conversations_db.get(conversation_id)
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )
    
    if conversation.user_email != current_user.email:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    # Add user message
    user_message = Message(role="user", content=content)
    conversation.messages.append(user_message)
    
    # Generate AI response (placeholder - integrate with your AI model)
    ai_response = Message(
        role="assistant",
        content="This is a placeholder response. Integrate with your AI model for real responses."
    )
    conversation.messages.append(ai_response)
    
    return {
        "conversation_id": conversation_id,
        "messages": conversation.messages
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

