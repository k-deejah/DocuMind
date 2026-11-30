# DocuMind v2.0 - AI-Powered Document Research Assistant

A production-ready, full-stack application for AI-powered document analysis and research with real database, cloud storage, and AI integration.

## 🚀 Features

- ✅ **User Authentication**: Secure JWT-based authentication with bcrypt
- ✅ **Document Management**: Upload, store, and manage PDF documents
- ✅ **AI-Powered Q&A**: Ask questions about your documents using OpenAI GPT or Anthropic Claude
- ✅ **Real Database**: SQLAlchemy ORM with SQLite (dev) or PostgreSQL (production)
- ✅ **Cloud Storage**: Support for local filesystem and AWS S3 storage
- ✅ **Conversation History**: Track and manage all document conversations
- ✅ **Modern UI**: React + TypeScript with custom CSS design
- ✅ **Production Ready**: Docker support, deployment configs, environment management

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 18 or higher
- npm or yarn
- (Optional) PostgreSQL for production database
- (Optional) AWS account for S3 storage
- OpenAI API key OR Anthropic API key for AI features

## 🛠️ Quick Start

### 1. Backend Setup

```bash
cd DocuMind/Backend

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment
copy .env.example .env  # Windows
# Edit .env and add your API keys

# Initialize database
python init_db.py

# Start server (use main_v2.py for full features)
python main_v2.py
```

Backend runs at: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

### 2. Frontend Setup

```bash
cd Frontend/frontend

# Install dependencies
npm install

# Copy and configure environment
copy .env.example .env  # Windows

# Start development server
npm run dev
```

Frontend runs at: `http://localhost:5173`

## 🔑 Environment Configuration

### Backend (.env)

**Required Settings:**
```env
SECRET_KEY=your-random-secret-key-change-this
DATABASE_URL=sqlite:///./documind.db
```

**AI Provider (choose one):**
```env
AI_PROVIDER=openai
OPENAI_API_KEY=sk-proj-...
AI_MODEL=gpt-4o-mini
```

OR

```env
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-...
AI_MODEL=claude-3-5-sonnet-20241022
```

**Storage Options:**
```env
# Local storage (default)
STORAGE_TYPE=local
LOCAL_UPLOAD_DIR=./uploads

# OR AWS S3
STORAGE_TYPE=s3
S3_BUCKET=your-bucket-name
S3_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
```

### Frontend (.env)

```env
VITE_API_URL=http://localhost:8000
```

## 📊 Database Setup

### Development (SQLite)
Default configuration - no setup needed! Database file is created automatically.

### Production (PostgreSQL)

1. Create database:
```sql
CREATE DATABASE documind;
CREATE USER documind_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE documind TO documind_user;
```

2. Update .env:
```env
DATABASE_URL=postgresql://documind_user:your_password@localhost/documind
```

3. Initialize:
```bash
python init_db.py
```

## 🎯 Usage Guide

1. **Register**: Create an account at `http://localhost:5173`
2. **Upload**: Upload a PDF document (max 20MB)
3. **Ask**: Start asking questions about your document
4. **Converse**: Continue the conversation with context awareness

## 📚 API Endpoints

### Authentication
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - Login (returns JWT token)
- `GET /api/auth/me` - Get current user info

### Documents
- `POST /api/documents/upload` - Upload PDF
- `GET /api/documents` - List all documents
- `GET /api/documents/{id}` - Get document details
- `DELETE /api/documents/{id}` - Delete document

### Conversations
- `POST /api/conversations` - Start new conversation
- `GET /api/conversations` - List conversations
- `POST /api/conversations/{id}/messages` - Send message & get AI response

## 🤖 AI Models

### OpenAI Models
- `gpt-4o-mini` - Fast, cost-effective (recommended)
- `gpt-4o` - Best quality
- `gpt-4-turbo` - Balanced performance

### Anthropic Models
- `claude-3-5-sonnet-20241022` - Latest, best (recommended)
- `claude-3-opus-20240229` - Highest quality

## 🚀 Deployment

### Vercel (Frontend)

```bash
cd Frontend/frontend
npm run build
# Deploy dist/ folder to Vercel
```

Or use the included `vercel.json` configuration.

### Railway/Render (Backend)

1. Connect your repository
2. Set environment variables
3. Use build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main_v2:app --host 0.0.0.0 --port $PORT`

### Docker

```bash
# Build and run with docker-compose
docker-compose up -d

# Or build individually
cd Backend
docker build -t documind-api .
docker run -p 8000:8000 documind-api

cd ../Frontend/frontend
docker build -t documind-frontend .
docker run -p 80:80 documind-frontend
```

## 🏗️ Project Structure

```
DocuMind/
├── Backend/
│   ├── main_v2.py              # Main API with database
│   ├── database.py             # Database configuration
│   ├── models.py               # SQLAlchemy models
│   ├── init_db.py              # Database initialization
│   ├── services/
│   │   ├── storage.py          # File storage (local/S3)
│   │   └── ai_service.py       # AI integration
│   ├── requirements.txt
│   ├── .env.example
│   └── Dockerfile
├── Frontend/
│   └── frontend/
│       ├── src/
│       │   ├── pages/          # React pages
│       │   ├── services/       # API client
│       │   ├── contexts/       # React contexts
│       │   └── App.tsx
│       ├── .env.example
│       └── Dockerfile
├── docker-compose.yml
├── README_V2.md
└── DEPLOYMENT.md
```

## 🔧 Development

### Run Tests
```bash
# Backend tests (when added)
cd Backend
pytest

# Frontend tests
cd Frontend/frontend
npm test
```

### Database Migrations

Using Alembic for schema changes:

```bash
cd Backend

# Create migration
alembic revision --autogenerate -m "description"

# Apply migration
alembic upgrade head
```

## 🛡️ Security

- JWT tokens with expiration
- Bcrypt password hashing
- CORS configuration
- File type validation
- File size limits
- SQL injection protection (SQLAlchemy ORM)

## 📝 License

MIT License - See LICENSE file for details

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📧 Support

For issues and questions, please open a GitHub issue.

---

**Version**: 2.0.0  
**Last Updated**: 2024  
**Status**: Production Ready ✅
