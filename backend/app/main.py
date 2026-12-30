from fastapi import FastAPI

app = FastAPI(
    title="AttendSure API",
    description="Backend API for the AttendSure attendance management system.",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AttendSure",
        "status": "Running",
        "version": app.version
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AttendSure Backend"
    }