<template>
    <div id="menu-box" :class="pageState.isMenuClosed ? 'parent-prevent' : ''" @click="menuFuc.toggleMenu"
      :style="pageState.menuBox">

      <!------------------用户信息------------------->
      <div id="user_info">
        <img id="avatar" :src="userState.avatarUrl" @click="userModule.changeAvatar">
        <p id="name">{{ userState.userName }}</p>
        <p id="bio" @click="userModule.changeBio">{{ userState.bio }}</p>
        <div id="level">
          <p>XP: Lv{{ userState.level }}</p>
          <div id="xp-process" :style="{ '--progress-width' : xpProgress }"></div>
        </div>
      </div>

      <!------------------菜单边框装饰------------------->
      <!-------------星星-------------->
      <span v-for="index in 8" class="menu-star" :class="`s${index}`" :key="index">
        <svg class="navbar-function-icon" viewBox="0 0 24 24" aria-hidden="true">
          <path d="M12 2.8C12.8 7.8 16.2 11.2 21.2 12C16.2 12.8 12.8 16.2 12 21.2C11.2 16.2 7.8 12.8 2.8 12C7.8 11.2 11.2 7.8 12 2.8Z"
            fill="currentColor"></path>
        </svg>
      </span>
      <!-------------线条-------------->
      <svg width="100%" height="100%" class="menu-line">
        <line x1="27.2px" y1="11px" x2="250px" y2="11px" stroke="currentColor" stroke-width="1" />
        <line x1="10px" y1="27.42px" x2="10px" y2="392px" stroke="currentColor" stroke-width="1" />
        <line x1="268px" y1="27.42px" x2="268px" y2="392px" stroke="currentColor" stroke-width="1" />
        <line x1="27.2px" y1="410px" x2="250" y2="410px" stroke="currentColor" stroke-width="1" />
        <line x1="10px" y1="100px" x2="268px" y2="100px" stroke="currentColor" stroke-width="1" />
      </svg>

      <!-------------------菜单按钮------------------->
      <div id="menu-function-button-box">
        <button class="menu-function-button" @click="goPage('/Email')">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <rect x="4" y="7" width="24" height="18" rx="2"></rect>
            <path d="M5 9l11 8 11-8"></path>
          </svg>
          <span>邮箱</span>
        </button>

        <button class="menu-function-button" @click="goPage('/Collect')">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <path d="M16 4.5l3.5 7.1 7.8 1.1-5.6 5.5 1.3 7.8-7-3.7-7 3.7 1.3-7.8-5.6-5.5 7.8-1.1z"></path>
          </svg>
          <span>收藏夹</span>
        </button>

        <button class="menu-function-button" @click="goPage('/Setting')">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <circle cx="16" cy="16" r="4"></circle>
            <path
              d="M16 3.5v4M16 24.5v4M3.5 16h4M24.5 16h4M7.2 7.2l2.8 2.8M22 22l2.8 2.8M24.8 7.2L22 10M10 22l-2.8 2.8">
            </path>
            <circle cx="16" cy="16" r="9"></circle>
          </svg>
          <span>设置</span>
        </button>

        <button class="menu-function-button" @click="goPage('/')">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <path d="M5 15.5L16 6l11 9.5"></path>
            <path d="M8 14v12h16V14M13 26v-7h6v7"></path>
          </svg>
          <span>主页</span>
        </button>

        <button class="menu-function-button" @click="goPage('/Announce')">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <path d="M5 14v5h5l11 5V9l-11 5z"></path>
            <path d="M10 19l2 7h4l-2-6M24 12c2 2 2 6 0 8"></path>
          </svg>
          <span>公告栏</span>
        </button>

        <button class="menu-function-button" @click="goPage('/History')">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <circle cx="16" cy="16" r="11"></circle>
            <path d="M16 9v7l5 3"></path>
          </svg>
          <span>历史</span>
        </button>

        <button class="menu-function-button">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <circle cx="16" cy="16" r="11"></circle>
            <path d="M12.5 12a3.7 3.7 0 017-1.7c1.4 3.4-3.5 4.1-3.5 7.2"></path>
            <path d="M16 23h.01"></path>
          </svg>
          <span>帮助</span>
        </button>

        <button class="menu-function-button" @click="goPage('/Feedback')">
          <span class="menu-function-symbol" aria-hidden="true">@</span>
          <span>反馈箱</span>
        </button>

        <button class="menu-function-button" @click="goPage('/Protocol')">
          <span class="menu-function-symbol" aria-hidden="true">#</span>
          <span>协议</span>
        </button>

        <button class="menu-function-button" style="border-radius:0 0 0 3vh" @click="goPage('/Sponsor')">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <path d="M7 17l6 6L25 9"></path>
          </svg>
          <span>支持</span>
        </button>

        <button class="menu-function-button" @click="goPage('/CmdColumn')">
          <span class="menu-function-symbol menu-function-symbol--code" aria-hidden="true">&lt;/&gt;</span>
          <span>指令表</span>
        </button>

        <button class="menu-function-button" @click="userState.isLogined ?
          loginModule.logout() : (loginModule.openLoginWindow(), loginModule.memberEnter())" 
          style="border-radius:0 0 3vh 0">
          <svg class="menu-function-icon" viewBox="0 0 32 32" aria-hidden="true">
            <path d="M27 16H7M14 9l-7 7 7 7"></path>
          </svg>
          <span>{{ userState.isLogined ? '登出' : '登入' }}</span>
        </button>
      </div>
    </div>

    <!------------------菜单按钮------------------->
    <button class="menu-button" id="button-left-up" :style="pageState.leftUp"></button>
    <button class="menu-button" id="button-left-down" :style="pageState.leftDown"></button>
    <button class="menu-button" id="button-right-up" :style="pageState.rightUp"></button>
    <button class="menu-button" id="button-right-down" :style="pageState.rightDown"></button>
</template>

<script setup>
import { computed } from 'vue';
import { useGoPage, menuFuc, pageState,
  userState, userModule, loginModule
} from '../utils/index.js';

const { goPage, backPage, goPageByName } = useGoPage()

const xpProgress = computed(() => {
  const val = (userState.xp / 1000) * 100
  return Math.max(0, Math.min(100, val)) + '%'
})
</script>