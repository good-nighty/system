from __future__ import annotations

from typing import Iterable

from app.models import ScenicSpot


def scenic_to_feature(scenic: ScenicSpot) -> dict:
    return {
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [scenic.lng, scenic.lat]},
        "properties": {
            "id": scenic.id,
            "name": scenic.name,
            "level": scenic.level,
            "district": scenic.district,
            "address": scenic.address,
        },
    }


def line_feature(coordinates: Iterable[list[float]], properties: dict | None = None) -> dict:
    return {
        "type": "Feature",
        "geometry": {"type": "LineString", "coordinates": list(coordinates)},
        "properties": properties or {},
    }
