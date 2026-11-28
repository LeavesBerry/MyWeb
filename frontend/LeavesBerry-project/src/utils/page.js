import { reactive } from "vue";
import { startTimer, routeListener } from "./route";
import { updateAspectRatio } from "./base";
import { navbarFuc } from "./navbar";

// 页面状态
export const pageState = reactive({
    isMenuClosed: true,
    isCollected: false,
    isShareClosed: true,
    isCmdClosed: true,
    isTransitioning: false,
    isScrShot: false,
    currentUrl: '',
    currentTitle: '',
    currentType: '',
    currentDesc: '',
    showFilter: false,
    leftUp: {},
    leftDown: {},
    rightUp: {},
    rightDown: {},
    menuBox: {},
    navbar: {},
    searchKey: '',
    srcShot: '',
    shareStyle: {},
    cmdInputValue: "",
    cmdOutputText: "",
    themeMode: '',
})

export const pageMetaConfig = {
    "Collect": {
        title: "叶果的木屋 | 收藏",
        type: "other",
        description: '我的收藏'
    },
    "Announce": {
        title: "叶果的木屋 | 公告",
        type: "essay",
        description: '一些公告'
    },
    "Test2": {
        title: "叶果的木屋 | 测试2",
        type: "other",
        description: '用于测试'
    },
    "Protocol": {
        title: "叶果的木屋 | 协议",
        type: "essay",
        description: '一些访问须知的协议'
    },
    "Feedback": {
        title: "叶果的木屋 | 反馈",
        type: "other",
        description: '给本站作者反馈'
    },
    "History": {
        title: "叶果的木屋 | 历史",
        type: "other",
        description: '我的访问历史'
    },
    "CmdColumn": {
        title: "叶果的木屋 | 指令表",
        type: "other",
        description: '查看各种指令的用法'
    },
    "Setting": {
        title: "叶果的木屋 | 设置",
        type: "other",
        description: "设置你的个人资料"
    },
    "Email": {
        title: "叶果的木屋 | 邮箱",
        type: "other",
        description: "接受和发送站内邮件"
    },
    "Sponsor": {
        title: "叶果的木屋 | 支持",
        type: "other",
        description: "查看为本站提供支持者的名单"
    }
}

export async function initPage() {
    routeListener()
    startTimer()
    updateAspectRatio()
    await navbarFuc.initTheme()
}

export function updatePageInfo(pageName, fullPath) {
    const metaInfo = pageName ?
    pageMetaConfig[pageName] ?? {
        title: 'LeavesBerry',
        type: 'other',
        description: '未在本站详细注册的页面'
    } : {
        title: '叶果的木屋 | 主页',
        type: 'other',
        description: '本站的开始界面'
    } 
    pageState.currentUrl = `${fullPath}`;
    pageState.currentTitle = `${metaInfo.title}`;
    pageState.currentType = `${metaInfo.type}`;
    pageState.currentDesc = `${metaInfo.description}`;
}



