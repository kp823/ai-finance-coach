from fastapi import FastAPI

app = FastAPI(
    title="AI Finance Coach API",
    version="1.0.0",
    description="Backend API for the AI Finance Coach mobile application."
)

@app.get("/")
async def health():
    return {
        "status": "healthy",
        "message": "AI Finance Coach API is running 🚀",
    }