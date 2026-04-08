from __future__ import annotations

from math import atan2, cos, radians, sin, sqrt

SCENIC_SPOTS = [
  {
    "id": 1,
    "name": "广州塔",
    "slug": "guangzhou_tower",
    "level": "4A",
    "district": "海珠区",
    "address": "广州市海珠区阅江西路222号",
    "lng": 113.33062,
    "lat": 23.11316,
    "open_time": "09:30-22:30",
    "ticket_info": "观光门票以现场公告为准",
    "daily_capacity": 22000,
    "instant_capacity": 5000,
    "intro": "广州塔是广州地标性建筑，集观光、科普与城市景观体验于一体，适合观景、拍照和夜游。"
  },
  {
    "id": 2,
    "name": "广州动物园",
    "slug": "guangzhou_zoo",
    "level": "4A",
    "district": "越秀区",
    "address": "广州市越秀区先烈中路120号",
    "lng": 113.3091,
    "lat": 23.1469,
    "open_time": "08:00-18:00",
    "ticket_info": "成人票以现场公告为准",
    "daily_capacity": 99999,
    "instant_capacity": 75000,
    "intro": "广州动物园是华南地区知名城市动物园，拥有较丰富的野生动物展示与科普教育资源。"
  },
  {
    "id": 3,
    "name": "白云山风景名胜区（白云山）",
    "slug": "baiyun_mountain",
    "level": "5A",
    "district": "白云区",
    "address": "广州市白云区广园中路801号",
    "lng": 113.2988,
    "lat": 23.1841,
    "open_time": "06:00-22:00",
    "ticket_info": "景区门票以现场公告为准",
    "daily_capacity": 538350,
    "instant_capacity": 179450,
    "intro": "白云山是广州著名生态景区，景观层次丰富，适合徒步、登高和城市生态休闲。"
  },
  {
    "id": 4,
    "name": "越秀公园",
    "slug": "yuexiu_park",
    "level": "4A",
    "district": "越秀区",
    "address": "广州市越秀区解放北路988号",
    "lng": 113.2719,
    "lat": 23.1398,
    "open_time": "06:00-22:00",
    "ticket_info": "免费开放，部分园内项目另行收费",
    "daily_capacity": 403629,
    "instant_capacity": 133400,
    "intro": "越秀公园是广州城市中心大型综合公园，五羊石像、镇海楼等景观具有较高知名度。"
  },
  {
    "id": 5,
    "name": "中山纪念堂",
    "slug": "sun_yat_sen_memorial_hall",
    "level": "4A",
    "district": "越秀区",
    "address": "广州市越秀区东风中路259号",
    "lng": 113.2644,
    "lat": 23.1325,
    "open_time": "09:00-17:30",
    "ticket_info": "成人票以现场公告为准",
    "daily_capacity": 95520,
    "instant_capacity": 9552,
    "intro": "中山纪念堂是广州重要的历史文化地标，建筑庄重大气，适合历史人文参观。"
  },
  {
    "id": 6,
    "name": "北京路文化旅游区",
    "slug": "beijing_road",
    "level": "4A",
    "district": "越秀区",
    "address": "广州市越秀区北京路",
    "lng": 113.2708,
    "lat": 23.1259,
    "open_time": "全天开放",
    "ticket_info": "免费开放，部分展馆和商户另行收费",
    "daily_capacity": 750000,
    "instant_capacity": 180000,
    "intro": "北京路文化旅游区融合千年古道遗址、骑楼街区和现代商业，是广州城市文旅核心区域之一。"
  },
  {
    "id": 7,
    "name": "陈家祠",
    "slug": "chen_clan_academy",
    "level": "4A",
    "district": "荔湾区",
    "address": "广州市荔湾区中山七路恩龙里34号",
    "lng": 113.2449,
    "lat": 23.1257,
    "open_time": "09:00-17:30",
    "ticket_info": "成人票以现场公告为准",
    "daily_capacity": 15000,
    "instant_capacity": 2000,
    "intro": "陈家祠是岭南建筑艺术代表性景点，木雕、砖雕、石雕和彩绘装饰特色鲜明。"
  },
  {
    "id": 8,
    "name": "岭南印象园",
    "slug": "lingnan_impression_park",
    "level": "4A",
    "district": "番禺区",
    "address": "广州市番禺区大学城外环西路",
    "lng": 113.3946,
    "lat": 23.0486,
    "open_time": "09:00-17:00",
    "ticket_info": "成人票以现场公告为准",
    "daily_capacity": 58950,
    "instant_capacity": 29475,
    "intro": "岭南印象园以岭南民俗文化和传统街巷场景展示见长，适合家庭游与文化体验。"
  },
  {
    "id": 9,
    "name": "广东科学中心",
    "slug": "guangdong_science_center",
    "level": "4A",
    "district": "番禺区",
    "address": "广州市番禺区大学城科普路168号",
    "lng": 113.4018,
    "lat": 23.0601,
    "open_time": "09:30-16:30",
    "ticket_info": "成人票以现场公告为准",
    "daily_capacity": 25000,
    "instant_capacity": 12500,
    "intro": "广东科学中心是大型科普教育场馆，适合亲子出游、科普互动与主题展览参观。"
  },
  {
    "id": 10,
    "name": "宝墨园",
    "slug": "baomo_garden",
    "level": "4A",
    "district": "番禺区",
    "address": "广州市番禺区沙湾镇紫坭村",
    "lng": 113.2727,
    "lat": 22.9062,
    "open_time": "08:30-17:50",
    "ticket_info": "成人票以现场公告为准",
    "daily_capacity": 51660,
    "instant_capacity": 25830,
    "intro": "宝墨园融合岭南园林、水乡景观与传统文化展示，适合休闲游览和园林摄影。"
  }
]

ROUTE_LINKS = [
    (1, 2),
    (1, 6),
    (1, 8),
    (2, 3),
    (2, 4),
    (4, 5),
    (4, 6),
    (5, 6),
    (5, 7),
    (6, 7),
    (8, 9),
    (9, 10),
    (7, 10),
]


def haversine_km(lon1: float, lat1: float, lon2: float, lat2: float) -> float:
    radius = 6371.0
    dlon = radians(lon2 - lon1)
    dlat = radians(lat2 - lat1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return round(radius * c, 3)


def build_route_edges():
    id_to_spot = {spot["id"]: spot for spot in SCENIC_SPOTS}
    edges: list[dict] = []
    for source_id, target_id in ROUTE_LINKS:
        start = id_to_spot[source_id]
        end = id_to_spot[target_id]
        distance_km = haversine_km(start["lng"], start["lat"], end["lng"], end["lat"])
        duration_min = round(distance_km / 30 * 60, 1)
        edges.append(
            {
                "source_scenic_id": source_id,
                "target_scenic_id": target_id,
                "distance_km": distance_km,
                "duration_min": duration_min,
                "wkt": f"LINESTRING({start['lng']} {start['lat']}, {end['lng']} {end['lat']})",
            }
        )
    return edges


def build_images_for_spot(spot: dict) -> list[dict]:
    slug = spot["slug"]
    name = spot["name"]
    return [
        {
            "title": f"{name} 轮播图 1",
            "image_url": f"/scenic/{slug}-1.svg",
            "sort_order": 1,
        },
        {
            "title": f"{name} 轮播图 2",
            "image_url": f"/scenic/{slug}-2.svg",
            "sort_order": 2,
        },
    ]
