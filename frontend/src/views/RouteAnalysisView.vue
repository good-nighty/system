<template>
  <div class="page-wrapper">
    <el-row :gutter="16">
      <el-col :span="8">
        <el-card shadow="never" class="side-card">
          <template #header>
            <div class="panel-title">景点间路径分析</div>
          </template>

          <el-form label-position="top">
            <el-form-item label="起点景点">
              <el-select v-model="startId" placeholder="请选择起点景点" filterable class="full-width">
                <el-option
                  v-for="item in scenicList"
                  :key="item.id"
                  :label="item.name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>

            <el-form-item label="终点景点">
              <el-select v-model="endId" placeholder="请选择终点景点" filterable class="full-width">
                <el-option
                  v-for="item in scenicList"
                  :key="item.id"
                  :label="item.name"
                  :value="item.id"
                />
              </el-select>
            </el-form-item>

            <el-button type="primary" class="full-width" @click="analyzeRoute">生成最优出行方案</el-button>
          </el-form>

          <div v-if="routeResult" class="route-summary">
            <el-statistic title="总距离（公里）" :value="routeResult.distance_km" />
            <el-statistic title="预计时长（分钟）" :value="routeResult.duration_min" />
            <el-divider />
            <div class="path-label">推荐路径：</div>
            <el-steps direction="vertical" :active="routeResult.path_node_names.length - 1">
              <el-step
                v-for="name in routeResult.path_node_names"
                :key="name"
                :title="name"
              />
            </el-steps>
          </div>

          <el-alert
            type="info"
            show-icon
            :closable="false"
            title="当前示例默认使用系统内置景点网络进行 Dijkstra 最短路径分析；若替换为真实道路网，接口无需改动。"
            class="tip-alert"
          />
        </el-card>
      </el-col>

      <el-col :span="16">
        <el-card shadow="never" class="map-card">
          <template #header>
            <div class="panel-title">路径结果地图</div>
          </template>
          <MapPanel
            :markers="scenicList"
            :active-scenic-id="startId"
            :route-geojson="routeResult?.geojson || null"
            :fit-to-active="false"
          />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ElMessage } from "element-plus";
import { onMounted, ref } from "vue";

import MapPanel from "../components/MapPanel.vue";
import { getRoutePath, getScenicList } from "../api/scenic";

const scenicList = ref([]);
const startId = ref(null);
const endId = ref(null);
const routeResult = ref(null);

async function loadBaseData() {
  scenicList.value = await getScenicList();
  if (scenicList.value.length >= 2) {
    startId.value = scenicList.value[0].id;
    endId.value = scenicList.value[1].id;
  }
}

async function analyzeRoute() {
  if (!startId.value || !endId.value) {
    ElMessage.warning("请先选择起点和终点景点。");
    return;
  }
  if (startId.value === endId.value) {
    ElMessage.warning("起点和终点不能相同。");
    return;
  }

  try {
    routeResult.value = await getRoutePath(startId.value, endId.value);
    ElMessage.success("路径分析完成。");
  } catch (error) {
    const message = error?.response?.data?.detail || "路径分析失败";
    ElMessage.error(message);
  }
}

onMounted(async () => {
  await loadBaseData();
  await analyzeRoute();
});
</script>
