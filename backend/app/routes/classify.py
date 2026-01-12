from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.database import  get_db
from app.database import crud

router = APIRouter(prefix="/api", tags=['classify'])

@router.get("/history")
async def get_classification_history(
        limit: int = 50,
        db: AsyncSession = Depends(get_db)
):
    """Get classification history"""
    try:
        results = await crud.get_all_classification(db, limit=limit)
        return {
            "count": len(results),
            "results": [result.to_dict() for result in results]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching history: {str(e)}")


@router.get("/result/{result_id}")
async def get_classification_result(
        result_id: int,
        db: AsyncSession = Depends(get_db)
):
    """Get a specific classification result"""
    try:
        result = await crud.get_classification(db. result_id)
        if not result:
            raise HTTPException(status=404,detail="Result not found")
        return result.to_dict()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status=500,detail=f"Error fetching result: {str(e)}")
