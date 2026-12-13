<template>
  <div id="app-root">
    <!-----------------------基本元素-------------------------->
    <!-------------蒙版-------------->
    <div id="page-filter" v-if="pageState.showFilter"></div>
    <!-------------截图弹窗-------------->
    <div id="screen-shot-window" v-if="pageState.isSrcShot">
      <img id="screen-shot" :src="pageState.srcShot">
      <button id="close-screen-shot-window-button" @click="navbarFuc.cleanScreenShot">×</button>
    </div>
    <!-------------提示-------------->
    <p class="tip" :style="tip.tipStyle">{{ tip.tipText }}</p>
    <!-------------版权-------------->
    <CopyRight></CopyRight>
    <!-------------固定界面出口-------------->
    <div id="teleport-root"></div>
    <!-----------------------菜单-------------------------->
    <Menu></Menu>
    <!-----------------------导航栏-------------------------->
    <Navbar></Navbar>
    <!-----------------------登录弹窗-------------------------->
    <LoginWin></LoginWin>
    <!-----------------------路由出口-------------------------->
    <router-view v-slot="{ Component, route }">
      <transition name="page-cover-slide">
        <div :key="route.path" class="page-cover-slide-view">
          <component :is="Component" />
        </div>
      </transition>
    </router-view>
  </div>
</template>
<script setup>
import { onMounted, onUnmounted } from 'vue';
import {
  tip, onGlobalClick,
  navbarFuc, pageState, initPage,
  userModule, debounce, updateAspectRatio, localDB
} from './utils/index';
import { useHead } from "@vueuse/head"
import CopyRight from './components/CopyRight.vue';
import Menu from './components/Menu.vue';
import Navbar from './components/Navbar.vue';
import LoginWin from './components/LoginWin.vue';


useHead({
  title: () => pageState.currentTitle,
  meta: [{ name: "description", content: () => pageState.currentDesc }]
})

// ------------------------------
// 生命周期
// ------------------------------
onMounted(async () => {
  await Promise.all([
    initPage(),
    userModule.initUser(),
    localDB.getUpdateColumn()
  ]);
  window.addEventListener(
    'click',
    onGlobalClick
  )
  window.addEventListener(
    'resize',
    debounce(updateAspectRatio, 150)
  )
})


onUnmounted(() => {
  navbarFuc.disconnectCollSSE()
  window.removeEventListener(
    'click',
    onGlobalClick
  )
  window.removeEventListener(
    'resize',
    debounce(updateAspectRatio, 150)
  )
})
</script>