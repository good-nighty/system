<template>
  <div class="page-wrapper">
    <el-row :gutter="16">
      <el-col :span="8">
        <el-card shadow="never" class="side-card">
          <template #header>
            <div class="panel-title">二维空间定位</div>
          </template>

          <div class="search-row">
            <el-input
              v-model="keyword"
              placeholder="输入景点名称，如 广州塔 / 陈家祠"
              clearable
              @keyup.enter="doSearch"
            />
            <el-button type="primary" @click="doSearch">搜索</el-button>
          </div>

          <div class="search-result">
            <div class="result-count">共找到 {{ results.length }} 条结果</div>
            <div
              v-for="item in results"
              :key="item.id"
              class="scenic-item"
              :class="{ active: item.id === selectedId }"
              @click="locate(item)"
            >
              <div class="scenic-item-main">
                <strong>{{ item.name }}</strong>
                <span>{{ item.district }}</span>
              </div>
              <small>{{ item.address }}</small>
            </div>
          </div>
        </el-card>
      </el-col>

      <el-col :span="16">
        <el-card shadow="never" class="content-card">
          <template #header>
            <div class="panel-title">目标景点定位结果</div>
          </template>

          <el-descriptions v-if="selectedItem" :column="2" border class="location-desc">
            <el-descriptions-item label="景点名称">{{ selectedItem.name }}</el-descriptions-item>
            <el-descriptions-item label="所属区域">{{ selectedItem.district }}</el-descriptions-item>
            <el-descriptions-item label="经度">{{ selectedItem.lng }}</el-descriptions-item>
            <el-descriptions-item label="纬度">{{ selectedItem.lat }}</el-descriptions-item>
            <el-descriptions-item label="地址" :span="2">{{ selectedItem.address }}</el-descriptions-item>
          </el-descriptions>

          <MapPanel
            :markers="results.length ? results : allScenics"
            :active-scenic-id="selectedId"
            :fit-to-active="true"
            @marker-click="locate"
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
import { getScenicList, searchLocation } from "../api/scenic";

const keyword = ref("");
const results = ref([]);
const allScenics = ref([]);
const selectedId = ref(null);
const selectedItem = ref(null);

async function bootstrap() {
  allScenics.value = await getScenicList();
  results.value = allScenics.value;
  if (results.value.length) {
    locate(results.value[0]);
  }
}

async function doSearch() {
  if (!keyword.value.trim()) {
    results.value = allScenics.value;
    if (results.value.length) locate(results.value[0]);
    return;
  }
  const data = await searchLocation(keyword.value.trim());
  results.value = data.items;
  if (results.value.length) {
    locate(results.value[0]);
  } else {
    selectedId.value = null;
    selectedItem.value = null;
    ElMessage.info("未找到匹配景点。");
  }
}

function locate(item) {
  selectedId.value = item.id;
  selectedItem.value = item;
}

onMounted(bootstrap);
</script>
