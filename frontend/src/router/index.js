import { createRouter, createWebHistory } from "vue-router";

import IntroView from "../views/IntroView.vue";
import RouteAnalysisView from "../views/RouteAnalysisView.vue";
import LocationView from "../views/LocationView.vue";

const routes = [
  { path: "/", redirect: "/intro" },
  { path: "/intro", name: "intro", component: IntroView },
  { path: "/route", name: "route", component: RouteAnalysisView },
  { path: "/location", name: "location", component: LocationView },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
