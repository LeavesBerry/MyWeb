<template>
    <div class="sidebar">
        <button class="sidebar-config" v-for="item in typeList" :key="item.index" 
            :id="'sidebar-' + item.id" :class="{ activediv: currentSidebarConfig === item.index }"
            @click="handleItemClick(item.index, item.typeKey)">
            <span class="sidebar-config-text"
            :class="{ activespan: currentSidebarConfig === item.index }"
            :data-text="`❖${item.label}❖`">❖{{ item.label }}❖</span>
        </button>
    </div>

</template>
<script setup>
import { currentSidebarConfig, configModule } from '../utils/index';
const props = defineProps({
    typeList: {
        type: Array,
        required: true,
        default: () => []
    }
})
const emit = defineEmits(["changeDir"])
function handleItemClick(sn, type) {
    if (!configModule.isContentExpanded) {
        currentSidebarConfig.value = sn;
        emit("changeDir", sn, type)
    }

}
</script>

<style scoped>
.sidebar {
    width: var(--sidebar-width);
    height: calc(100vh - var(--navbar-height));
    position: fixed;
    top: var(--navbar-height);
    background-color: var(--primary-color);
    left: 0;
    box-shadow: 0 10px 25px rgba(180, 145, 80, 1);
    z-index: 15;
    overflow-y: auto;
    display: flex;
    align-items: center;
    flex-direction: column;
}

.sidebar * {
    -webkit-user-select: none;
    user-select: none;
    flex-shrink: 0;
}

.sidebar::-webkit-scrollbar-track {
	background-color: var(--primary-color);
	width: 2px;
}

.sidebar::-webkit-scrollbar-thumb {
	background-color: var(--secondary-color);
	width: 2px;
}

.sidebar-config {
    width: calc(0.75 * var(--sidebar-width));
    height: fit-content;
    background-color: var(--primary-color);
    border: 1px solid var(--secondary-color);
    border-radius: 13.7px;
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: 9.14px;
    position: relative;
    overflow: hidden;
    padding: 15px 0;
}

.sidebar-config-text {
    position: relative;
    white-space: nowrap;
    display: inline-block;
    height: fit-content;
    z-index: 2;
    color: var(--secondary-color);
    font-size: 16px;
    font-weight: 600;
    position: relative;
    margin-top: 5%;
    overflow: hidden;
    letter-spacing: 10px;
    transition: color 0.3s ease;
    text-align: center;
    writing-mode: vertical-rl;
    text-orientation: upright;
}

.sidebar-config::before {
    content: "";
    position: absolute;
    inset: 0;
    background-color: var(--secondary-color);
    clip-path: inset(0 100% 0 0);
    transition: clip-path 0.4s ease-out;
    z-index: 1;
}

.sidebar-config-text::after {
    content: attr(data-text);
    position: absolute;
    height: fit-content;
    margin-top: 5%;
    top: 0;
    left: 0;
    color: var(--primary-color);
    clip-path: inset(0 100% 0 0);
    transition: clip-path 0.4s ease-out;
    z-index: 10;
}

.sidebar-config.activediv::before, .sidebar-config-text.activespan::after {
    clip-path: inset(0 0 0 0);
}


@media (min-width: 1px) and (orientation: portrait) {
	.sidebar-config-text {
        font-size: 13.7px;
        letter-spacing: 2.5px;
    }
}
</style>