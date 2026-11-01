<template>
    <div class="expandable-textarea" :class="customClass">
        <p class="expandable-textarea-title" :class="titleClass">{{ title }}</p>
        <button @click="toggleText" :class="buttonClass">
            <div class="expand-textarea-icon" 
            :style="{ transform: isTextExpanded ? 'rotate(180deg)' : '' }"></div>
        </button>
        <p class="expandable-textarea-content" :class="contentClass" v-show="isTextExpanded">{{ text }}</p>
    </div>

</template>

<script setup>
import { ref } from 'vue';

let isTextExpanded = ref(false)

const props = defineProps({
    title: {
        type: String,
        required: true,
        default: () => "未知"
    },
    text: {
        type: String,
        required: true,
        default: () => "未知"
    },
    customClass: String,
    titleClass: String,
    buttonClass: String,
    contentClass: String
});

function toggleText() {
    isTextExpanded.value = !isTextExpanded.value
}
</script>

<style scoped>
.expandable-textarea .expandable-textarea-content {
    word-break: break-all;
    word-wrap: break-word;
    white-space: pre-line;
    height: auto;
    overflow: visible;
}

.expandable-textarea:active {
    transform: none;
}

.expand-textarea-icon {
    background-color: #3a251a;
    margin-top: 8px;
    width: 14px;
    height: 14px;
    margin-right: 10px;
    clip-path: polygon(50% 100%, 100% 0%, 0% 0%);
    transition: transform 0.2s ease-out;
}
</style>