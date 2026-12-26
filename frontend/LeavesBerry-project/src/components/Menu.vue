<template>
    <div id="menu-box" :class="pageState.isMenuClosed ? 'parent-prevent folded' : 'unfolded'" @click="menuFuc.toggleMenu">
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
        <line x1="23px" y1="11.2px" x2="254px" y2="11.2px" stroke="currentColor" stroke-width="1" />
        <line x1="10.6px" y1="26px" x2="10.6px" y2="396px" stroke="currentColor" stroke-width="1" />
        <line x1="268px" y1="26px" x2="268px" y2="396px" stroke="currentColor" stroke-width="1" />
        <line x1="23px" y1="409px" x2="254px" y2="409px" stroke="currentColor" stroke-width="1" />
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
    <div id="menu-button-box" :class="pageState.isMenuClosed ? 'folded' : 'unfolded'">
      <!------------------菜单按钮------------------->
      <button class="menu-button" id="button-left-up"></button>
      <button class="menu-button" id="button-left-down"></button>
      <button class="menu-button" id="button-right-up"></button>
      <button class="menu-button" id="button-right-down"></button>
    </div>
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

<style scoped>
#menu-box {
    position: fixed;
    top: 6.4px;
    left: 10.4px;
    width: 278.8px;
    height: 420.4px;
    background: var(--primary-color);
    box-sizing: content-box;
    border: 2.5px solid var(--thirdary-color);
    border-radius: 3.6px;
    transition: transform 0.5s cubic-bezier(0.34,1.2,0.64,1);
    transform-origin: left top;
}

#menu-box.folded {
    transform: scale(0.09, 0.06);
    opacity: 0;
    z-index: 23;
}

#menu-box.unfolded {
    transform: scale(0.8);
    opacity: 1;
    z-index: 21;
}

#menu-button-box {
    position: fixed;
    top: 6.4px;
    left: 10.4px;
    background: none;
    box-sizing: content-box;
    border: none;
    transition: width 0.5s cubic-bezier(0.34,1.2,0.64,1),
     height 0.5s cubic-bezier(0.34,1.2,0.64,1);
    transform-origin: left top;
    pointer-events: none;
}

#menu-button-box.folded {
      width: 24px;
      height: 24px;
      z-index: 21;
}

#menu-button-box.unfolded {
    width: 225.5px;
    height: 338.8px;
    z-index: 23;
}

.menu-button {
    width: 11.4px;
    height: 11.4px;
    background: var(--thirdary-color);
    border: none;
    border-radius: 2px;
    z-index: 22;
    transition: transform 0.5s cubic-bezier(0.34,1.2,0.64,1);
    transform-origin: center;
    position: absolute;
    cursor: pointer;
}

#button-left-up {
    top: 0px;
    left: 0px;
    transform-origin: 0 0;
}
#button-left-down {
    bottom: 0px;
    left: 0px;
    transform-origin: 0 100%;
}
#button-right-up {
    top: 0px;
    right: 0px;
    transform-origin: 100% 0;
}
#button-right-down {
    bottom: 0px;
    right: 0px;
    transform-origin: 100% 100%;
}

.menu-star {
  display: inline-block;
  width: 24px;
  height: 24px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  position: absolute;
  color: var(--thirdary-color);
}

.navbar-function-icon {
  width: 24px;
  height: 24px;
}


.menu-line {
    color: var(--thirdary-color);
}

.s1 { top: -0.66px; left: 6px; }
.s2 { top: -0.66px; right: 6px; }
.s3 { top: 6.8px; left: -1.26px; }
.s4 { top: 6.8px; right: -1.26px; }
.s5 { bottom: 6.8px; left: -1.26px; }
.s6 { bottom: -0.66px; left: 6px; }
.s7 { bottom: -0.66px; right: 6px; }
.s8 { bottom: 6.8px; right: -1.26px; }

#avatar {
    position: absolute;
    top: 21px;
    left: 22px;
    width: 54.8px;
    height: 54.8px;
    border-radius: 54.8px;
    border: var(--secondary-color) solid 2px;
}

#name {
    font-size: 18.2px;
    color: var(--secondary-color);
    position: absolute;
    top: 19.6px;
    left: 86.8px;
    font-weight: 600;
    letter-spacing: 2px;
}

#bio {
    position: absolute;
    top: 45.7px;
    left: 86.8px;
    width: 164.5px;
    height: 32px;
    border: var(--secondary-color) solid 1px;
    padding: 3.66px 0 0 5px;
    font-size: 10.5px;
    line-height: 14.6px;
    color: var(--secondary-color);
    text-align: left;
    font-weight: 400;
}

#level {
    position: absolute;
    top: 77.7px;
    left: 27.4px;
    width: 137.1px;
    height: 10.5px;
    align-items: center;
}

#level p {
    font-size: 10px;
    color: var(--secondary-color);
    position: absolute;
    left: -3px;
    font-weight: 600;
    letter-spacing: 3px;
}

#xp-process {
    --progress-width: 0%;
    position: absolute;
    top: 8.2px;
    left: 59.4px;
    border: var(--secondary-color) solid 1px;
    width: 164.5px;
    height: 6.9px;
}

#xp-process::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    height: 100%;
    width: var(--progress-width);
    background: var(--secondary-color);
}

#menu-function-button-box {
    width: 246.8px;
    height: 297.1px;
    position: absolute;
    bottom: 18.3px;
    left: 18.3px;
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
}

.menu-function-button {
    width: 78.7px;
    height: 70.8px;
    margin: 2.3px 0 0;
    padding: 6.9px 3.66px 5.0px;
    border: none;
    overflow: hidden;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 3.66px;
    font-size: 13.7px;
    line-height: 1;
    font-weight: 800;
    text-align: center;
    background-color: var(--secondary-color);
    color: var(--primary-color);
    cursor: pointer;
}

.menu-function-button > span:last-child {
    display: block;
    max-width: 100%;
    white-space: nowrap;
}

.menu-function-icon,
.menu-function-symbol {
    width: 29.2px;
    height: 29.2px;
    flex: 0 0 29.2px;
    color: var(--primary-color);
}

.menu-function-icon {
    display: block;
    fill: none;
    stroke: currentColor;
    stroke-width: 2;
    stroke-linecap: round;
    stroke-linejoin: round;
    overflow: visible;
}

.menu-function-symbol {
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: Consolas, Monaco, "Courier New", monospace;
    font-size: 25.6px;
    line-height: 1;
    font-weight: 400;
}

.menu-function-symbol--code {
    font-size: 17.4px;
    letter-spacing: -0.9px;
}

@media (min-width: 1px) and (orientation: portrait) {
    #menu-box.folded {
        transform: scale(0.12, 0.08);
        width: 278.8px;
        height: 422.6px;
    }
    #menu-button-box .unfolded {
        width: 225.5px;
        height: 341.4px;
    }
}
</style>