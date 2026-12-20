<template>
	<div class="page" id="cmd-column-page">
		<div class="slide-page">
			<div class="item-box">
				<ExTextarea v-for="item in currentContent" :key="item.id ?? item.cmd" :title="item.cmd" :text="item.des"
					custom-class="item" title-class="textarea-title" button-class="textarea-button"
					content-class="textarea-content">
				</ExTextarea>
				<p class="no-item-tip none-select" v-if="currentContent.length == 0">暂无该类指令( •̀ ω •́ )✧</p>
				<!--直接用refresh-tip更方便-->
				<p class="refresh-tip none-select" v-if="currentContent.length !== 0">更多指令,敬请期待( •̀ ω •́ )✧</p>
			</div>
		</div>
		<teleport class="fixed-page" to="#app #app-root">
			<Sidebar :type-list="cmdTypeList" @change-dir="switchDirConfig"></Sidebar>
		</teleport>
	</div>

</template>

<script setup>
import Sidebar from '../components/Sidebar.vue';
import ExTextarea from '../components/ExTextarea.vue';
import { ref, onMounted, onUnmounted } from 'vue';
import {
	currentSidebarConfig, classifyGroup,
	apiRequest, disposeReturn,
	localDB
} from '../utils/index';

let navList = []
let currentContent = ref([])
let groupMap = new Map()

const cmdTypeList = [
	{ index: 0, typeKey: "all", label: "所有", id: "all" },
	{ index: 1, typeKey: "route", label: "路由", id: "route" },
	{ index: 2, typeKey: "print", label: "打印", id: "print" },
	{ index: 3, typeKey: "test", label: "调试", id: "test" },
	{ index: 4, typeKey: "cache", label: "缓存", id: "cache" },
	{ index: 5, typeKey: "other", label: "其他", id: "other" }
]

function applyCmdList(data) {

	const list = Array.isArray(data) ? data : []
	navList = list
	groupMap = classifyGroup(list, "type")
	const index = currentSidebarConfig.value
	
	if (index == 0) {
		currentContent.value = navList
		return
	} 

	for (let item of collTypeList) {
		if (item.index == index) {
			currentContent.value = groupMap.get(item.typeKey)
		}
	}
	
}

async function getAllCmdInfo() {
	async function backFetch() {
		try {
			const res = await fetch('/text/cmd_column.json')
			const data = await res.json()
			applyCmdList(data)		
			localDB.setCache("cmd_info_cache", data, 7*24*60*60*1000)
		} catch {
			const res = await apiRequest.getTextResourse("cmdInfoList")

			if (!disposeReturn(res)) {
				applyCmdList(res)
				localDB.setCache("cmd_info_cache", res)
			}
		}
	}
	const raw = await localDB.getCache("cmd_info_cache", true)

	if (raw) {
		try {
			applyCmdList(raw)
		}
		catch {
			await backFetch()
			await localDB.deleteCache("cmd_info_cache")
		}
	}
	else {
		await backFetch()
	}	
}

function switchDirConfig(sn, type) {
	currentSidebarConfig.value = sn;

	if (type === "all") {
		currentContent.value = navList
		return
	}

	currentContent.value = groupMap.get(type) ?? []
}

onMounted(async () => {
	currentSidebarConfig.value = 0
	await getAllCmdInfo()
})
</script>

<style>
#cmd-column-page .item {
	height: auto;
	flex-direction: column;
	padding-top: 4.6px;
	padding-bottom: 9.1px;
}

#cmd-column-page .textarea-title {
	width: fit-content;
	height: auto;
	font-size: 27.2px;
	color: var(--secondary-color);
	font-weight: 800;
	
	position: relative;
	top: 0;
	left: 7%;
}

#cmd-column-page .textarea-button {
	position: absolute;
	right: 5%;
	top: -9.1px;
	height: 45.7px;
	width: auto;
	background: none;
	border: none;
	font-size: 45.7px;
	font-weight: 500;
	
	color: var(--secondary-color);
}

#cmd-column-page .textarea-content {
	position: relative;
	left: 7%;
	top: 8px;
	width: 86%;
	height: fit-content;
	padding-top: 1.5px;
	border-top: 1px solid var(--secondary-color);
	color: var(--secondary-color);
	text-align: left;
}
</style>
