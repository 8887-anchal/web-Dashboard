from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from contextlib import asynccontextmanager
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB Connection (async Motor client)
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "dashboard_db")
client = AsyncIOMotorClient(MONGODB_URL)
db = client[DATABASE_NAME]

@asynccontextmanager
async def lifespan(app: FastAPI):
    print(f"Starting FastAPI server, connected to MongoDB at {MONGODB_URL}")
    yield
    print("Shutting down FastAPI server")
    client.close()

app = FastAPI(title="Data Visualization Dashboard API", lifespan=lifespan)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import routes
from routes import sales, analytics, inventory

# Include routers
app.include_router(sales.router, prefix="/api/sales", tags=["sales"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["analytics"])
app.include_router(inventory.router, prefix="/api/inventory", tags=["inventory"])

@app.get("/")
async def root():
    return {"message": "Data Visualization Dashboard API", "status": "running"}

@app.get("/api/health")
async def health_check():
    try:
        # Check MongoDB connection (awaitable with Motor)
        await db.command("ping")
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=503, detail=str(e))
