<template>
    <div class="page" id="sponsor-page">
		<div class="slide-page">
            <div class="content-container">
                <p>为本站运行费用提供支持者的名单</p>
                <p>按名称首字母排序</p>
            </div>
            <div id="sponsor-box">
                <div class="sponsor-card" v-for="item, index in sponsorList" :key="index">
                    <p>{{ item }}</p>
                    <div id="sponsor-card-decoration" :style="{backgroundColor: sponsorColorMap[item] 
                        ?? 'var(--secondary-color)'}"></div>
                </div>
            </div>
            <div class="blank"></div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { localDB } from '../utils'

const sponsorList = ref([])
const sponsorColorMap = ref({})

function applySponsorList(data) {

	const map = Object.prototype.toString.call(data) === '[object Object]' ? data : {}

    sponsorColorMap.value = map

    let list = []

    for (const key in map) {
        list.push(key)
    }
    sponsorList.value = list
}

async function getSponsor() {
    async function backFetch() {
        try {
            const res = await fetch('/text/sponsor_list.json')
            const data = await res.json()
            applySponsorList(data)
            await localDB.setCache("sponsor_cache", data)
        } catch {
            const res = await apiRequest.getTextResourse("sponsorList")

            if (!disposeReturn(res)) {
                applySponsorList(res)
                await localDB.setCache("sponsor_cache", JSON.stringify(res))
            }
        }    
    }
    const raw = await localDB.getCache('sponsor_cache', true)

    if (raw && raw.length !== 0) {
        try {
            applySponsorList(raw)
        } catch {
            await backFetch()
            await localDB.deleteCache('sponsor_cache')
        }
    }
    else {
        await backFetch()
        if (raw) await localDB.deleteCache('sponsor_cache')
    }
}

onMounted(async() => {
    await getSponsor()
})
</script>

<style scoped>
#sponsor-box {
    position: absolute;
    margin-top: 5vh;
    padding-bottom: 30px;
    left: 2.5vw;
    width: 95vw;
    display: grid;
    gap: 3vw;
    grid-template-columns: 1fr 1fr 1fr;
}

.sponsor-card {
    height: 114.3px;
    border-radius: 36.56px;
    background-color: var(--primary-color);
    box-shadow: 8px 10px 25px rgb(180, 145, 80, 1);
    border: none;
    overflow: hidden;
    box-sizing: border-box;
    position: relative;
    overflow: hidden;
}

.sponsor-card p {
    font-size: 36.6px;
    color: var(--secondary-color);
    font-weight: 800;
    
    position: absolute;
    top: 20%;
    left: 8%;
}

.sponsor-card #sponsor-card-decoration {
    position: absolute;
    right: -13%;
    top: 65%;
    transform: rotate(-15deg);
    width: 150%;
    height: 20%;
}

.content-container {
    height: 11vh;
    padding-bottom: 20px;
    margin-top: 9.14px;
    justify-items: center;
}

.content-container p {
    color: var(--secondary-color);
    height: 12px;
    font-size: 25px;
    font-weight: 600;
    
    padding: 15px 0;
}

@media (min-width: 1px) and (orientation: portrait) {
	.sponsor-card p {
        font-size: 18.3px;
    }
}
</style>