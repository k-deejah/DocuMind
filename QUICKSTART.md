# DocuMind v2.0 - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.8+
- Node.js 18+
- (Optional) OpenAI or Anthropic API key for AI features

---

## Backend Setup (2 minutes)

```bash
# 1. Navigate to backend
cd DocuMind/Backend

# 2. Install dependencies (if not already done)
pip install -r requirements.txt

# 3. Copy and configure environment
copy .env.example .env

# 4. Edit .env and set (optional but recommended):
#    - SECRET_KEY=your-random-secret-string
#    - OPENAI_API_KEY=sk-proj-your-key (for AI features)

# 5. Initialize database (creates documind.db)
python init_db.py

# 6. Start the server
python main_v2.py
```

✅ Backend running at: **http://localhost:8000**  
📚 API docs at: **http://localhost:8000/docs**

---

## Frontend Setup (2 minutes)

```bash
# 1. Navigate to frontend (in a NEW terminal)
cd Frontend/frontend

# 2. Install dependencies (if not already done)
npm install

# 3. Copy environment file
copy .env.example .env

# 4. Start development server
npm run dev
```

✅ Frontend running at: **http://localhost:5173**

---

## First Use (1 minute)

1. **Open** `http://localhost:5173`
2. **Click** "Sign Up" → Create account
3. **Upload** a PDF document
4. **Ask** questions about your document!

---

## Configuration Options

### Basic Setup (No AI)
Works immediately! Upload documents, view them, but AI Q&A won't work yet.

```env
# .env
DATABASE_URL=sqlite:///./documind.db
STORAGE_TYPE=local
```

### With OpenAI (Recommended)
Get API key from: https://platform.openai.com/api-keys

```env
# .env
AI_PROVIDER=openai
OPENAI_API_KEY=sk-proj-xxxxx
AI_MODEL=gpt-4o-mini
```

### With Anthropic Claude
Get API key from: https://console.anthropic.com/

```env
# .env
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-xxxxx
AI_MODEL=claude-3-5-sonnet-20241022
```

### Production Database (PostgreSQL)
```env
# .env
DATABASE_URL=postgresql://user:password@localhost/documind
```

### Cloud Storage (AWS S3)
```env
# .env
STORAGE_TYPE=s3
S3_BUCKET=your-bucket-name
S3_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
```

---

## Troubleshooting

### "Module not found" errors
```bash
cd DocuMind/Backend
pip install -r requirements.txt
```

### "Database not found"
```bash
cd DocuMind/Backend
python init_db.py
```

### AI not responding
1. Check your API key in `.env`
2. Restart backend: Ctrl+C then `python main_v2.py`
3. Check you have credits/quota in your AI account

### Port already in use
```bash
# Backend (change port)
uvicorn main_v2:app --port 8001

# Frontend (change port)
npm run dev -- --port 5174
```

---

## Quick Commands

### Reset Database
```bash
cd DocuMind/Backend
rm documind.db
python init_db.py
```

### View Logs
Backend logs appear in the terminal running `python main_v2.py`

### Test API
```bash
# Health check
curl http://localhost:8000/health

# Register user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","full_name":"Test User","password":"password123"}'
```

---

## File Structure

```
DocuMind/
├── Backend/
│   ├── main_v2.py          ← Main API (use this one!)
│   ├── database.py          ← DB configuration
│   ├── models.py            ← Data models
│   ├── init_db.py           ← Database setup
│   ├── documind.db          ← SQLite database (created)
│   ├── .env                 ← Your configuration
│   └── uploads/             ← Uploaded files (created)
│
└── Frontend/
    └── frontend/
        ├── src/             ← React code
        └── .env             ← Frontend config
```

---

## Next Steps

1. ✅ **Test basic features**: Upload, view, delete documents
2. ✅ **Add AI key**: Enable question answering
3. ✅ **Try conversations**: Ask questions about your docs
4. 📖 **Read full docs**: Check `README_V2.md`
5. 🚀 **Deploy**: See `DEPLOYMENT.md` when ready

---

## Need Help?

- **API Documentation**: http://localhost:8000/docs
- **Full README**: `README_V2.md`
- **Deployment Guide**: `DEPLOYMENT.md`
- **Issues**: Check backend terminal for error messages

---

**Version**: 2.0.0  
**Status**: Production Ready ✅
