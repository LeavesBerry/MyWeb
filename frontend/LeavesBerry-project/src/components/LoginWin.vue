<template>
    <div id="login-window" :style="loginModule.window">
      <!--复用visitorEntry属性更为方便-->
      <div id="enter-tip" :style="loginModule.visitorEntry">
        <p>----你希望以何种身份访问----</p>
      </div>

      <!-------------访客登录-------------->    
      <div id="visitor-entry" @click="loginModule.visitorEnter" :style="loginModule.visitorEntry">
        <p id="identification">❖访客❖</p>
        <div class="entry-person entry-person--visitor" aria-hidden="true">
          <span class="entry-person__head"></span>
          <span class="entry-person__neck"></span>
          <span class="entry-person__body"></span>
        </div>
      </div>
      <!-------------成员登录--------------> 
      <div id="member-entry" @click="loginModule.memberEnter" :style="loginModule.memberEntry">
        <p id="identification" :style="loginModule.visitorEntry">❖成员❖</p>
        <div class="entry-person entry-person--member" aria-hidden="true" :style="loginModule.memberSign">
          <span class="entry-person__sparkle"></span>
          <span class="entry-person__head"></span>
          <span class="entry-person__neck"></span>
          <span class="entry-person__body"></span>
        </div>
        <div id="info-input-box" :style="loginModule.infoInput">
          <button id="rechoose" @click.stop="loginModule.rechoose">返回</button>
          <input id="input-email" v-model="loginModule.inputEmail" placeholder="邮箱"
          type="email"></input>
          <input id="input-code" v-model="loginModule.inputCode" placeholder="验证码 | 仅注册须填"
          v-if="loginModule.isCodeSent"></input>
          <input id="input-name" v-model="loginModule.inputName" placeholder="名称 | 仅注册须填"
          v-if="loginModule.isCodeSent"></input>
          <input id="input-password" v-model="loginModule.inputPw" placeholder="密码"
          type="password"></input>
          <button id="register" @click="loginModule.isCodeSent ? loginModule.register() : loginModule.sendCode()">
            {{ loginModule.isCodeSent ? "验证" : "注册" }}</button>
          <button id="login" @click="loginModule.login">登录</button>
        </div>
      </div>
    </div>
</template>

<script setup>
import { loginModule } from '../utils/index.js';
</script>

<style scoped>
.entry-person {
    position: absolute;
    top: 8vh;
    left: 8.6vh;
    width: 20vh;
    height: 32vh;
    pointer-events: none;
    z-index: 2;
}

.entry-person__head,
.entry-person__neck,
.entry-person__body,
.entry-person__sparkle {
    position: absolute;
    display: block;
}

.entry-person__head {
    top: 3vh;
    left: 5vh;
    width: 10vh;
    height: 10vh;
    border-radius: 50%;
}

.entry-person__neck {
    top: 15.6vh;
    left: 8.0vh;
    width: 3.8vh;
    height: 3vh;
    border-radius: 0 0 6vh 6vh;
    z-index: 1;
}

.entry-person__neck::after {
    content: "";
    position: absolute;
    left: 0;
    top: -2vh;
    width: 6vh;
    height: 4vh;
    border-radius: 50%;
    clip-path: polygon(0% 46%, 68% 46%, 68% 100%, 0% 100%);
}

.entry-person--visitor .entry-person__neck {
    background: #18386F;
}

.entry-person--member .entry-person__neck {
    background: #4F8A36;
}

.entry-person--visitor .entry-person__neck::after {
    background: #A9B8C9;
}

.entry-person--member .entry-person__neck::after {
    background: #BEE0A8;
}

.entry-person__body {
    top: 10vh;
    left: 1.3vh;
    width: 0;
    height: 0;
    border-left: 8.7vh solid transparent;
    border-right: 8.7vh solid transparent;
    border-bottom: 24vh solid;
}

.entry-person--visitor .entry-person__head {
    background: #A9B8C9;
}


.entry-person--visitor .entry-person__body {
    border-bottom-color: #A9B8C9;
}

.entry-person--member .entry-person__head {
    background: #BEE0A8;
}


.entry-person--member .entry-person__body {
    border-bottom-color: #BEE0A8;
}

.entry-person--member .entry-person__sparkle {
    top: 0;
    right: 2vh;
    width: 7vh;
    height: 7vh;
    background: #F39AAA;
    z-index: 1001;
    clip-path: polygon(50% 0%, 60% 39%, 100% 50%, 60% 61%, 50% 100%, 40% 61%, 0% 50%, 40% 39%);
}

#login-window {
    position: fixed;
    top: 15vh;
    left: calc(50vw - 40vh);
    height: 50vh;
    width: 80vh;
    border-radius: 5px;
    background-color: #360f10;
    border: 3px solid var(--primary-color);
    padding: 28vh 0 0 0;
    display: none;
    z-index: 999;
    transform: scale(0.8);
    transform-origin: top;
}

#login-window * {
    -webkit-user-select: none;
    user-select: none;
}

#identification {
    margin-top: 4vh;
    height: auto;
    color: var(--secondary-color);
    font-size: 5vh;
    font-weight: 800;
    letter-spacing: 20%;
    text-align: center;
}

#enter-tip {
    position: absolute;
    left: 0;
    top: 55vh;
    width: 80vh;
    height: 30vh;
    color: var(--primary-color);
    text-align: center;
}

#enter-tip p {
    font-size: 5vh;
    font-weight: 800;
    
}

#visitor-entry {
    position: absolute;
    left: 2vh;
    top: 2vh;
    width: 37.2vh;
    height: 50vh;
    background-color: var(--primary-color);
    border-radius: 2px;
}

#visitor-sign {
    position: absolute;
    top: 8vh;
    left: 8.6vh;
    width: 20vh;
    height: auto;
}

#member-entry {
    position: absolute;
    right: 2vh;
    top: 2vh;
    width: 37.2vh;
    height: 50vh;
    border-radius: 2px;
    background-color: var(--primary-color);
    transform-origin: 100% 100%;
    transition: transform 0.4s cubic-bezier(0.34,1.4,0.64,1);
}

#member-entry button {
    border: none;
    background-color: var(--primary-color);
    font-size: 3vh;
    color: var(--secondary-color);
    font-weight: 400;
    
    text-align: center;
    letter-spacing: 2vh;
    transform-origin: 50% 100%;
}

#member-sign {
    position: absolute;
    top: 8vh;
    left: 8.6vh;
    width: 20vh;
    height: auto;
}


#rechoose {
    position: absolute;
    left: -19.5vh;
    bottom: -60vh;
    width: 76vh;
    height: 8vh;
    border-radius: 4vh;
}

#info-input-box {
    display: none;
    transform: scale(0.49, 1);
}

#info-input-box input {
    width: 67vh;
    height: 8vh;
    border: 0.5vh solid #5A191B;
    border-radius: 4vh;
    background-color: rgba(255, 255, 255, 0.4);
    outline: none;
    padding-left: 3vh;
    color: #3a251abc;
    font-size: 3vh;
    font-weight: 400;
    
}

#info-input-box input::placeholder {
    display: flex;
    line-height: 1;
    font-size: 3vh;
    font-weight: 400;
    
    color: #3a251abc;
}

#input-email {
    position: absolute;
    top: 4vh;
    left: -15vh;
}

#input-password {
    position: absolute;
    top: 15vh;
    left: -15vh;
}

#input-name {
    position: absolute;
    top: 26vh;
    left: -15vh;
    display: block;
}

#input-code {
    position: absolute;
    top: 38vh;
    left: -15vh;
    display: block;
}

#login {
    position: absolute;
    bottom: -71vh;
    left: -19.5vh;
    width: 39vh;
    height: 8vh;
    border-radius: 4vh 0 0 4vh;
}


#register {
    position: absolute;
    bottom: -71vh;
    left: 17.5vh;
    width: 39vh;
    height: 8vh;
    border-radius: 0 4vh 4vh 0;
}

@media (min-width: 1px) and (orientation: portrait) {
	#login-window {
        transform: scale(0.5);
    }
}
</style>