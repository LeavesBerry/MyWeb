import { createApp } from 'vue'
import { createHead } from '@vueuse/head'
import './style.css'
import App from './App.vue'
import router from './router'
import axios from 'axios'
import { api, refreshApi } from './utils/api.js'
import { userState, updatePersistFields, persistConfig, loginModule } from './utils/index.js'

import './assets/basis.css'
import './assets/config.css'

import NProgress from 'nprogress'
import 'nprogress/nprogress.css'

// ------------------------------
// 进度条
// ------------------------------
NProgress.configure({
    showSpinner: false,
    trickleSpeed: 100,
    minimum: 0.1
})

const app = createApp(App)
const head = createHead()


api.interceptors.request.use(config => {
    const userToken = userState.userAccessToken;

    if (userToken && userToken !== 'visitor') {
        config.headers.Authorization = `Bearer ${userToken}`
    }

    return config
})

window.axios = axios

let isRefreshing = false
let requestQueue = []

api.interceptors.response.use(
  _response_ => _response_,
  async _error_ => {
    if (!_error_.response) {
      return Promise.reject(_error_)
    }
    const originalRequest = _error_.config


    if (_error_.response.status !== 401 || originalRequest._retry) {
      return Promise.reject(_error_)
    }

    if (isRefreshing) {
      return new Promise((resolve, reject) => {
        requestQueue.push({ resolve, reject, config: originalRequest })
      })
    }

    originalRequest._retry = true
    isRefreshing = true

    try {
      const result = await refreshApi.post("/api/refreshToken", {}, {
        _retry: true
      })
      console.log(result)
      const newAccessToken = result.data.access_token
      await updatePersistFields(userState, {
        userAccessToken: newAccessToken,
      }, persistConfig)

      requestQueue.forEach(({ resolve, reject, config }) => {
        config.headers = config.headers || {}
        config.headers.Authorization = `Bearer ${newAccessToken}`
        resolve(api(config))
      })
      requestQueue = []

      originalRequest.headers = originalRequest.headers || {}
      originalRequest.headers.Authorization = `Bearer ${newAccessToken}`
      return api(originalRequest)

    } catch (refreshError) {
      loginModule.openLoginWindow()
      await updatePersistFields(userState, {
        userAccessToken: null,
        isLogined: false
      }, persistConfig)

      requestQueue.forEach(({ reject }) => {
        reject(refreshError)
      })
      requestQueue = []

      return Promise.reject(refreshError)
    } finally {
      isRefreshing = false
    }
  }
)



app.use(router)
app.config.globalProperties.$api = api
app.use(head)
app.mount('#app')
