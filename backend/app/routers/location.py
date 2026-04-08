from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ScenicSpot
from app.schemas import ScenicSummary, SearchResponse

router = APIRouter(prefix="/api/location", tags=["location"])


@router.get("/search", response_model=SearchResponse)
def search_location(keyword: str = Query(..., min_length=1, description="景点名称或关键词"), db: Session = Depends(get_db)):
    pattern = f"%{keyword.strip()}%"
    stmt = (
        select(ScenicSpot)
        .where(
            or_(
                ScenicSpot.name.ilike(pattern),
                ScenicSpot.district.ilike(pattern),
                ScenicSpot.address.ilike(pattern),
            )
        )
        .order_by(ScenicSpot.id)
    )
    items = db.execute(stmt).scalars().all()
    return {"total": len(items), "items": items}


@router.get("/scenic/{scenic_id}", response_model=ScenicSummary)
def locate_scenic(scenic_id: int, db: Session = Depends(get_db)):
    scenic = db.get(ScenicSpot, scenic_id)
    if not scenic:
        raise HTTPException(status_code=404, detail="景点不存在")
    return scenic
