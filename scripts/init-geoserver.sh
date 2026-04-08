#!/bin/sh
set -eu

GS_BASE="${GS_BASE:-http://geoserver:8080/geoserver}"
BACKEND_HEALTH="${BACKEND_HEALTH:-http://backend:8000/api/health}"
AUTH="${GEOSERVER_USER:-admin}:${GEOSERVER_PASSWORD:-geoserver}"

echo "Waiting for backend to finish database initialization..."
until [ "$(curl -s -o /dev/null -w '%{http_code}' "$BACKEND_HEALTH")" = "200" ]; do
  sleep 5
done

echo "Waiting for GeoServer..."
until code="$(curl -s -o /dev/null -w '%{http_code}' "$GS_BASE/web/")"; [ "$code" = "200" ] || [ "$code" = "302" ]; do
  echo "GeoServer not ready yet (code=$code), retrying..."
  sleep 10
done

post_xml() {
  url="$1"
  body="$2"
  curl -s -o /dev/null -w '%{http_code}' \
    -u "$AUTH" \
    -H "Content-type: text/xml" \
    -d "$body" \
    -XPOST "$url" || true
}

echo "Creating workspace if needed..."
post_xml "$GS_BASE/rest/workspaces" "<workspace><name>gz_tourism</name></workspace>" >/dev/null || true

echo "Creating datastore if needed..."
post_xml "$GS_BASE/rest/workspaces/gz_tourism/datastores" "
<dataStore>
  <name>gz_postgis</name>
  <enabled>true</enabled>
  <connectionParameters>
    <host>db</host>
    <port>5432</port>
    <database>tourism</database>
    <user>tourism</user>
    <passwd>tourism</passwd>
    <dbtype>postgis</dbtype>
    <schema>public</schema>
    <Expose primary keys>true</Expose primary keys>
  </connectionParameters>
</dataStore>
" >/dev/null || true

echo "Publishing scenic_spot layer..."
post_xml "$GS_BASE/rest/workspaces/gz_tourism/datastores/gz_postgis/featuretypes" "
<featureType>
  <name>scenic_spot</name>
  <nativeName>scenic_spot</nativeName>
  <title>广州景点</title>
  <srs>EPSG:4326</srs>
</featureType>
" >/dev/null || true

echo "Publishing route_edge layer..."
post_xml "$GS_BASE/rest/workspaces/gz_tourism/datastores/gz_postgis/featuretypes" "
<featureType>
  <name>route_edge</name>
  <nativeName>route_edge</nativeName>
  <title>景点网络线路</title>
  <srs>EPSG:4326</srs>
</featureType>
" >/dev/null || true

echo "GeoServer initialization finished."
