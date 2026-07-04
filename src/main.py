import os
from fastapi import FastAPI
from dotenv import load_dotenv
from src.presentation.api.routes import router as chat_router
from src.infrastructure.logger import logger

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Small AI Chatbot API",
    description="A single REST endpoint that wraps an LLM for customer-support Q&A.",
    version="1.0.0"
)

@app.on_event("startup")
async def startup_event():
    """Startup event handler for the FastAPI application.
    
    Logs the initialization of the application.
    """
    logger.info("Starting up LLM Integration API...")

app.include_router(chat_router, prefix="/api/v1", tags=["Chat"])

@app.get("/health")
def health_check():
    """Health check endpoint to verify the API is running.
    
    Returns:
        dict: A dictionary containing the health status.
    """
    logger.info("Health check endpoint called")
    return {"status": "ok"}
