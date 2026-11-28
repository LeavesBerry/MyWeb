<template>
    <div id="login-window" :style="loginModule.window">
      <!--复用visitorEntry属性更为方便-->
      <div id="enter-tip" :style="loginModule.visitorEntry">
        <p>-----选择您进入本站的方式-----</p>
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