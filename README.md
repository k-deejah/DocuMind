# DocuMind - AI-Powered Document Research Assistant

Transform how you work with documents using AI-powered insights and intelligent search.

## 🚀 Quick Start

### Prerequisites

- **Frontend**: Node.js 18+ and npm
- **Backend**: Python 3.11+ and pip

### Local Development

#### Backend Setup

```bash
cd Backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Run the server
python main.py
```

Backend will be available at `http://localhost:8000`

#### Frontend Setup

```bash
cd Frontend/frontend

# Install dependencies
npm install

# Create .env file
copy .env.example .env

# Run development server
npm run dev
```

Frontend will be available at `http://localhost:5173`

### Using Docker Compose

```bash
# Build and run both services
docker-compose up

# Run in detached mode
docker-compose up -d

# Stop services
docker-compose down
```

## 📁 Project Structure

```
DocuMind/
├── Backend/                 # FastAPI backend
│   ├── main.py             # Main application file
│   ├── requirements.txt    # Python dependencies
│   ├── .env.example        # Environment variables template
│   └── Dockerfile          # Backend Docker configuration
│
├── Frontend/
│   └── frontend/           # React + TypeScript frontend
│       ├── src/
│       │   ├── components/ # Reusable components
│       │   ├── contexts/   # React contexts (Auth)
│       │   ├── pages/      # Page components
│       │   ├── services/   # API service layer
│       │   ├── App.tsx     # Main app component
│       │   └── main.tsx    # Entry point
│       ├── public/         # Static assets
│       ├── .env.example    # Frontend environment variables
│       ├── Dockerfile      # Frontend Docker configuration
│       └── package.json    # Node dependencies
│
├── docker-compose.yml      # Docker Compose configuration
└── README.md               # This file
```

## 🔧 Configuration

### Backend Environment Variables

Create `Backend/.env`:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./documind.db
FRONTEND_URL=http://localhost:5173
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend Environment Variables

Create `Frontend/frontend/.env`:

```env
VITE_API_URL=http://localhost:8000
```

## 📚 API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication:

1. Register: `POST /api/auth/register`
2. Login: `POST /api/auth/login`
3. Use the returned token in the `Authorization` header: `Bearer <token>`

## 🚢 Deployment

### Frontend Deployment

#### Vercel
1. Install Vercel CLI: `npm i -g vercel`
2. Run: `vercel` in the frontend directory
3. Follow the prompts

#### Netlify
1. Install Netlify CLI: `npm i -g netlify-cli`
2. Run: `netlify deploy` in the frontend directory
3. Follow the prompts

### Backend Deployment

#### Render / Railway / Fly.io
1. Connect your GitHub repository
2. Select the `Backend` directory
3. Set environment variables
4. Deploy

#### Docker
```bash
# Build image
docker build -t documind-backend ./Backend

# Run container
docker run -p 8000:8000 \
  -e SECRET_KEY=your-secret-key \
  documind-backend
```

## 🧪 Testing

```bash
# Backend tests
cd Backend
pytest

# Frontend tests
cd Frontend/frontend
npm run test
```

## 📝 Features

- ✅ JWT Authentication
- ✅ Document Upload (PDF)
- ✅ AI-Powered Document Analysis
- ✅ Intelligent Search
- ✅ Conversation Management
- ✅ Citation Tracking
- ✅ Multi-page Application (Landing, About, Pricing, Contact)
- ✅ Responsive Design
- ✅ Docker Support

## 🛠️ Tech Stack

### Frontend
- React 19
- TypeScript
- Vite
- React Router
- Custom CSS (no framework dependencies)

### Backend
- FastAPI
- PyJWT (Authentication)
- PyMuPDF (PDF Processing)
- Uvicorn (ASGI Server)

## 📄 License

Copyright © 2026 DocuMind. All rights reserved.

## 🤝 Support

For support, email support@documind.com or visit our [Contact Page](http://localhost:5173/contact).
