# DocuMind Deployment Guide

This guide covers deploying DocuMind to production environments.

## 🚀 Quick Deploy Options

### Option 1: Vercel (Frontend) + Render (Backend)

**Frontend on Vercel:**
1. Push code to GitHub
2. Visit [vercel.com](https://vercel.com)
3. Click "Import Project"
4. Select your repository
5. Set build settings:
   - Framework: Vite
   - Root Directory: `Frontend/frontend`
   - Build Command: `npm run build`
   - Output Directory: `dist`
6. Add environment variable:
   - `VITE_API_URL`: Your backend URL (e.g., `https://your-app.onrender.com`)
7. Deploy!

**Backend on Render:**
1. Visit [render.com](https://render.com)
2. Click "New +" → "Web Service"
3. Connect your repository
4. Set deployment settings:
   - Name: `documind-api`
   - Root Directory: `Backend`
   - Runtime: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables:
   - `SECRET_KEY`: Generate a secure random string
   - `FRONTEND_URL`: Your Vercel URL
6. Deploy!

### Option 2: Netlify (Frontend) + Railway (Backend)

**Frontend on Netlify:**
```bash
cd Frontend/frontend
npm install -g netlify-cli
netlify login
netlify init
netlify deploy --prod
```

**Backend on Railway:**
1. Visit [railway.app](https://railway.app)
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Set root directory: `Backend`
5. Add environment variables
6. Deploy automatically on push

### Option 3: Docker (Any Platform)

```bash
# Build and push images
docker build -t your-registry/documind-frontend:latest ./Frontend/frontend
docker build -t your-registry/documind-backend:latest ./Backend

docker push your-registry/documind-frontend:latest
docker push your-registry/documind-backend:latest

# Deploy using docker-compose
docker-compose -f docker-compose.prod.yml up -d
```

## 🔧 Environment Variables

### Backend (.env)
```env
SECRET_KEY=<generate-with-openssl-rand-hex-32>
DATABASE_URL=postgresql://user:pass@host:5432/documind  # or sqlite for testing
FRONTEND_URL=https://your-domain.com
ACCESS_TOKEN_EXPIRE_MINUTES=30
MAX_FILE_SIZE_MB=20
```

### Frontend (.env)
```env
VITE_API_URL=https://api.your-domain.com
```

## 🗄️ Database Setup

### PostgreSQL (Recommended for Production)

1. Create a database:
```sql
CREATE DATABASE documind;
CREATE USER documind_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE documind TO documind_user;
```

2. Update `DATABASE_URL` in backend `.env`:
```env
DATABASE_URL=postgresql://documind_user:secure_password@localhost:5432/documind
```

3. Install PostgreSQL adapter:
```bash
pip install psycopg2-binary sqlalchemy
```

### SQLite (Development Only)
```env
DATABASE_URL=sqlite:///./documind.db
```

## 🔒 Security Checklist

- [ ] Generate strong `SECRET_KEY` (use `openssl rand -hex 32`)
- [ ] Enable HTTPS (use Let's Encrypt or cloud provider SSL)
- [ ] Set CORS origins to your frontend domain only
- [ ] Use environment variables for all secrets
- [ ] Enable rate limiting on API endpoints
- [ ] Set up database backups
- [ ] Configure firewall rules
- [ ] Use strong database passwords
- [ ] Enable API authentication for all protected routes
- [ ] Set up logging and monitoring

## 📊 Monitoring & Logging

### Backend Monitoring

Add to `main.py`:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

### Frontend Error Tracking

Add Sentry:
```bash
npm install @sentry/react
```

```typescript
import * as Sentry from "@sentry/react";

Sentry.init({
  dsn: "your-sentry-dsn",
  environment: import.meta.env.MODE,
});
```

## 🔄 CI/CD Setup

### GitHub Actions

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
          working-directory: ./Frontend/frontend

  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Render
        run: |
          curl -X POST ${{ secrets.RENDER_DEPLOY_HOOK }}
```

## 🌐 Custom Domain Setup

1. **Add Custom Domain:**
   - Vercel: Settings → Domains → Add
   - Render: Settings → Custom Domain

2. **DNS Configuration:**
   ```
   Type    Name              Value
   A       @                 <provider-ip>
   CNAME   www               <your-domain>
   CNAME   api               <backend-url>
   ```

3. **SSL Certificate:**
   - Both Vercel and Render provide automatic SSL
   - For custom hosting, use Let's Encrypt:
     ```bash
     certbot --nginx -d your-domain.com -d www.your-domain.com
     ```

## 🧪 Pre-Deployment Testing

```bash
# Frontend production build test
cd Frontend/frontend
npm run build
npm run preview

# Backend test
cd Backend
pytest

# Load testing
npm install -g autocannon
autocannon -c 100 -d 10 http://localhost:8000/health
```

## 📈 Performance Optimization

### Frontend
- Enable Gzip compression (configured in nginx.conf)
- Use CDN for static assets
- Implement code splitting
- Enable browser caching
- Optimize images

### Backend
- Add Redis for caching
- Implement connection pooling
- Use async database queries
- Add request rate limiting
- Optimize PDF processing

## 🆘 Troubleshooting

### Backend won't start
```bash
# Check logs
tail -f app.log

# Verify dependencies
pip list

# Test database connection
python -c "from sqlalchemy import create_engine; engine = create_engine('your-db-url'); engine.connect()"
```

### Frontend can't connect to backend
1. Check CORS settings in `main.py`
2. Verify `VITE_API_URL` in frontend .env
3. Check network tab in browser dev tools
4. Ensure backend is running and accessible

### 502 Bad Gateway
- Backend not running
- Wrong port configuration
- Firewall blocking requests

## 📞 Support

For deployment issues:
- Documentation: [docs.documind.com](https://docs.documind.com)
- Email: support@documind.com
- Discord: [discord.gg/documind](https://discord.gg/documind)
