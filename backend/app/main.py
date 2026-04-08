from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers.location import router as location_router
from app.routers.routes import router as routes_router
from app.routers.scenic import router as scenic_router
from app.schemas import HealthResponse
from app.seed import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="包含景点信息介绍、网络分析、景点空间定位 3 个模块的广州 WebGIS 示例后端。",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scenic_router)
app.include_router(location_router)
app.include_router(routes_router)


@app.get("/api/health", response_model=HealthResponse, tags=["health"])
def health_check():
    return {"status": "ok", "app_name": settings.app_name}
