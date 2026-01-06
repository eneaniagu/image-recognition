import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    API_TITLE = "image Classfication API"
    API_VERSION = "1.0.0"

    UPLOAD_DIR = "uploads"
    MAX_FILE_SIZE = 10 * 1024 * 1024
    ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp"}


    # model settings
    MODEL_DIR = "uploads"
    NSFW_MODEL_PATH = os.path.join(MODEL_DIR, "nsfw_model_h5")


    # server settings
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT",8000))



settings = Settings()