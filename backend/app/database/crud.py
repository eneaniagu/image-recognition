from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.database.models import ClassificationResult
from typing import List, Optional

async def create_classification(
        db: AsyncSession,
        filename: str,
        file_path: str,
        nsfw_score: float,
        nsfw_class: str,
        is_nsfw: str,
        general_predictions: dict,
        top_prediction: str,
        confidence: float
)-> ClassificationResult:
    db_result = ClassificationResult(
        filename=filename,
        file_path=file_path,
        nsfw_score=nsfw_score,
        nsfw_class=nsfw_class,
        is_nsfw=is_nsfw,
        general_predictions=general_predictions,
        top_prediction=top_prediction,
        confidence=confidence
    )
    db.add(db_result)
    await db.commit
    await db.refresh(db_result)
    return db_result

async def get_classification(db: AsyncSession, result_id: int)-> Optional[ClassificationResult]:
    result = await db.execute(
        select(ClassificationResult).where(ClassificationResult.id == result_id)
    )
    return result.scalar_one_or_none()

async def get_all_classifications(db: AsyncSession, limit: int = 50) -> List[ClassificationResult]:
    result = await db.execute(
        select(ClassificationResult)
        .order_by(desc(ClassificationResult.created_at))
        .limit(limit)
    )
    return result.scalars().all()