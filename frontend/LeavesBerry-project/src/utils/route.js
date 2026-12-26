import { nextTick, watch, onMounted, onUnmounted } from "vue";
import { useRoute } from "vue-router";
import router, { preloadPageComponent } from "../router";
import { configModule } from "./config";
import { updatePageInfo } from "./page";
import { navbarFuc } from "./navbar";
import NProgress from 'nprogress'


export function routeListener() {
    const route = useRoute();
    watch(
        () => route.fullPath,
        (newPath) => {
            
            updatePageInfo(route.params.page, `${newPath}`);
            navbarFuc.initColl(newPath)
            
        },
        { flush: "sync", immediate: true }
    );
}

async function prepareTargetPage(target) {
    const resolved = router.resolve(target);

    NProgress.start()
    if (resolved.name === "AutoPage") {
        await preloadPageComponent(resolved.params.page);
    }
    NProgress.done()
}

export function useHashDetail(field) {

    onMounted(async() => {
        const hash = window.location.hash
        if(hash.startsWith("#?config_index=")) {
            const itemId = hash.split("=")[1]
            await nextTick()
            await configModule.expandContent(itemId, field)
        }
    })

    onUnmounted(async() => {
        configModule.isContentExpanded = false;
        configModule.isConfigClosed = false;
    })

    const onPop = async() => {
        const hash = window.location.hash
        if(!hash || !hash.startsWith("#?config_index=")) {
            await configModule.hideContent()
        }
        else {
            const itemId = hash.split("=")[1]
            await nextTick()
            await configModule.expandContent(itemId, field)
        }
    }

    window.addEventListener('popstate', onPop)

    onUnmounted(async() => {
        window.removeEventListener('popstate', onPop)
    })
}

export function useGoPage() {

    async function goPage(url) {
        try {
            // 1. 旧页面保持显示，先下载并解析目标页面组件
            await prepareTargetPage(url);

            // 2. 目标组件 ready 后才真正改变路由
            await router.push(url);

            // 3. 等待 Vue 完成本轮 DOM patch。
            //    此时 transition 中的新节点已经包含目标页面 DOM。
            await nextTick();

            return true;
        } catch (e) {
            NProgress.done()
            console.error("Navigation failed:", e);
            return false;
        }
    }
    

    function backPage() {
        router.back();
    }

    async function goPageByName(routeName, params) {
        try {
            const target = { name: routeName, params };

            await prepareTargetPage(target);
            await router.push(target);
            await nextTick();

            return true;
        } catch (e) {
            console.error("Navigation by name failed:", e);
            return false;
        }
    }

    return { goPage, backPage, goPageByName };
}
