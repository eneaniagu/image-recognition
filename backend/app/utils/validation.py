from fastapi import HTTPException, UploadFile
from app.config import settings
import os

def validate_file_extension(filename: str)->bool:
    ext = filename.split('.')[-1].lower()
    return ext in settings.allowed_extensions

def validate_file_size(file: UploadFile) -> bool:
    file.file.seek(0, os.SEEK_END)
    file_size = file.file.tell()
    file.file.seek(0)
    return file_size <= settings.max_file_size

async def validate_uploaded_file(file: UploadFile):
    if not file:
        raise HTTPException(status_code=400, detail="No file uploaded")

    if not validate_file_extension(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file extension. Allowed: {', '.join(settings.allowed_extensions)}"
        )

    if not validate_file_size(file):
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size: {settings.max_file_size / 1024 / 1024}MB"

        )

    return True
