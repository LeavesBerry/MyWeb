<template>
    <div id="navbar" :style="pageState.navbar">

      <div class="navbar-decoration" aria-hidden="true">
        <svg class="navbar-ornament-1" viewBox="0 0 1000 80" preserveAspectRatio="none">
          <path class="ornament-line ornament-line--soft" d="M8 5H992 M8 75H992" />
          <path class="ornament-line" d="M18 9H982 M18 71H982" />
          <g class="ornament-mid">
            <path d="M310 40H388 M612 40H690" />
            <path d="M215 40H285 M715 40H785" />
            <path d="M112 40H188 M812 40H888" />
            <path d="M64 40H92 M908 40H936" />
            <path d="M292 40H302 M698 40H708" />
            <path d="M195 40H205 M795 40H805" />
            <path d="M99 40H105 M895 40H901" />
            <path class="ornament-node" d="M304 40l6-5 6 5-6 5z M684 40l6-5 6 5-6 5z" />
            <path class="ornament-node ornament-node--small"
              d="M282 40l3-3 3 3-3 3z M712 40l3-3 3 3-3 3z
                 M185 40l3-3 3 3-3 3z M812 40l3-3 3 3-3 3z
                 M89 40l3-3 3 3-3 3z M908 40l3-3 3 3-3 3z" />
          </g>

          <g class="ornament-center-flourish">
            <path d="M420 40H458 M542 40H580" />
            <path d="M458 40C469 40 472 31 480 27C474 36 477 40 486 40" />
            <path d="M542 40C531 40 528 31 520 27C526 36 523 40 514 40" />
            <path d="M466 40C475 46 480 50 489 51C483 46 480 42 480 38" />
            <path d="M534 40C525 46 520 50 511 51C517 46 520 42 520 38" />
            <path d="M451 40l7-6 7 6-7 6z M535 40l7-6 7 6-7 6z" />
          </g>
          <!-- 中央宝石简化为纯线条棱形 -->
          <g class="ornament-diamond">
            <path d="M500 17L523 40L500 63L477 40Z" />
            <path d="M500 23L517 40L500 57L483 40Z" />
            <path d="M500 29L511 40L500 51L489 40Z" />
            <path d="M500 17V23 M523 40H517 M500 63V57 M477 40H483" />
          </g>
        </svg>
        <svg class="navbar-ornament-2" viewBox="0 0 1000 80" preserveAspectRatio="none">
          <g class="ornament-corner ornament-corner--left">
            <path d="M8 5L23 5L34 16L46 5H77L87 15L98 5H124" />
            <path d="M8 75L23 75L34 64L46 75H77L87 65L98 75H124" />

            <path d="M47 9L56 18L66 9M47 71L56 62L66 71" />
            <path d="M74 9L83 18L92 9M74 71L83 62L92 71" />
          </g>
        </svg>
        <svg class="navbar-ornament-3" viewBox="0 0 1000 80" preserveAspectRatio="none">
          <g class="ornament-corner ornament-corner--right" transform="translate(1000 0) scale(-1 1)">
            <path d="M8 5L23 5L34 16L46 5H77L87 15L98 5H124" />
            <path d="M8 75L23 75L34 64L46 75H77L87 65L98 75H124" />

            <path d="M47 9L56 18L66 9M47 71L56 62L66 71" />
            <path d="M74 9L83 18L92 9M74 71L83 62L92 71" />
          </g>

          
        </svg>
      </div>


      <input id="search-input" type="text" placeholder="查找……" v-model="pageState.searchKey" />
      <button id="search-button" @click="navbarFuc.DoSearch">GO</button>

      <div id="navbar-fuction-button-box">
        <!-------------指令-------------->
        <button class="navbar-function-button" id="command-button"
          :style="{ color: !pageState.isCmdClosed ? 'red' : 'var(--secondary-color)' }"
          @click="navbarFuc.toggleCmdUI" aria-label="指令">
          <svg class="navbar-function-icon" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M8.5 21L15.5 3"
              fill="currentColor" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"></path>
          </svg>
        </button>
        <!-------------分享-------------->
        <button class="navbar-function-button" id="share-button" @click="navbarFuc.toggleShare"
          :style="pageState.shareStyle">
          <svg class="navbar-function-icon" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"
            aria-hidden="true" v-if="pageState.isShareClosed">
            <path d="M18 8a3 3 0 1 0-2.83-4A3 3 0 0 0 15 5c0 .18.02.35.05.52L8.91 9.1A3 3 0 0 0 7 8.4a3 3 0 1 0 1.91 5.31l6.14 3.58A3 3 0 0 0 15 18a3 3 0 1 0 .95-2.18L9.8 12.24A3.2 3.2 0 0 0 10 11c0-.43-.09-.84-.25-1.21l6.12-3.57A3 3 0 0 0 18 8Z"
              fill="currentColor"></path>
          </svg>
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="currentColor" 
            v-if="!pageState.isShareClosed" id="share-qr-icon">    
            <!-- 左上 -->
            <path fill-rule="evenodd" d="M0 0H15V15H0V0ZM3 3V12H12V3H3Z"/>
            <rect x="5" y="5" width="5" height="5"/>
            <!-- 右上 -->
            <path fill-rule="evenodd" d="M17 0H32V15H17V0ZM20 3V12H29V3H20Z"/>
            <rect x="22" y="5" width="5" height="5"/>  
            <!-- 左下 -->
            <path fill-rule="evenodd" d="M0 17H15V32H0V17ZM3 20V29H12V20H3Z"/>
            <rect x="5" y="22" width="5" height="5"/>
            <!-- 右下 -->
            <path fill-rule="evenodd" d="M17 17H32V32H17V17ZM20 20V29H29V20H20Z"/>
            <rect x="23" y="23" width="3" height="3"/>    
          </svg>
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" 
            v-if="!pageState.isShareClosed" id="share-link-icon">
            <path d="M7.2 14.7 L4.9 17 C2.4 19.5 2.4 23.5 4.9 26 C7.4 28.5 11.4 28.5 13.9 26 L20.7 19.2 C23.2 16.7 23.2 12.7 20.7 10.2 C18.8 8.3 16 7.8 13.6 8.9"
              stroke="currentColor" stroke-width="3.4" stroke-linecap="square" stroke-linejoin="round"/>
            <path d="M11.4 17.8 C9.1 15.3 9.2 11.5 11.6 9.1 L17.8 2.9 C20.3 0.4 24.3 0.4 26.8 2.9 C29.3 5.4 29.3 9.4 26.8 11.9 L23.9 14.8"
              stroke="currentColor" stroke-width="3.4" stroke-linecap="square" stroke-linejoin="round"/>
            <path d="M18.1 24.7H29" stroke="currentColor" stroke-width="3.4" stroke-linecap="square"/>
          </svg>   
        </button>
        <!-------------收藏-------------->
        <button class="navbar-function-button" id="collect-button"
          :style="{ color: pageState.isCollected ? 'var(--thirdary-color)' : '' }"
          @click="navbarFuc.toggleColl" aria-label="收藏">
          <svg class="navbar-function-icon" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M12 2.8C12.8 7.8 16.2 11.2 21.2 12C16.2 12.8 12.8 16.2 12 21.2C11.2 16.2 7.8 12.8 2.8 12C7.8 11.2 11.2 7.8 12 2.8Z"
              fill="currentColor"></path>
          </svg>
        </button>
        <!-------------截图-------------->
        <button class="navbar-function-button" id="scrshot-button"
          @click="navbarFuc.createScreenshot" aria-label="截图">
          <svg class="navbar-function-icon" viewBox="0 0 24 24" aria-hidden="true">
            <rect x="4.5" y="4.5" width="15" height="15" rx="0.8"
              fill="none" stroke="currentColor" stroke-width="2"></rect>
            <path d="M19.5 4.5V19.5H4.5Z" fill="currentColor"></path>
          </svg>
        </button>   
        <!-------------主题-------------->
        <button class="navbar-function-button" id="theme-button"
          @click="navbarFuc.toggleTheme" aria-label="切换颜色主题">
          <svg class="navbar-function-icon" viewBox="0 0 24 24" aria-hidden="true">
            
          </svg>
        </button>
      </div>
    </div>
    <!------------------指令面板------------------->
    <div id="command-menu" v-if="!pageState.isCmdClosed">
      <p class="none-select" id="command-title">指令面板</p>
      <button class="none-select" id="close-command" @click="navbarFuc.toggleCmdUI">×</button>
      <input id="cmd-input" v-model="pageState.cmdInputValue" @keyup.enter="navbarFuc.executeCmd(cmdOutputBox)"
      placeholder="请输入指令 | 按键盘<Enter>或右侧<RUN>执行">
      <button class="none-select"
      id="execute-cmd-button" @click="navbarFuc.executeCmd(cmdOutputBox)">RUN</button>
      <div id="cmd-output-box" ref="cmdOutputBox">
        <p id="cmd-output">{{ pageState.cmdOutputText }}</p>
      </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import { navbarFuc, pageState } from '../utils/index.js';

const cmdOutputBox = ref(null)
</script>

<style scoped>
#navbar {
    width: 100vw;
    height: var(--navbar-height);
    position: fixed;
    top: 0;
    left: 0;
    z-index: 12;
    background: #3b1f09;
    transform-origin: left top;
    box-shadow: 0 0 25px rgba(74, 64, 48, 1);
    overflow: hidden;
    isolation: isolate;
}

#navbar> :not(#bio) {
    -webkit-user-select: none;
    user-select: none;
}

#search-input {
    position: fixed;
    top: 4.6px;
    left: 10vw;
    box-sizing: border-box;
    padding: 0 18.3px;
    width: 16vw;
    height: 27.4px;
    border: 2.3px solid var(--primary-color);
    border-radius: 13.7px 0 0 13.7px;
    background: rgba(0, 0, 0, 0);
    outline: none;
    color: var(--primary-color);
    font-size: 13.7px;
    transform-origin: right;
}
#search-input::placeholder {
    color: rgba(255, 243, 208, 0.5);
}

#search-button {
    position: fixed;
    top: 4.6px;
    left: calc(26vw - 2.3px);
    width: 40px;
    height: 27.4px;
    border: 2.3px solid var(--primary-color);
    border-radius: 0 13.7px 13.7px 0;
    background: rgba(0, 0, 0, 0);
    font-size: 13.7px;
    color: var(--primary-color);
    cursor: pointer;
    transform-origin: left;
}

#search-sign {
    width: 13.7px;
    height: 13.7px;
}

#navbar-fuction-button-box {
    position: fixed;
    top: 8.7px;
    right: 10px;
    height: 19.2px;
    width: auto;
    display: flex;
    gap: 4.6px;
    flex-direction: row-reverse;
}

.navbar-function-button {
    box-sizing: border-box;
    width: 19.2px;
    height: 19.2px;
    border-radius: 3.5px;
    border: none;
    background: var(--primary-color);
    color: #5A191B;
    cursor: pointer;
    display: grid;
    place-items: center;
    overflow: hidden;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

.navbar-function-icon {
    display: block;
    display: inline-block;
    width: 24px;
    height: 24px;
    transform-origin: center;
    transform: scale(0.7);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    pointer-events: none;
}

#share-qr-icon,
#share-link-icon {
    width: 12.6px;
    height: 12.6px;
}
#share-link-icon {
    transform: translateY(8%);
}

#screen-shot-window {
    position: fixed;
    inset: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100vw;
    height: 100vh;
    z-index: 9999;
}

#screen-shot {
    width: 70vw;
    height: 70vh;
}

#close-screen-shot-window-button {
    position: absolute;
    top: 10vh;
    right: 10%;
    font-size: 36.6px;
    color: #5A191B;
    background: none;
    border: none;
}

#share-button {
    transition: width 0.3s ease, padding 0.3s ease;
}

#command-button {
    padding: 0;
}

#command-menu {
    position: fixed;
    top: var(--navbar-height);
    right: 0;
    z-index: 999;
    width: 70vw;
    height: 274.2px;
    background: var(--primary-color);
    border: 5px solid var(--secondary-color);
    transition: transform 0.8s ease;
}

#command-title {
    width: 70vw;
    height: 27.4px;
    margin-top: 5px;
    font-size: 18.3px;
    font-weight: 400;
    text-align: center;
    color: var(--primary-color);
}

#close-command {
    position: absolute;
    top: 0;
    right: 0;
    border: none;
    width: 27.4px;
    height: 27.4px;
    font-size: 27.4px;
    background-color: transparent;
    color: var(--secondary-color);
}

#cmd-input {
    position: absolute;
    top: 36.6px;
    left: 5%;
    width: 80%;
    height: 22.8px;
    padding-left: 1%;
    color: var(--secondary-color);
    background-color: transparent;
    border: 2px solid var(--secondary-color);
    outline: none;
}
#cmd-input::placeholder {
    color: rgba(0, 36, 55, 0.5);
    font-weight: 400;
}

#execute-cmd-button {
    position: absolute;
    top: 36.6px;
    left: 85%;
    width: 10%;
    height: 22.8px;
    cursor: pointer;
    border: 2px solid var(--secondary-color);
    background-color: transparent;
    color: var(--secondary-color);
    font-weight: 600;
}

#cmd-output-box {
    position: absolute;
    top: 68.6px;
    left: 5%;
    width: 90%;
    height: 191.9px;
    overflow-x: hidden;
    overflow-y: auto;
}

#cmd-output {
    position: absolute;
    inset: 0;
    width: 100%;
    height: auto;
    font-size: 13.7px;
    font-weight: 400;
    word-break: break-all;
    word-wrap: break-word;
    white-space: pre-line;
    text-align: left;
    -webkit-user-select: text;
    user-select: text;
    color: var(--secondary-color);
}

.navbar-decoration {
    position: absolute;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    color: #d7b35f;
}

.navbar-decoration svg {
    position: absolute;
    top: 0;
    display: block;
    height: 100%;
}

.navbar-ornament-1 { width: 100%; }
.navbar-ornament-2 { left: 0; width: 1600px; }
.navbar-ornament-3 { right: 0; width: 1600px; }

.navbar-ornament path {
    vector-effect: non-scaling-stroke;
}

.ornament-line,
.ornament-corner,
.ornament-mid,
.ornament-center-flourish,
.ornament-diamond {
    fill: none;
    stroke: currentColor;
    stroke-width: 1.15;
    stroke-linecap: square;
    stroke-linejoin: miter;
}
.ornament-line--soft { opacity: .48; }
.ornament-corner { opacity: .78; }
.ornament-mid { opacity: .82; }

.ornament-node {
    fill: #3b1f09;
    stroke: currentColor;
    stroke-width: 1;
}
.ornament-node--small { opacity: .8; }
.ornament-center-flourish { opacity: .88; }
.ornament-diamond {
    fill: none;
    stroke-width: 1.25;
    opacity: .96;
}

#search-input,
#search-button,
#navbar-fuction-button-box {
    z-index: 2;
}
#search-input,
#search-button {
    background-color: #3b1f09;
}

@media (min-width: 1px) and (orientation: portrait) {
    :root {
        --navbar-height: 45.7px;
    }
    .navbar-function-button {
        transform: scale(1.2);
    }
    #navbar-fuction-button-box {
        transform: translateX(-1.5px);
        gap: 8px;
    }
    #scrshot-button .navbar-function-icon {
        transform: translate(0.5px, 0.5px);
    }
	  #search-input {
        display: none;
    }
    #search-button {
        display: none;
    }
}

@media (prefers-color-scheme: dark) {
    #navbar {
        background: #f8e6b4;
        box-shadow: 0 0 25px #f8e6b4;
    }
    .navbar-function-button {
        color: #fff3d0;
    }
    #search-input::placeholder {
        color: rgba(58,37,26, 0.5);
    }
    #close-screen-shot-window-button {
        color: #c0ae93;
    }
    #cmd-input::placeholder {
        color: rgba(255, 243, 208, 0.5);
    }
    .navbar-decoration {
        color: #9a6b2e;
    }
    #search-input,
    #search-button {
        background-color: #f8e6b4;
    }
    .ornament-node {
        fill: #f8e6b4;
    }
}

@media (max-width: 900px) {
    .ornament-center-flourish { opacity: .55; }
    .ornament-mid { opacity: .62; }
}
</style>