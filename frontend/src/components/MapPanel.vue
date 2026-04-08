<template>
  <div class="map-panel">
    <div ref="mapRef" class="leaflet-map"></div>
  </div>
</template>

<script setup>
import { onMounted, ref, watch } from "vue";
import L from "leaflet";

const props = defineProps({
  markers: {
    type: Array,
    default: () => [],
  },
  activeScenicId: {
    type: Number,
    default: null,
  },
  routeGeojson: {
    type: Object,
    default: null,
  },
  fitToActive: {
    type: Boolean,
    default: false,
  },
  showGeoserverLayers: {
    type: Boolean,
    default: true,
  },
});

const emit = defineEmits(["marker-click"]);

const mapRef = ref(null);
let map = null;
let markerLayer = null;
let routeLayer = null;
let scenicWms = null;
let routeWms = null;

const wmsUrl = import.meta.env.VITE_GEOSERVER_WMS_URL || "";
const scenicLayerName = import.meta.env.VITE_GEOSERVER_SCENIC_LAYER || "gz_tourism:scenic_spot";
const routeLayerName = import.meta.env.VITE_GEOSERVER_ROUTE_LAYER || "gz_tourism:route_edge";

function initMap() {
  map = L.map(mapRef.value, {
    center: [23.1291, 113.2644],
    zoom: 11,
  });

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: "© OpenStreetMap contributors",
  }).addTo(map);

  markerLayer = L.layerGroup().addTo(map);

  if (props.showGeoserverLayers && wmsUrl) {
    routeWms = L.tileLayer.wms(wmsUrl, {
      layers: routeLayerName,
      format: "image/png",
      transparent: true,
      opacity: 0.45,
    }).addTo(map);

    scenicWms = L.tileLayer.wms(wmsUrl, {
      layers: scenicLayerName,
      format: "image/png",
      transparent: true,
      opacity: 0.55,
    }).addTo(map);
  }
}

function renderMarkers() {
  if (!map || !markerLayer) return;
  markerLayer.clearLayers();

  props.markers.forEach((item) => {
    const isActive = item.id === props.activeScenicId;
    const marker = L.circleMarker([item.lat, item.lng], {
      radius: isActive ? 10 : 7,
      color: isActive ? "#e67e22" : "#1f78b4",
      weight: 2,
      fillColor: isActive ? "#f39c12" : "#4aa3df",
      fillOpacity: 0.9,
    });

    marker.bindPopup(
      `<strong>${item.name}</strong><br/>${item.district}<br/>${item.address}`
    );
    marker.on("click", () => emit("marker-click", item));
    marker.addTo(markerLayer);
  });
}

function renderRoute() {
  if (!map) return;

  if (routeLayer) {
    map.removeLayer(routeLayer);
    routeLayer = null;
  }

  const feature = props.routeGeojson?.features?.[0];
  if (!feature || feature.geometry?.type !== "LineString") return;

  const latlngs = feature.geometry.coordinates.map(([lng, lat]) => [lat, lng]);
  routeLayer = L.polyline(latlngs, {
    color: "#e74c3c",
    weight: 4,
    opacity: 0.9,
  }).addTo(map);

  if (latlngs.length > 1) {
    map.fitBounds(routeLayer.getBounds(), { padding: [30, 30] });
  }
}

function flyToActive() {
  if (!map || !props.fitToActive || !props.activeScenicId) return;
  const item = props.markers.find((marker) => marker.id === props.activeScenicId);
  if (!item) return;
  map.flyTo([item.lat, item.lng], 14, { duration: 0.8 });
}

onMounted(() => {
  initMap();
  renderMarkers();
  renderRoute();
  flyToActive();
});

watch(
  () => [props.markers, props.activeScenicId],
  () => {
    renderMarkers();
    flyToActive();
  },
  { deep: true }
);

watch(
  () => props.routeGeojson,
  () => {
    renderRoute();
  },
  { deep: true }
);
</script>
