# system
A-tourist-attraction-visitor-flow-prediction-system-based-on-webgis
该仓库作为webgis实验项目的远程仓库


## 目录结构

```text
guangzhou-webgis-three-modules/
├── backend/                 # Python 后端
├── frontend/                # Vue 前端
├── db/init/                 # 数据库初始化脚本
├── scripts/                 # GeoServer 自动注册脚本
├── data/                    # 原始数据（含你上传的广州景区承载量表）
└── docker-compose.yml


## 一键运行

### 1）准备环境
- Docker Desktop 或 Docker Engine + Docker Compose

### 2）启动项目
在项目根目录执行：

```bash
docker compose up --build
```

### 3）访问地址
- 前端页面：http://localhost:5173
- 后端接口文档：http://localhost:8000/docs
- GeoServer：http://localhost:8080/geoserver
  - 用户名：`admin`
  - 密码：`geoserver`

---

## 已实现接口

### 景点信息介绍
- `GET /api/scenic-spots`
- `GET /api/scenic-spots/{id}`
- `GET /api/scenic-spots/geojson`

### 网络分析
- `GET /api/routes/path?start_scenic_id=1&end_scenic_id=6`

### 景点空间定位
- `GET /api/location/search?keyword=广州塔`
- `GET /api/location/scenic/{id}`

---

## 默认内置数据

系统已内置 10 个广州景点示例数据，并在启动时自动写入数据库：

- 广州塔
- 广州动物园
- 白云山风景名胜区（白云山）
- 越秀公园
- 中山纪念堂
- 北京路文化旅游区
- 陈家祠
- 岭南印象园
- 广东科学中心
- 宝墨园

其中承载量字段已按你上传的《广州市4A级旅游景区客流最大承载量.xlsx》中的对应记录进行了填充。

---

## GeoServer 说明

`docker compose up --build` 后，`geoserver-init` 会自动执行以下动作：

- 创建 `gz_tourism` workspace
- 创建 `gz_postgis` PostGIS datastore
- 发布 `scenic_spot` 图层
- 发布 `route_edge` 图层

前端地图默认同时显示：
- OSM 底图
- GeoServer WMS 景点图层
- GeoServer WMS 路线图层

---

## 如需替换为真实广州路网

你只需要做两件事：

1. 把真实道路数据写入 `route_edge` 表  
2. 保持字段结构一致：
   - `source_scenic_id`
   - `target_scenic_id`
   - `distance_km`
   - `duration_min`
   - `geom`

如果你打算改成 pgRouting 或百度路线 API，也只需要替换后端 `routing_service.py` 的实现。

---

## 本工程更适合你当前任务的原因

- 可以直接启动，不依赖额外闭源平台
- 已包含前端、后端、数据库、GeoServer
- 页面、接口、数据都已打通
- 适合作为课程设计、毕业设计或原型系统基础版

---

## 建议你下一步继续扩展的内容

- 接入广州真实景点照片
- 接入真实道路网 / 百度路线 API
- 接入客流监测与预测模块
- 增加后台管理端