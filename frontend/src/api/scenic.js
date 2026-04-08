import http from "./http";

export const getScenicList = (keyword = "") =>
  http.get("/scenic-spots", { params: keyword ? { keyword } : {} }).then((res) => res.data);

export const getScenicDetail = (id) =>
  http.get(`/scenic-spots/${id}`).then((res) => res.data);

export const searchLocation = (keyword) =>
  http.get("/location/search", { params: { keyword } }).then((res) => res.data);

export const locateScenic = (id) =>
  http.get(`/location/scenic/${id}`).then((res) => res.data);

export const getRoutePath = (startId, endId) =>
  http.get("/routes/path", { params: { start_scenic_id: startId, end_scenic_id: endId } }).then((res) => res.data);
