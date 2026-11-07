<template>
    <div class="page" id="essay-page">
        <div class="slide-page">
			<div class="item-box none-select" v-show="!configModule.isConfigClosed">
				<p class="no-item-tip none-select" v-if="currentConfig.length == 0" @click="getCurEssayInfo(currentPage)">
                    暂无公告( •̀ ω •́ )✧<br>点击此处刷新</p>
				<div class="item" v-for="item in currentConfig" :key="item.id"
					@click="configModule.expandContent(item.id, `${essayType}`)">
					<p class="item-title">{{ item.title }}</p>
					<p id="essay-date">{{ item.essay_date.split('-')[0] }}年{{ item.essay_date.split('-')[1]
					 }}月{{ item.essay_date.split('-')[2] }}日
					</p>
					<p class="item-desc" id="essay-desc">
                        | {{ item.desc.length > 0 ? item.desc : '未在本站详细注册的界面' }}</p>
				</div>
				<p class="refresh-tip none-select" v-if="currentConfig.length !== 0" @click="getCurEssayInfo(currentPage)">
					若缺少公告<br>可尝试点击此处刷新界面( •̀ ω •́ )</p>
                <div id="page-jump">
                    <input id="target-page-input" v-model.number="targetPage">
                    <button class="jump-page-button" id="jump-target-button" 
                    @click="jumpTarPage(targetPage)" 
                    :disabled="targetPage.length <= 0 || targetPage < 1 || targetPage > maxPage"></button>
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
import { ref } from 'vue';
import { useHashDetail } from '../utils/index.js';

const maxPage = ref(1)

const currentPage = ref(1)
const currentConfig = ref([])

const targetPage = ref(currentPage.value)
function jumpTarPage(page) {

}

const props = defineProps({
        essayType: String
    })

useHashDetail(essayType)
</script>