from sqlalchemy import select, text
from sqlalchemy.orm import Session

from geoalchemy2.elements import WKTElement

from app.database import Base, SessionLocal, engine
from app.models import RouteEdge, ScenicImage, ScenicSpot
from app.seed_data import SCENIC_SPOTS, build_images_for_spot, build_route_edges


def init_db() -> None:
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS postgis"))
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as session:
        seed_if_empty(session)


def seed_if_empty(session: Session) -> None:
    already_seeded = session.scalar(select(ScenicSpot.id).limit(1))
    if already_seeded:
        return

    scenic_objects: list[ScenicSpot] = []
    image_objects: list[ScenicImage] = []
    for spot in SCENIC_SPOTS:
        scenic = ScenicSpot(
            id=spot["id"],
            name=spot["name"],
            slug=spot["slug"],
            level=spot["level"],
            district=spot["district"],
            address=spot["address"],
            lng=spot["lng"],
            lat=spot["lat"],
            open_time=spot["open_time"],
            ticket_info=spot["ticket_info"],
            daily_capacity=spot["daily_capacity"],
            instant_capacity=spot["instant_capacity"],
            intro=spot["intro"],
            geom=WKTElement(f"POINT({spot['lng']} {spot['lat']})", srid=4326),
        )
        scenic_objects.append(scenic)
        for image in build_images_for_spot(spot):
            image_objects.append(
                ScenicImage(
                    scenic_id=spot["id"],
                    title=image["title"],
                    image_url=image["image_url"],
                    sort_order=image["sort_order"],
                )
            )

    route_objects = [
        RouteEdge(
            source_scenic_id=edge["source_scenic_id"],
            target_scenic_id=edge["target_scenic_id"],
            distance_km=edge["distance_km"],
            duration_min=edge["duration_min"],
            geom=WKTElement(edge["wkt"], srid=4326),
        )
        for edge in build_route_edges()
    ]

    session.add_all(scenic_objects)
    session.add_all(image_objects)
    session.add_all(route_objects)
    session.commit()
