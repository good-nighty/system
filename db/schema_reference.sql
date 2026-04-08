-- 说明：
-- 实际运行时由 backend/app/models.py 自动建表。
-- 该文件仅用于展示数据库结构，便于答辩/文档整理。

CREATE TABLE scenic_spot (
  id                SERIAL PRIMARY KEY,
  name              VARCHAR(100) NOT NULL UNIQUE,
  slug              VARCHAR(100) NOT NULL UNIQUE,
  level             VARCHAR(10) NOT NULL,
  district          VARCHAR(50) NOT NULL,
  address           VARCHAR(255) NOT NULL,
  lng               DOUBLE PRECISION NOT NULL,
  lat               DOUBLE PRECISION NOT NULL,
  open_time         VARCHAR(100) NOT NULL,
  ticket_info       VARCHAR(255) NOT NULL,
  daily_capacity    INTEGER,
  instant_capacity  INTEGER,
  intro             TEXT NOT NULL,
  geom              geometry(Point, 4326) NOT NULL
);

CREATE TABLE scenic_image (
  id          SERIAL PRIMARY KEY,
  scenic_id   INTEGER NOT NULL REFERENCES scenic_spot(id) ON DELETE CASCADE,
  title       VARCHAR(100) NOT NULL,
  image_url   VARCHAR(255) NOT NULL,
  sort_order  INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE route_edge (
  id                SERIAL PRIMARY KEY,
  source_scenic_id  INTEGER NOT NULL REFERENCES scenic_spot(id) ON DELETE CASCADE,
  target_scenic_id  INTEGER NOT NULL REFERENCES scenic_spot(id) ON DELETE CASCADE,
  distance_km       DOUBLE PRECISION NOT NULL,
  duration_min      DOUBLE PRECISION NOT NULL,
  geom              geometry(LineString, 4326) NOT NULL
);
