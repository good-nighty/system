<template>
  <div class="page-wrapper">
    <el-row :gutter="16">
      <el-col :span="7">
        <el-card shadow="never" class="side-card">
          <template #header>
            <div class="panel-title">景点列表</div>
          </template>
          <el-input
            v-model="keyword"
            placeholder="输入景点名称进行筛选"
            clearable
            @input="loadScenicList"
          />
          <div class="scenic-list">
            <div
              v-for="item in scenicList"
              :key="item.id"
              class="scenic-item"
              :class="{ active: item.id === selectedId }"
              @click="selectScenic(item.id)"
            >
              <div class="scenic-item-main">
                <strong>{{ item.name }}</strong>
                <span>{{ item.district }}</span>
              </div>
              <small>{{ item.open_time }}</small>
            </div>
          </div>
        </el-card>
      </el-col>

      <el-col :span="17">
        <el-card shadow="never" class="content-card">
          <template #header>
            <div class="panel-title">轮播图介绍</div>
          </template>

          <div v-if="selectedDetail" class="intro-header">
            <div>
              <h2>{{ selectedDetail.name }}</h2>
              <p class="muted">{{ selectedDetail.address }}</p>
            </div>
            <el-button type="primary" @click="dialogVisible = true">对话提示框介绍</el-button>
          </div>

          <el-carousel
            v-if="selectedDetail && selectedDetail.images?.length"
            height="280px"
            trigger="click"
            indicator-position="outside"
          >
            <el-carousel-item v-for="image in selectedDetail.images" :key="image.id">
              <div class="carousel-frame">
                <img class="carousel-image" :src="resolveImageUrl(image.image_url)" :alt="image.title" />
              </div>
            </el-carousel-item>
          </el-carousel>

          <div v-if="selectedDetail" class="scenic-summary">
            <el-descriptions :column="2" border>
              <el-descriptions-item label="景区等级">{{ selectedDetail.level }}</el-descriptions-item>
              <el-descriptions-item label="所属区域">{{ selectedDetail.district }}</el-descriptions-item>
              <el-descriptions-item label="开放时间">{{ selectedDetail.open_time }}</el-descriptions-item>
              <el-descriptions-item label="门票说明">{{ selectedDetail.ticket_info }}</el-descriptions-item>
              <el-descriptions-item label="日承载量">{{ selectedDetail.daily_capacity ?? "—" }}</el-descriptions-item>
              <el-descriptions-item label="瞬时承载量">{{ selectedDetail.instant_capacity ?? "—" }}</el-descriptions-item>
            </el-descriptions>
            <p class="intro-text">{{ selectedDetail.intro }}</p>
          </div>
        </el-card>

        <el-card shadow="never" class="map-card">
          <template #header>
            <div class="panel-title">景点分布图（可点击点位联动查看）</div>
          </template>
          <MapPanel
            :markers="scenicList"
            :active-scenic-id="selectedId"
            :fit-to-active="true"
            @marker-click="handleMarkerClick"
          />
        </el-card>
      </el-col>
    </el-row>

    <el-dialog
      v-model="dialogVisible"
      width="680px"
      :title="selectedDetail?.name || '景点详情'"
    >
      <template v-if="selectedDetail">
        <p class="dialog-intro">{{ selectedDetail.intro }}</p>
        <el-alert
          type="info"
          show-icon
          :closable="false"
          :title="`开放时间：${selectedDetail.open_time}`"
          class="dialog-alert"
        />
        <el-alert
          type="success"
          show-icon
          :closable="false"
          :title="`地址：${selectedDetail.address}`"
          class="dialog-alert"
        />
        <el-alert
          type="warning"
          show-icon
          :closable="false"
          :title="`门票说明：${selectedDetail.ticket_info}`"
          class="dialog-alert"
        />
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { onMounted, ref } from "vue";

import MapPanel from "../components/MapPanel.vue";
import { getScenicDetail, getScenicList } from "../api/scenic";

const keyword = ref("");
const scenicList = ref([]);
const selectedId = ref(null);
const selectedDetail = ref(null);
const dialogVisible = ref(false);

async function loadScenicList() {
  scenicList.value = await getScenicList(keyword.value);
  if (!scenicList.value.length) {
    selectedId.value = null;
    selectedDetail.value = null;
    return;
  }

  const stillExists = scenicList.value.some((item) => item.id === selectedId.value);
  if (!stillExists) {
    await selectScenic(scenicList.value[0].id);
  }
}

async function selectScenic(id) {
  selectedId.value = id;
  selectedDetail.value = await getScenicDetail(id);
}

function handleMarkerClick(item) {
  selectScenic(item.id);
}

function resolveImageUrl(url) {
  if (!url) return "";
  if (/^https?:\/\//.test(url)) return url;
  return url;
}

onMounted(async () => {
  await loadScenicList();
});
</script>
