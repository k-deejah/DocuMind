# DocuMind Deployment Guide

## 🚨 Important: Backend ML Limitations on Vercel

**Vercel is NOT suitable for the ML backend** because:
- ❌ 250MB serverless function limit (our ML dependencies are ~2GB)
- ❌ 1GB memory limit (ML models need 2-4GB)
- ❌ 10-second timeout (model loading takes 5-10 seconds)
- ❌ No persistent storage for uploaded PDFs

**Recommended Architecture:**
- ✅ **Frontend**: Deploy on Vercel (fast, free, global CDN)
- ✅ **Backend**: Deploy on Railway, Render, or DigitalOcean

---

## Option 1: Frontend on Vercel + Backend Elsewhere (Recommended) ⭐

### Step 1: Deploy Frontend to Vercel

#### A. Using Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Navigate to frontend
cd Frontend/frontend

# Deploy
vercel

# Follow prompts:
# - Set up and deploy? Yes
# - Which scope? (your account)
# - Link to existing project? No
# - Project name? documind-frontend
# - Directory? ./
# - Override settings? No
```

#### B. Using Vercel Dashboard

1. Go to https://vercel.com/new
2. Import your GitHub repository: `k-deejah/DocuMind`
3. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: `Frontend/frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
   - **Install Command**: `npm install`

4. Add Environment Variable:
   - **Key**: `VITE_API_URL`
   - **Value**: `https://your-backend-url.com`

5. Click "Deploy"

### Step 2: Deploy Backend to Railway (Free Tier Available)

#### Railway Deployment

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Navigate to backend
cd Backend

# Initialize
railway init

# Deploy
railway up

# Add environment variables
railway variables set PYTHON_VERSION=3.13
railway variables set PORT=8000
```

#### Create `railway.json`:
```json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uvicorn main_v2:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

**Railway URL**: Your backend will be at `https://your-app.railway.app`

### Step 3: Connect Frontend to Backend

Update your frontend environment variable on Vercel:
- **Key**: `VITE_API_URL`
- **Value**: `https://your-app.railway.app`

Redeploy frontend: `vercel --prod`

---

## Option 2: Alternative Backend Hosts

### A. Render.com (Recommended for ML)

**Pros:**
- ✅ Generous free tier (750 hours/month)
- ✅ Auto-deploy from GitHub
- ✅ Handles large dependencies
- ✅ Persistent disk storage

**Steps:**
1. Go to https://render.com
2. New > Web Service
3. Connect GitHub repo: `k-deejah/DocuMind`
4. Configure:
   - **Name**: documind-backend
   - **Root Directory**: Backend
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main_v2:app --host 0.0.0.0 --port $PORT`
5. Add Environment Variables (if needed)
6. Create Web Service

**URL**: `https://documind-backend.onrender.com`

### B. DigitalOcean App Platform

**Pros:**
- ✅ $5/month starter tier
- ✅ Auto-scaling
- ✅ Built-in databases

**Steps:**
1. Go to https://cloud.digitalocean.com/apps
2. Create App > GitHub
3. Select repository: `k-deejah/DocuMind`
4. Configure:
   - **Source Directory**: Backend
   - **Type**: Web Service
   - **Build Command**: `pip install -r requirements.txt`
   - **Run Command**: `gunicorn -w 4 -k uvicorn.workers.UvicornWorker main_v2:app`
5. Add SQLite or PostgreSQL database
6. Deploy

### C. Fly.io

**Pros:**
- ✅ Free tier: 3 small VMs
- ✅ Global edge deployment
- ✅ Persistent volumes

**Steps:**
```bash
# Install Fly CLI
curl -L https://fly.io/install.sh | sh

# Navigate to backend
cd Backend

# Launch app
fly launch

# Deploy
fly deploy
```

---

## Option 3: Lightweight Backend on Vercel (Limited Features)

If you must use Vercel for backend, you need to:
1. Remove sentence-transformers and FAISS
2. Use external embedding APIs (OpenAI, Cohere, or Hugging Face Inference API)
3. Remove PDF processing (use external service)

### Create `Backend/api/index.py` for Vercel:

```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum
import httpx
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Use external embedding API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

@app.get("/")
def home():
    return {"message": "DocuMind Lightweight API"}

@app.post("/search")
async def search(query: str):
    # Use OpenAI embeddings API
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://api.openai.com/v1/embeddings",
            headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
            json={"input": query, "model": "text-embedding-3-small"}
        )
        # Process and return results
        return response.json()

handler = Mangum(app)
```

### Create `Backend/vercel.json`:
```json
{
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "api/index.py"
    }
  ]
}
```

**Limitations:**
- ❌ No local ML models (must use paid APIs)
- ❌ No PDF processing
- ❌ Higher latency
- ❌ API costs for embeddings

---

## Recommended Deployment Strategy ⭐

```
┌─────────────────────────────────────────┐
│          USER'S BROWSER                 │
└─────────────────────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────┐
│   VERCEL (Frontend - React/Vite)        │
│   - Global CDN                          │
│   - Instant page loads                  │
│   - $0/month                            │
│   URL: documind.vercel.app              │
└─────────────────────────────────────────┘
                 │
                 ↓ API calls
┌─────────────────────────────────────────┐
│   RAILWAY/RENDER (Backend - FastAPI)    │
│   - Full ML stack                       │
│   - sentence-transformers + FAISS       │
│   - PDF processing                      │
│   - $0-5/month                          │
│   URL: documind.railway.app             │
└─────────────────────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────┐
│   DATABASE (SQLite/PostgreSQL)          │
│   - User data                           │
│   - Document metadata                   │
│   - Embeddings                          │
└─────────────────────────────────────────┘
```

---

## Quick Start: Deploy Now

### 1. Frontend to Vercel (5 minutes)

```bash
cd Frontend/frontend
vercel
```

### 2. Backend to Railway (5 minutes)

```bash
cd Backend
railway init
railway up
```

### 3. Connect them (1 minute)

Add environment variable on Vercel:
```
VITE_API_URL=https://your-app.railway.app
```

---

## Cost Comparison

| Service | Frontend | Backend | Total/Month |
|---------|----------|---------|-------------|
| **Vercel + Railway** | Free | Free | $0 |
| **Vercel + Render** | Free | Free | $0 |
| **Vercel + DigitalOcean** | Free | $5 | $5 |
| **All Vercel (limited)** | Free | Free | $0 + API costs |

---

## Environment Variables

### Frontend (.env)
```
VITE_API_URL=https://your-backend-url.com
```

### Backend (.env)
```
DATABASE_URL=postgresql://...  # For production
SECRET_KEY=your-secret-key-here
OPENAI_API_KEY=sk-...  # Optional
```

---

## Troubleshooting

### "Module not found" on Vercel
- Make sure `requirements.txt` includes all dependencies
- Check Python version matches (3.13)

### "Memory limit exceeded"
- Use Railway/Render instead of Vercel for backend
- They support larger memory limits

### "Build timeout"
- Increase timeout in Railway settings
- Or use Docker deployment for faster builds

### CORS errors
- Make sure backend has CORS middleware configured
- Add your Vercel frontend URL to `allow_origins`

---

## Next Steps

1. ✅ Deploy frontend to Vercel (5 min)
2. ✅ Deploy backend to Railway (5 min)  
3. ✅ Connect them with environment variables
4. ✅ Test the live application
5. ✅ Set up custom domain (optional)

**Need help?** Check the logs:
- Vercel: `vercel logs`
- Railway: `railway logs`
