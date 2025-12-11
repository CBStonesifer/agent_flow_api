from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from app.api.queryBuilder import router as query_router

load_dotenv()

app = FastAPI(
    title="Agent Flow API",
    description="Backend API for Agent Flow application",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Agent Flow API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

app.include_router(query_router)
