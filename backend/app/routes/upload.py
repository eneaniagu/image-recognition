from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import shutil
import os
from datetime import datetime
from app.database import get_db
from app.database import crud
from app.utils.validation import validate_uploaded_file
from app.utils.image_processing import load_image_for_nsfw, load_image_for_general
from app.models.nsfw_classifier import image_identifier
from app.config import settings

from backend.app.models.nsfw_classifier import nsfw_classifier

router  =  APIRouter(prefix="/api", tags=["upload"])

@router.post("upload")
async def upload_and_classify(
        file: UploadFile = File(...),
        db: AsyncSession = Depends(get_db)
):
    """Upload and image and classify it """
    try:
        #validate the file
        await validate_uploaded_file(file)

        #Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{file.filename}"
        file_path = os.path.join(settings.upload_dir, filename)

        # Save File
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Load and preprocess image for Nsfw classification
        nsfw_image = load_image_for_nsfw(file_path)
        nsfw_result = nsfw_classifier.predict(nsfw_image)

        # Load and preprocess image for general classification
        general_image = load_image_for_general(file_path)
        general_result = image_identifier.predict(general_image, top_k=5)


        #save to database

        db_result = await crud.create_classification(
            db=db,
            filename=filename,
            file_path=file_path,
            nsfw_score=nsfw_result['score'],
            nsfw_class=nsfw_result['class'],
            is_nsfw=nsfw_result['is_nsfw'],
            general_predictions=general_result,
            top_prediction=general_result[0]['label'] if general_result else "Unknow",
            confidence=general_result[0]['confidence'] if general_result else 0.0
        )

        return {
            "id": db_result.id,
            "filename": filename,
            "nsfw_classification": {
                "is_nsfw": nsfw_result['is_nsfw'],
                "class": nsfw_result['class'],
                "score": nsfw_result['score'],
                "all_prediction": nsfw_result['predictions']
            },
            "general_classification": {
                "predictions": general_result
            }
        }

    except HttpException:
        raise
    except Exception as e:
        raise HttpException(status_code=500, detail=f"Error processing image:{str(e)}")



