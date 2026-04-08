<template>
  <el-container class="app-shell">
    <el-header class="app-header">
      <div>
        <h1>广州景点 WebGIS 三模块示例系统</h1>
        <p>景点信息介绍 / 网络分析 / 景点空间定位</p>
      </div>
      <el-tag type="success">Vue + Python + PostgreSQL/PostGIS + GeoServer</el-tag>
    </el-header>

    <el-main class="app-main">
      <el-menu
        class="top-menu"
        mode="horizontal"
        :default-active="$route.path"
        router
      >
        <el-menu-item index="/intro">景点信息介绍</el-menu-item>
        <el-menu-item index="/route">网络分析</el-menu-item>
        <el-menu-item index="/location">景点空间定位</el-menu-item>
      </el-menu>

      <router-view />
    </el-main>
  </el-container>
</template>
