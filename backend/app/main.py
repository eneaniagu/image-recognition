from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from contextlib import asynccontextmanager
from app.routes import upload, classify
# from app.models.nsfw_classifier import nsfw_classifier
# from app.model.image_identifier import image_identifer
# from app.database import init_db




# @asynccontextmanager
# async def lifespan(app: FastAPI):
#
#     #startup
#     print("Intializing Database ....")
#     await init_db()
#     print("Loading Ml Models ..")
#     nsfw_classifier.load_model()
#     image_identifer.load_model()
#     print("application startup complete !")
#     yield
#     #shutdown
#     print("application shutting down ... ")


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

# Include routers
app.include_router(upload.router)
app.include_router(upload.router)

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
