from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app = FastAPI(
    title = settings.API_TITLE,
    version=settings.API_VERSION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], 
)

@app.get("/")
async def root():
    return {
        "message": "Image Classification API",
        "Status": "running",
        "version": settings.API_VERSION
    }

@app.get("/health_check")
async def health_check():
    return{"Status": "Healthy"}
