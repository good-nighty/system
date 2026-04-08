from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "广州景点 WebGIS 三模块示例"
    database_url: str = "postgresql+psycopg://tourism:tourism@localhost:5432/tourism"
    backend_cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    geoserver_wms_url: str = "http://localhost:8080/geoserver/gz_tourism/wms"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="",
        case_sensitive=False,
        extra="ignore",
    )

    @property
    def cors_origin_list(self) -> list[str]:
        return [item.strip() for item in self.backend_cors_origins.split(",") if item.strip()]


settings = Settings()
