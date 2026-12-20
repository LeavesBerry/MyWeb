<template>
	<div class="page" id="announce-page">
		<div class="slide-page">
			<div class="item-box none-select" v-show="!configModule.isConfigClosed">
				<p class="no-item-tip none-select" v-if="currentConfig.length == 0" @click="getAllAnnoInfo">暂无公告( •̀ ω
					•́
					)✧<br>点击此处刷新</p>
				<div class="item" v-for="item in currentConfig" :key="item.id"
					@click="configModule.expandContent(item.id, 'Announce')">
					<p class="item-title">{{ item.title }}</p>
					<p id="anno-date">{{ item.anno_date.split('-')[0] }}年{{ item.anno_date.split('-')[1]
					 }}月{{ item.anno_date.split('-')[2] }}日
					</p>
					<p class="item-desc" id="anno-desc">
                        | {{ item.desc.length > 0 ? item.desc : '未在本站详细注册的界面' }}</p>
				</div>
				<p class="refresh-tip none-select" v-if="currentConfig.length !== 0" @click="getAllAnnoInfo">
					若缺少公告<br>可尝试点击此处刷新界面( •̀ ω •́ )</p>
			</div>
		</div>
		<teleport class="fixed-page" to="#app #app-root">
			<sidebar :type-list="annoTypeList" @change-dir="switchDirConfig"
			v-show="!configModule.isConfigClosed"></sidebar>
			<ExContent></ExContent>
		</teleport>
	</div>

</template>

<script setup>
import api from "../utils/api"
import {
	classifyGroup, currentSidebarConfig, configModule, useHashDetail,
	localDB
} from "../utils/index";
import { ref, onMounted, onUnmounted } from "vue"
import Sidebar from "../components/Sidebar.vue";
import ExContent from "../components/ExContent.vue";

useHashDetail('Announce')

let navList = []
let groupMap = new Map()
const currentConfig = ref([])

const annoTypeList = [
	{ index: 0, typeKey: "all", label: "所有", id: "all" },
	{ index: 1, typeKey: "convention", label: "公约", id: "convention" },
	{ index: 2, typeKey: "update", label: "更新", id: "update" },
	{ index: 3, typeKey: "trailer", label: "预告", id: "trailer" },
	{ index: 4, typeKey: "other", label: "其他", id: "other" }
]

function applyAnnoList(data) {

	const list = Array.isArray(data) ? data : []
	navList = list
	groupMap = classifyGroup(list, 'type')

	const index = currentSidebarConfig.value

	if (index == 0) {
		currentConfig.value = navList
		return
	} 

	for (const item of annoTypeList) {
		if (item.index == index) {
			currentConfig.value = groupMap.get(item.typeKey)
		}
	}
	
	
}

async function getAllAnnoInfo() {
	async function backFetch() {
		const res = await api.get('/api/getAllAnnoInfo')

		applyAnnoList(res.data)
		await localDB.setCache('anno_info_cache', res.data, 24*60*60*1000)
	}
	const raw = await localDB.getCache('anno_info_cache', true)
	if (raw) {
        try {
            applyAnnoList(raw)
        } catch {
            await backFetch()
			await localDB.deleteCache('anno_info_cache')
        }
	}
	else {
		await backFetch()
	}
	
}

function switchDirConfig(sn, type) {
	currentSidebarConfig.value = sn

	if (type === "all") {
		currentConfig.value = navList
		return
	}

	currentConfig.value = groupMap.get(type) ?? []
}

onMounted(async () => {
	currentSidebarConfig.value = 0
	await getAllAnnoInfo()
})

</script>

<style scoped>
#anno-date {
	width: 90%;
	text-align: right;
    white-space: nowrap;
    text-overflow: ellipsis;
	overflow: hidden;
	position: absolute;
	right: 10%;
	top: 50%;
	font-size: 18.3px;
	color: #706048;
}

.item {
	height: 91.4px;
}

@media (min-width: 1px) and (orientation: portrait) {
	.item {
		height: 137.1px;
	}
	#anno-date {
		position: absolute;
		left: 7%;
		top: 65%;
	}
}
</style>
