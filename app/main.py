
from fastapi import FastAPI
from app.database import engine, Base
from app.models import transaction
from app.api.transaction import router as transaction_router

Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI(
    title="Personal Finance Tracker API",
    description="Backend API for managing personal finances",
    version="1.0.0"
)

app.include_router(transaction_router)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to WJ Personal Finance Tracker API",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

