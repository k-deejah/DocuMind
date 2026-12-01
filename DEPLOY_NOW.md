# 🚀 Deploy DocuMind in 10 Minutes

## Quick Deploy: Vercel (Frontend) + Railway (Backend)

### Step 1: Deploy Frontend to Vercel (3 minutes) ⚡

#### Option A: Using GitHub (Recommended)

1. **Push your code to GitHub** (if not already done):
   ```bash
   git add .
   git commit -m "Add deployment configs"
   git push origin master
   ```

2. **Go to Vercel**:
   - Visit: https://vercel.com/new
   - Click "Import Project"
   - Select your GitHub account
   - Choose repository: `k-deejah/DocuMind`

3. **Configure Project**:
   - **Framework Preset**: Vite
   - **Root Directory**: `Frontend/frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

4. **Add Environment Variable**:
   - Click "Environment Variables"
   - Add: `VITE_API_URL` = `https://your-backend-url.railway.app` (you'll get this in Step 2)
   - Click "Deploy"

5. **Your frontend is live!** 🎉
   - URL: `https://documind-xxx.vercel.app`

#### Option B: Using Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Navigate to frontend
cd Frontend/frontend

# Login to Vercel
vercel login

# Deploy
vercel

# For production deployment
vercel --prod
```

---

### Step 2: Deploy Backend to Railway (5 minutes) 🚂

#### Option A: Using Railway Dashboard (Easiest)

1. **Sign up at Railway**:
   - Visit: https://railway.app
   - Click "Login with GitHub"

2. **Create New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose: `k-deejah/DocuMind`

3. **Configure Service**:
   - **Root Directory**: Leave empty (it will auto-detect Backend/)
   - **Start Command**: `cd Backend && uvicorn main_v2:app --host 0.0.0.0 --port $PORT`
   - Or it may auto-detect from `Procfile`

4. **Add Environment Variables** (Optional):
   - `DATABASE_URL`: (Railway will provide PostgreSQL if you add it)
   - `SECRET_KEY`: Generate a random secret
   - `OPENAI_API_KEY`: (optional, for AI features)

5. **Generate Domain**:
   - Go to Settings > Networking
   - Click "Generate Domain"
   - You'll get: `https://documind-production-xxxx.up.railway.app`

6. **Copy the Railway URL** for Step 3

#### Option B: Using Railway CLI

```bash
# Install Railway CLI
npm install -g @railway/cli

# Navigate to backend
cd Backend

# Login
railway login

# Initialize project
railway init

# Deploy
railway up

# Generate domain
railway domain

# Your backend is live!
```

---

### Step 3: Connect Frontend to Backend (1 minute) 🔗

1. **Go back to Vercel Dashboard**
2. **Select your project**: `documind-frontend`
3. **Go to Settings > Environment Variables**
4. **Update VITE_API_URL**:
   - Value: `https://documind-production-xxxx.up.railway.app` (your Railway URL)
5. **Redeploy**:
   - Go to Deployments
   - Click "..." on latest deployment
   - Click "Redeploy"

✅ **Done! Your app is live!**

---

## 🎯 Your Live URLs

- **Frontend**: https://documind-xxx.vercel.app
- **Backend API**: https://documind-production-xxxx.up.railway.app
- **API Docs**: https://documind-production-xxxx.up.railway.app/docs

---

## Alternative: Render.com for Backend

If Railway doesn't work, use Render.com:

### Deploy to Render (5 minutes)

1. **Go to Render**: https://render.com
2. **New > Web Service**
3. **Connect GitHub repo**: `k-deejah/DocuMind`
4. **Configure**:
   - **Name**: documind-backend
   - **Root Directory**: `Backend`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main_v2:app --host 0.0.0.0 --port $PORT`
5. **Create Web Service**

**Your backend URL**: `https://documind-backend.onrender.com`

---

## Troubleshooting

### Frontend build fails on Vercel
**Issue**: Module not found  
**Fix**: Make sure you're in `Frontend/frontend` directory

### Backend build fails on Railway
**Issue**: Dependencies too large  
**Fix**: Railway supports large dependencies, just wait longer (5-10 min first deploy)

### CORS errors
**Issue**: Frontend can't connect to backend  
**Fix**: 
1. Check backend has CORS middleware
2. Make sure VITE_API_URL is set correctly
3. Verify backend is running: visit `/docs` endpoint

### Database errors
**Issue**: SQLite errors on Railway  
**Fix**:
1. Add PostgreSQL database in Railway
2. Railway will set `DATABASE_URL` automatically
3. Update your code to use `DATABASE_URL` env var

---

## Cost Breakdown

| Service | Plan | Cost |
|---------|------|------|
| **Vercel** (Frontend) | Hobby | $0/month |
| **Railway** (Backend) | Free tier | $0/month (500 hours) |
| **Total** | | **$0/month** ✅ |

After free tier:
- Railway: $5/month per service
- Vercel: Free forever for hobby projects

---

## Post-Deployment Checklist

- [ ] Frontend loads at Vercel URL
- [ ] Backend API docs work at Railway URL `/docs`
- [ ] Can register/login on frontend
- [ ] Can upload PDF document
- [ ] Can search documents
- [ ] Check logs for errors:
  - Vercel: `vercel logs`
  - Railway: Check dashboard logs

---

## Custom Domain (Optional)

### Add custom domain to Vercel:
1. Go to Project Settings > Domains
2. Add your domain: `documind.com`
3. Update DNS records as instructed
4. SSL certificate auto-generated

### Add custom domain to Railway:
1. Go to Settings > Networking > Custom Domains
2. Add domain: `api.documind.com`
3. Update DNS CNAME record
4. SSL auto-configured

---

## Monitoring

### Vercel Analytics (Free)
- Go to Project > Analytics
- See page views, performance, etc.

### Railway Metrics (Free)
- Go to Project > Metrics
- See CPU, memory, requests

---

## Rollback if Issues

### Vercel:
```bash
vercel rollback
```
Or use dashboard > Deployments > Previous deployment > Promote to Production

### Railway:
- Dashboard > Deployments
- Click on working deployment
- Click "Redeploy"

---

## 🎉 Success!

Your DocuMind app is now live and accessible from anywhere!

**Share your app**:
- Frontend: `https://documind-xxx.vercel.app`
- Try uploading a PDF and searching!

**Next Steps**:
1. Add custom domain
2. Set up monitoring
3. Add more features
4. Share with users!
