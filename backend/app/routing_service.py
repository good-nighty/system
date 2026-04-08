from __future__ import annotations

import networkx as nx
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import RouteEdge, ScenicSpot
from app.utils import line_feature


def build_graph(session: Session) -> nx.Graph:
    graph = nx.Graph()
    scenic_spots = session.execute(select(ScenicSpot)).scalars().all()
    for scenic in scenic_spots:
        graph.add_node(
            scenic.id,
            scenic_id=scenic.id,
            scenic_name=scenic.name,
            lng=scenic.lng,
            lat=scenic.lat,
        )

    edges = session.execute(select(RouteEdge)).scalars().all()
    for edge in edges:
        graph.add_edge(
            edge.source_scenic_id,
            edge.target_scenic_id,
            distance_km=edge.distance_km,
            duration_min=edge.duration_min,
        )
    return graph


def find_shortest_route(session: Session, start_scenic_id: int, end_scenic_id: int) -> dict:
    graph = build_graph(session)

    if start_scenic_id not in graph.nodes or end_scenic_id not in graph.nodes:
        raise ValueError("输入的景点编号不存在。")

    path_node_ids = nx.shortest_path(graph, source=start_scenic_id, target=end_scenic_id, weight="distance_km")
    path_node_names = [graph.nodes[node_id]["scenic_name"] for node_id in path_node_ids]

    total_distance = 0.0
    total_duration = 0.0
    for source_id, target_id in zip(path_node_ids[:-1], path_node_ids[1:]):
        edge_data = graph.get_edge_data(source_id, target_id)
        total_distance += edge_data["distance_km"]
        total_duration += edge_data["duration_min"]

    coordinates = [[graph.nodes[node_id]["lng"], graph.nodes[node_id]["lat"]] for node_id in path_node_ids]
    return {
        "start_scenic_id": start_scenic_id,
        "end_scenic_id": end_scenic_id,
        "start_name": graph.nodes[start_scenic_id]["scenic_name"],
        "end_name": graph.nodes[end_scenic_id]["scenic_name"],
        "distance_km": round(total_distance, 2),
        "duration_min": round(total_duration, 1),
        "path_node_ids": path_node_ids,
        "path_node_names": path_node_names,
        "geojson": {
            "type": "FeatureCollection",
            "features": [
                line_feature(
                    coordinates,
                    properties={"start": graph.nodes[start_scenic_id]["scenic_name"], "end": graph.nodes[end_scenic_id]["scenic_name"]},
                )
            ],
        },
    }
