import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Gittron AI API",
    description="AI-powered GitHub Pull Request Code Review Platform",
    version="0.1.0"
)

cors_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
    if origin.strip()
]

# Allow the Next.js frontend to communicate with FastAPI.
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "Welcome to Gittron AI API",
        "status": "running",
    }

@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "gittron-api",
    }
