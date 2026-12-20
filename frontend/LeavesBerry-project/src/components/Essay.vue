<template>
    <div class="page" id="essay-page">
        <div class="slide-page">
			<div class="item-box none-select" v-show="!configModule.isConfigClosed">
				<p class="no-item-tip none-select" v-if="currentConfig.length == 0" @click="jumpTarPage(currentPage)">
                    暂无文章( •̀ ω •́ )✧<br>点击此处刷新</p>
				<div class="item" v-for="item in currentConfig" :key="item.id"
					@click="configModule.expandContent(item.id, `${essayType}`)">
					<p class="item-title">{{ item.title }}</p>
					<p id="essay-date">{{ item.essay_date.split('-')[0] }}年{{ item.essay_date.split('-')[1]
					 }}月{{ item.essay_date.split('-')[2] }}日
					</p>
					<p class="item-desc" id="essay-desc">
                        | {{ item.desc.length > 0 ? item.desc : '未在本站详细注册的界面' }}</p>
				</div>
				<p class="refresh-tip none-select" v-if="currentConfig.length !== 0" @click="jumpTarPage(currentPage)">
					若缺少文章<br>可尝试点击此处刷新界面( •̀ ω •́ )</p>
                <div id="page-jump">
                    <input id="target-page-input" v-model.number="targetPage">
                    <button class="jump-page-button" id="jump-target-button" 
                    @click="jumpTarPage(targetPage)" 
                    :disabled="targetPage.length <= 0 || targetPage < 1 || targetPage > maxPage 
                    || targetPage == currentPage">
                    跳转</button>
                    <button class="jump-page-button" id="jump-forward-button"
                    @click="jumpTarPage(currentPage + 1)" :disabled="currentPage >= maxPage"></button>
                    <button class="jump-page-button" id="jump-backward-button"
                    @click="jumpTarPage(currentPage - 1)" :disabled="currentPage <= 1"></button>
                </div>
			</div>
		</div>
        <teleport class="fixed-page" to="#app #app-root">
			<ExContent></ExContent>
		</teleport>
    </div>
</template>

<script setup>
import ExContent from './ExContent.vue';
import { ref, onMounted, onUnmounted } from 'vue';
import { useHashDetail, apiRequest, configModule, showTips, localDB } from '../utils/index.js';

const maxPage = ref(1)

const props = defineProps({
        essayType: String
    })

const currentPage = ref(1)
const currentTag = 'all'
const currentConfig = ref([])
let essayInfo = {}

const targetPage = ref(currentPage.value)

async function getMaxPage(essayType ,currentTag) {
    if (essayInfo[`maxPage_${currentTag}`] && essayInfo[`maxPage_${currentTag}`] !== 0) {
       maxPage.value = essayInfo[`maxPage_${currentTag}`]
       return
    }

    const res = await apiRequest.getMaxPage(essayType, currentTag)

    maxPage.value = isNaN(res.max_page) ? 0 : res.max_page;
    essayInfo[`maxPage_${currentTag}`] = maxPage.value;
}

function applyEssayList(data, page) {

	const list = Array.isArray(data) ? data : []
    const essayLot = Math.floor((page - 1) /2);

    if (list.length > 0) {
        essayInfo[`${props.essayType}_${essayLot}_${currentTag}`] = list
        void localDB.setCache(`essay_${props.essayType}_info_cache`, essayInfo)
    }

	currentConfig.value = page % 2 == 0 ? list.slice(10, 11) : list.slice(0 ,10)
    currentPage.value = page;
    targetPage.value = page;

}

async function jumpTarPage(page) {

    if (page > maxPage) {
        showTips('已到达最后一页')
        return
    }

    const essayLot = Math.floor((page - 1)/2);

    const essayInfoCache = essayInfo[`${props.essayType}_${essayLot}_${currentTag}`]

    if(!essayInfoCache) {
        const res = await apiRequest.getEssayInfo(props.essayType, essayLot, currentTag)
        applyEssayList(res, page)
        return
    }

    applyEssayList(
        essayInfoCache, page
    )
}

useHashDetail(props.essayType)

onMounted(async() => {
    await getMaxPage(props.essayType, currentTag);
    const raw = await localDB.getCache(`essay_${props.essayType}_info_cache`);
    if (raw) {
        try {
            essayInfo = raw
        } catch {
            essayInfo = {}
        }
    }
    await jumpTarPage(1)
})
</script>

<style scoped>
#essay-date {
	width: 250px;
	text-align: left;
	position: absolute;
	right: 0;
	top: 50%;
	font-size: 18.3px;
	color: #706048;
}

.item-box {
    width: 90vw;
    position: absolute;
    left: 5vw;
}

.item {
    width: 90vw;
	height: 91.4px;
}

#page-jump {
    margin-top: 10px;
    margin-bottom: 20px;
    position: relative;
    width: 150px;
    height: 25px;
}

#target-page-input {
    position: absolute;
    top: -1.5px;
    left: 41px;
    height: 28px;
    width: 40px;
    border: 2px solid var(--secondary-color);
    border-radius: 4px 0 0 4px;
    padding: 0 3px;
    background-color: #dacfb1c6;
    color: var(--secondary-color);
}

.jump-page-button {
    width: 25px;
    height: 25px;
    background-color: var(--secondary-color);
    border: none;
    position: absolute;
    top: 0;
    box-shadow: none;
    outline: none;
}

.jump-page-button:disabled {
    background-color: #dacfb1c6;
}

#jump-forward-button {
    right: 5px;
    clip-path: polygon(0 0, 100% 50%, 0 100%);
}

#jump-backward-button {
    left: 5px;
    clip-path: polygon(100% 0, 0 50%, 100% 100%);
}

#jump-target-button {
    height: 28px;
    top: -1.5px;
    left: 81px;
    border-radius: 0 4px 4px 0;
    font-size: 10px;
    text-align: center;
    color: var(--primary-color);
    border: 2px solid var(--secondary-color);
    border-left: none;
}

#jump-target-button:disabled {
    color: var(--secondary-color);
}

@media (min-width: 1px) and (orientation: portrait) {
	.item {
		height: 137.1px;
	}
	#essay-date {
		position: absolute;
		left: 7%;
		top: 65%;
	}
}
</style>