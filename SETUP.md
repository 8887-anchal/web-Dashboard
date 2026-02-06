# Setup Guide - Data Visualization Dashboard

## 🎯 Quick Start - Choose Your Method

### ⚡ Method 1: Docker Compose (Fastest - Recommended)

**Requirements:**
- Docker & Docker Compose installed

**Steps:**
```bash
# Navigate to project root
cd path/to/dashboard

# Start all services
docker-compose up --build

# Wait for services to start (2-3 minutes)
```

**Access:**
- 🌐 Frontend: http://localhost:5173
- 📡 Backend API: http://localhost:8000
- 📚 API Docs: http://localhost:8000/docs
- 🗄️ MongoDB: localhost:27017

---

### 🔨 Method 2: Manual Local Setup (Development)

#### Step 1: Install Prerequisites

**Windows:**
```bash
# Python 3.11+ - Download from python.org or use Chocolatey
choco install python nodejs-lts

# Verify installation
python --version
node --version
npm --version
```

**macOS:**
```bash
# Using Homebrew
brew install python@3.11 node
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3.11 python3-pip nodejs npm
```

#### Step 2: Start MongoDB

**Using Docker (Recommended):**
```bash
docker run -d --name dashboard-mongodb \
  -e MONGO_INITDB_ROOT_USERNAME=admin \
  -e MONGO_INITDB_ROOT_PASSWORD=password \
  -p 27017:27017 \
  mongo:7.0
```

**Or Install Locally:**
- Download from https://www.mongodb.com/try/download/community
- Follow installation guide for your OS
- Start MongoDB service

#### Step 3: Setup Backend

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env if needed (default works with local MongoDB)

# Load sample data (optional)
python init_sample_data.py

# Start FastAPI server
uvicorn main:app --reload
```

**✓ Backend running at:** http://localhost:8000

#### Step 4: Setup Frontend (New Terminal)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

**✓ Frontend running at:** http://localhost:5173

---

## 🗂️ Project Structure Explained

```
dashboard/
├── backend/                    # Python FastAPI backend
│   ├── main.py                # API entry point & configuration
│   ├── requirements.txt        # Python dependencies
│   ├── Dockerfile             # Container image
│   ├── init_sample_data.py    # Database seeder
│   ├── .env.example           # Environment template
│   ├── models/
│   │   └── models.py          # Data schemas
│   └── routes/
│       ├── sales.py           # /api/sales endpoints
│       ├── analytics.py       # /api/analytics endpoints
│       └── inventory.py       # /api/inventory endpoints
│
├── frontend/                   # React Vite frontend
│   ├── src/
│   │   ├── main.jsx           # Entry point
│   │   ├── App.jsx            # Main component
│   │   ├── components/
│   │   │   ├── Charts.jsx     # Chart components
│   │   │   └── Layout.jsx     # Header/Footer
│   │   ├── services/
│   │   │   └── api.js         # API client
│   │   └── styles/            # CSS files
│   ├── package.json
│   ├── vite.config.js
│   ├── Dockerfile
│   └── index.html
│
├── docker-compose.yml         # Container orchestration
├── package.json               # Root package info
├── README.md                  # Full documentation
└── SETUP.md                   # This file
```

---

## 📋 API Overview

All endpoints are prefixed with `/api`

### Sales Endpoints
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/sales/` | Get all sales |
| GET | `/sales/monthly?months=12` | Monthly aggregation |
| GET | `/sales/trend?days=30` | Sales trend |
| GET | `/sales/summary` | Statistics |
| POST | `/sales/` | Create record |

### Analytics Endpoints
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/analytics/` | Get all records |
| GET | `/analytics/dashboard` | Dashboard metrics |
| GET | `/analytics/by-metric/{name}` | Filter by metric |
| POST | `/analytics/` | Create record |

### Inventory Endpoints
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/inventory/` | Get all items |
| GET | `/inventory/summary` | By warehouse |
| GET | `/inventory/low-stock?threshold=50` | Low stock items |
| POST | `/inventory/` | Create record |

### Utility
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/health` | API health check |

---

## 🧪 Testing the API

### Option 1: Using cURL

```bash
# Check API health
curl http://localhost:8000/api/health

# Get all sales
curl http://localhost:8000/api/sales/

# Get monthly sales
curl http://localhost:8000/api/sales/monthly?months=6

# Create a sales record
curl -X POST http://localhost:8000/api/sales/ \
  -H "Content-Type: application/json" \
  -d '{
    "month": "May",
    "revenue": 65000,
    "units_sold": 1850,
    "customer_count": 580
  }'
```

### Option 2: Using Swagger UI

1. Navigate to: http://localhost:8000/docs
2. Explore and test all endpoints interactively
3. Click "Try it out" on any endpoint

### Option 3: Using Postman

1. Download [Postman](https://www.postman.com/downloads/)
2. Create new request: `GET http://localhost:8000/api/health`
3. Send and view responses

---

## 🔧 Environment Configuration

### Backend (.env)

```env
# MongoDB connection
MONGODB_URL=mongodb://localhost:27017
# Or with auth:
# MONGODB_URL=mongodb://admin:password@localhost:27017

# Database name
DATABASE_NAME=dashboard_db

# Environment
FASTAPI_ENV=development
```

### Frontend (vite.config.js)

API proxy is already configured to forward `/api` requests to backend.

---

## 🐛 Troubleshooting

### 1. "Cannot connect to MongoDB"
```bash
# Check if MongoDB is running
# For Docker:
docker ps | grep mongodb

# For local installation:
mongosh  # If connects, MongoDB is running

# Solution:
docker run -d --name dashboard-mongodb \
  -e MONGO_INITDB_ROOT_USERNAME=admin \
  -e MONGO_INITDB_ROOT_PASSWORD=password \
  -p 27017:27017 mongo:7.0
```

### 2. "Port already in use"
```bash
# Find process using port 8000 (backend)
netstat -ano | findstr :8000  # Windows
lsof -i :8000                  # macOS/Linux

# Change port in backend:
uvicorn main:app --port 8001 --reload

# Change port in frontend (vite.config.js):
server: { port: 3000 }
```

### 3. "Module not found" in backend
```bash
# Ensure virtual environment is activated
# Windows:
venv\Scripts\activate

# Reinstall dependencies:
pip install -r requirements.txt
```

### 4. "CORS errors" in frontend
- Check `main.py` has correct allowed origins
- For development, `*` is already allowed
- For production, specify exact domain

### 5. "Docker build fails"
```bash
# Clear Docker cache
docker system prune

# Rebuild with no cache
docker-compose build --no-cache
docker-compose up
```

---

## 📊 Loading Sample Data

After starting backend and MongoDB:

```bash
cd backend
python init_sample_data.py
```

This creates:
- 4 sales records (January-April)
- 4 analytics records
- 4 inventory records

---

## 🎨 Customization

### Change Theme Colors

Edit `frontend/src/styles/App.css`:
```css
/* Find and modify gradient */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Add New Chart

1. Create component in `frontend/src/components/Charts.jsx`
2. Import in `frontend/src/App.jsx`
3. Add to navigation and grid

### Add New API Endpoint

1. Create route in `backend/routes/`
2. Import in `backend/main.py`
3. Include router: `app.include_router(router, prefix="/api/...")`

---

## 📦 Building for Production

### Frontend

```bash
cd frontend
npm run build

# Output in frontend/dist/
```

### Backend

```bash
# Using Docker:
docker build -t dashboard-api:latest -f backend/Dockerfile backend/

# Or with docker-compose:
docker-compose up -d
```

---

## 📚 Useful Commands

```bash
# Docker
docker-compose up -d          # Start in background
docker-compose down           # Stop services
docker-compose logs -f        # View logs
docker-compose ps             # Show status

# Backend (from backend directory)
uvicorn main:app --reload     # Development
uvicorn main:app --workers 4  # Production
python init_sample_data.py    # Load sample data

# Frontend (from frontend directory)
npm run dev                   # Development
npm run build                 # Production build
npm run preview               # Preview build

# MongoDB (if using Docker)
docker exec -it dashboard-mongodb mongosh  # Access shell
```

---

## 🔗 Useful Links

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)
- [MongoDB Docs](https://docs.mongodb.com/)
- [Chart.js Docs](https://www.chartjs.org/)
- [Vite Docs](https://vitejs.dev/)

---

## ✅ Verification Checklist

- [ ] MongoDB running and accessible
- [ ] Backend started successfully
- [ ] Frontend running at localhost:5173
- [ ] Can access http://localhost:8000/docs
- [ ] Dashboard loads with navigation tabs
- [ ] Charts render without errors
- [ ] API health check returns "connected"
- [ ] Can create/view data through API

---

Need help? Check the main [README.md](README.md) or open an issue!
