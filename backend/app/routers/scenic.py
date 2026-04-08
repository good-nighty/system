from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, selectinload

from app.database import get_db
from app.models import ScenicSpot
from app.schemas import GeoJSONFeatureCollection, ScenicDetail, ScenicSummary
from app.utils import scenic_to_feature

router = APIRouter(prefix="/api/scenic-spots", tags=["scenic-spots"])


@router.get("", response_model=list[ScenicSummary])
def list_scenic_spots(
    keyword: str | None = Query(default=None, description="景点名称模糊搜索"),
    db: Session = Depends(get_db),
):
    stmt = select(ScenicSpot).order_by(ScenicSpot.id)
    if keyword:
        pattern = f"%{keyword.strip()}%"
        stmt = stmt.where(
            or_(
                ScenicSpot.name.ilike(pattern),
                ScenicSpot.district.ilike(pattern),
                ScenicSpot.address.ilike(pattern),
            )
        )
    scenic_spots = db.execute(stmt).scalars().all()
    return scenic_spots


@router.get("/geojson", response_model=GeoJSONFeatureCollection)
def scenic_geojson(db: Session = Depends(get_db)):
    scenic_spots = db.execute(select(ScenicSpot).order_by(ScenicSpot.id)).scalars().all()
    return {"type": "FeatureCollection", "features": [scenic_to_feature(item) for item in scenic_spots]}


@router.get("/{scenic_id}", response_model=ScenicDetail)
def scenic_detail(scenic_id: int, db: Session = Depends(get_db)):
    stmt = (
        select(ScenicSpot)
        .where(ScenicSpot.id == scenic_id)
        .options(selectinload(ScenicSpot.images))
    )
    scenic = db.execute(stmt).scalars().first()
    if not scenic:
        raise HTTPException(status_code=404, detail="景点不存在")
    return scenic
