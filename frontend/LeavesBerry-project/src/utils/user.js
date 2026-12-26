import { reactive } from "vue"
import { showTips } from "./basis"
import { disposeReturn, apiRequest } from "./request"
import { pageState } from "./page"
import { navbarFuc } from "./navbar"
import {
    persistConfig,
    restorePersist,
    setupPersist,
    updatePersistFields,
    removePersistFields
} from "./persist"
import { ROOTPATH } from "../router"
import { localDB } from "./cache"
import NProgress from "nprogress"

const DEFAULT_USER_INFO = {
    isLogined: false,
    userName: "未登录",
    userId: null,
    userEmail: null,
    bio: "你好,世界!",
    userAccessToken: null,
    avatarUrl: ROOTPATH + "/static/avatar/default_avatar_1.jpg",
    level: 0,
    xp: 0
}
const VISITOR_USER_INFO = {
    isLogined: false,
    userName: "访客",
    userId: 0,
    userEmail: null,
    bio: "你好,世界!",
    userAccessToken: 'visitor',
    avatarUrl: ROOTPATH + "/static/avatar/default_avatar_1.jpg",
    level: 0,
    xp: 0
}

export const userState = reactive({ ...DEFAULT_USER_INFO })

export const userModule = reactive({
    getToken() {
        return userState.userAccessToken
    },
    async setToken(token) {
        await updatePersistFields(userState, { userAccessToken: token }, persistConfig)
    },
    async updateUserInfo(data) {
        await updatePersistFields(userState, {
            userName: data.user_name,
            userId: data.user_id,
            userEmail: data.user_email,
            bio: data.bio,
            avatarUrl: data.avatar_url,
            level: data.level,
            xp: data.xp,
            isLogined: data.is_logined
        }, persistConfig)
    },
    async resetUserInfo() {
        await updatePersistFields(userState, { ...DEFAULT_USER_INFO }, persistConfig)
        await localDB.clearExpiredCache()
        await localDB.deleteCache('coll_list_cache')
    },
    async clear() {
        await this.resetUserInfo()
        await removePersistFields(Object.keys(persistConfig), persistConfig)
        await localDB.clearExpiredCache()
    },
    async initUser({ forceRefresh = false } = {}) {
        await restorePersist(userState, persistConfig)
        await setupPersist(userState, persistConfig)
        const token = this.getToken()
		console.log(token)
        if (!token) {
            loginModule.openLoginWindow()
            return
        }
        if (token === "visitor") return
        if (!forceRefresh && userState.isLogined) {
            await navbarFuc.initColl()
            return
        }
        try {
            const res = await apiRequest.getUserInfo()
            if (disposeReturn(res)) {
                this.clear()
                loginModule.openLoginWindow()
                return
            }
            await this.updateUserInfo(res)
            if (userState.isLogined) {
                await navbarFuc.getAllColl()
                // 开始跨端监听
                navbarFuc.connectCollSSE()
            }
            await navbarFuc.initColl()
        } catch (error) {
            showTips(error)
            throw error
        }
    },
    async changeBio() { },
    async changeXp(change) {
        const oldLevel = userState.level
        const totalXp = 1000 * userState.level + userState.xp + change
        const newLevel = Math.floor(totalXp / 1000)
        const newXp = totalXp % 1000
        await updatePersistFields(userState, {
            level: newLevel,
            xp: newXp
        }, persistConfig)
        showTips(change >= 0
            ? `获得${change}点经验`
            : `失去${Math.abs(change)}点经验`)
        if (newLevel > oldLevel) showTips(`恭喜您升级到${newLevel}级`)
    }
})

export const loginModule = reactive({
    inputCode: "",
    inputEmail: "",
    inputName: "",
    inputPw: "",
    window: "",
    memberEntry: {},
    visitorEntry: {},
    memberSign: {},
    infoInput: {},
    isCodeSent: false,
    openLoginWindow() {
        this.window = { display: "block" }
        pageState.showFilter = true
    },
    closeLoginWindow() {
        this.window = { display: "none" }
        pageState.showFilter = false
    },
    async visitorEnter() {
        NProgress.start()
        await updatePersistFields(userState, { ...VISITOR_USER_INFO }, persistConfig)
        showTips("您已以访客身份进入")
        this.closeLoginWindow()
        NProgress.done()
    },
    memberEnter() {
        this.memberEntry = { transform: "scale(2.04,1)" }
        this.memberSign = { display: "none" }
        this.infoInput = { display: "block" }
        this.visitorEntry = { display: "none" }
    },
    rechoose() {
        this.memberEntry = { transform: "none" }
        this.memberSign = { display: "block" }
        this.infoInput = { display: "none" }
        setTimeout(() => {
            this.visitorEntry = { display: "block" }
        }, 500)
    },
    async sendCode() {
        const email = this.inputEmail
        if (!email) return
        if (!disposeReturn(await apiRequest.sendCode(email))) {
            this.isCodeSent = true
        }
    },
    async login() {
        const data = {
            user_email:
                this.inputEmail,
            password:
                this.inputPw
        }
        NProgress.start()
        this.rechoose()
        this.closeLoginWindow()
        const res = await apiRequest.login(data)
        if (disposeReturn(res)) {
            showTips(`登录失败,由于${res.error}`)
            this.openLoginWindow();
            this.memberEnter();
            return
        }
        await userModule.setToken(
            res.access_token
        )
        await userModule.initUser({
            forceRefresh: true
        })
        NProgress.done()
    },
    async logout() {
        try {
            await apiRequest.logout()
        }
        finally {
            // 先关闭旧账号 SSE
            navbarFuc.disconnectCollSSE()
            // 防止另一个账号读到旧账号收藏
            await navbarFuc.clearCollLocal()
            await userModule.clear()
            showTips(
                "您已登出"
            )
            this.openLoginWindow()
        }
    },
    async register() {
        if (!this.isCodeSent) {
            await this.sendCode()
            return
        }

        const pw = this.inputPw.trim()
        const email = this.inputEmail.trim()
        const name = this.inputName.trim()
        const code = this.inputCode.trim()

        const checkList = [[code,"验证码"],[email,"邮箱"],[name,"名称"],
            [pw,"密码"]]
        for (const [val,tip] of checkList) {
            if(val.length < 1) {
                showTips(`请填写${tip}`)
                return
            }
        }
        if (!/[a-zA-Z]/.test(pw) || !/[0,9]/.test(pw)) {
            showTips("密码必须同时包含数字和字符")
            return
        }
        if (pw.length < 8) {
            showTips("密码长度必须大于8个字符")
            return
        }
        if (code.length > 6) {
            showTips("验证码异常")
            return
        }
        const data = {
            user_name: name,
            user_email: email,
            code: code,
            password: pw
        }
        const res = await apiRequest.register(data)
        if (!disposeReturn(res)) {
            await this.login()
        }
    },
    
})
