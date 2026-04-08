from typing import Any, List

from pydantic import BaseModel, ConfigDict


class ScenicImageRead(BaseModel):
    id: int
    title: str
    image_url: str
    sort_order: int

    model_config = ConfigDict(from_attributes=True)


class ScenicSummary(BaseModel):
    id: int
    name: str
    slug: str
    level: str
    district: str
    address: str
    lng: float
    lat: float
    open_time: str
    ticket_info: str
    daily_capacity: int | None = None
    instant_capacity: int | None = None
    intro: str

    model_config = ConfigDict(from_attributes=True)


class ScenicDetail(ScenicSummary):
    images: List[ScenicImageRead] = []


class SearchResponse(BaseModel):
    total: int
    items: List[ScenicSummary]


class GeoJSONFeatureCollection(BaseModel):
    type: str = "FeatureCollection"
    features: list[dict[str, Any]]


class RouteResponse(BaseModel):
    start_scenic_id: int
    end_scenic_id: int
    start_name: str
    end_name: str
    distance_km: float
    duration_min: float
    path_node_ids: list[int]
    path_node_names: list[str]
    geojson: dict[str, Any]


class HealthResponse(BaseModel):
    status: str = "ok"
    app_name: str
