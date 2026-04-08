from sqlalchemy import Column, Float, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry

from app.database import Base


class ScenicSpot(Base):
    __tablename__ = "scenic_spot"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True, index=True)
    slug = Column(String(100), nullable=False, unique=True)
    level = Column(String(10), nullable=False)
    district = Column(String(50), nullable=False)
    address = Column(String(255), nullable=False)
    lng = Column(Float, nullable=False)
    lat = Column(Float, nullable=False)
    open_time = Column(String(100), nullable=False)
    ticket_info = Column(String(255), nullable=False)
    daily_capacity = Column(Integer, nullable=True)
    instant_capacity = Column(Integer, nullable=True)
    intro = Column(Text, nullable=False)
    geom = Column(Geometry("POINT", srid=4326), nullable=False)

    images = relationship(
        "ScenicImage",
        back_populates="scenic",
        cascade="all, delete-orphan",
        order_by="ScenicImage.sort_order",
    )


class ScenicImage(Base):
    __tablename__ = "scenic_image"

    id = Column(Integer, primary_key=True, index=True)
    scenic_id = Column(Integer, ForeignKey("scenic_spot.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(100), nullable=False)
    image_url = Column(String(255), nullable=False)
    sort_order = Column(Integer, nullable=False, default=1)

    scenic = relationship("ScenicSpot", back_populates="images")


class RouteEdge(Base):
    __tablename__ = "route_edge"
    __table_args__ = (UniqueConstraint("source_scenic_id", "target_scenic_id", name="uq_route_edge_pair"),)

    id = Column(Integer, primary_key=True, index=True)
    source_scenic_id = Column(Integer, ForeignKey("scenic_spot.id", ondelete="CASCADE"), nullable=False)
    target_scenic_id = Column(Integer, ForeignKey("scenic_spot.id", ondelete="CASCADE"), nullable=False)
    distance_km = Column(Float, nullable=False)
    duration_min = Column(Float, nullable=False)
    geom = Column(Geometry("LINESTRING", srid=4326), nullable=False)
