
from fastapi import FastAPI

app = FastAPI(
    title="Yogyata API",
    description="AI-powered recruitment, assessment, interview and onboarding platform.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Yogyata API!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Yogyata"
    }
