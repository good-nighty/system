from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.routing_service import find_shortest_route
from app.schemas import RouteResponse

router = APIRouter(prefix="/api/routes", tags=["routes"])


@router.get("/path", response_model=RouteResponse)
def route_path(
    start_scenic_id: int = Query(..., description="起点景点 ID"),
    end_scenic_id: int = Query(..., description="终点景点 ID"),
    db: Session = Depends(get_db),
):
    if start_scenic_id == end_scenic_id:
        raise HTTPException(status_code=400, detail="起点和终点不能相同")

    try:
        return find_shortest_route(db, start_scenic_id, end_scenic_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:  # pragma: no cover - 防御性返回
        raise HTTPException(status_code=500, detail=f"路径分析失败: {exc}") from exc
