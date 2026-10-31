<template>
    <div class="hidden-container" :style="{
        position:
            configModule.isContentExpanded ? 'absolute' : 'fixed'
    }">
        <div class="content-container" :style="{
            transform: configModule.isContentExpanded ?
                'translateY(calc(-120vh + var(--navbar-height) + 18.3px' : 'none'
        }">
            <button class="hide-content-button none-select" @click="configModule.hideContent()">×</button>
            <p class="content-title">{{ configModule.contentTitle }}</p>
            <div class="title-content-divider"></div>
            <div class="content-html" v-html="configModule.contentHtml"></div>
            <div class="blank"></div>
        </div>
    </div>
</template>

<script setup>
import { configModule, du } from '../utils';
</script>

<style scoped>
.hidden-container {
    position: fixed;
    top: 120vh;
    left: 2.5vw;
    width: 95vw;
    height: 20px;
    z-index: 10;
}

.content-container {
    position: relative;
    top: 0;
    left: 0;
    width: 95vw;
    box-shadow: 8px 10px 25px rgb(180, 145, 80, 1);
    background-color: var(--primary-color);
    border-radius: 8px;
    border: 6px double #3a251a;
    box-sizing: border-box;
    transition: transform 0.5s cubic-bezier(0.34,1.56,0.64,1);
    justify-content: center;
    align-items: center;
    flex-direction: column;
    display: flex;
}

.content-title {
    width: auto;
    font-size: 36.56px;
    color: var(--secondary-color);
    font-weight: 800;
    
    padding-top: 27.2px;
    padding-bottom: 27.2px;
}

.content-html {
    width: 68vw;
    height: fit-content;
    padding-top: 27.2px;
    word-break: break-all;
    word-wrap: break-word;
    white-space: pre-line;
    padding-bottom: 20px;
    text-align: left;
}

.hide-content-button {
    position: absolute;
    top: 20.6px;
    right: 5%;
    font-size: 36.56px;
    background-color: rgba(0, 0, 0, 0);
    border: none;
    color: var(--secondary-color);
}

.title-content-divider {
    width: 84vw;
    height: 0;
    border: 1px solid var(--secondary-color);
}

#app .content-html * {
    font-size: 20px;
    font-weight: 400;
    line-height: 1.7;
    
    color: var(--secondary-color);
}

#app .content-html h1 {
    font-size: 2rem;
    font-weight: 800;
    margin: 1.2rem 0 0.6rem;
}

#app .content-html h2 {
    font-size: 1.6rem;
    font-weight: 600;
    margin: 1rem 0 0.5rem;
}

#app .content-html h3 {
    font-size: 1.3rem;
    font-weight: 600;
    margin: 0.8rem 0 0.4rem;
}

#app .content-html p {
    margin: 0.7rem 0;
}

#app .content-html strong {
    font-weight: 600;
}

#app .content-html em {
    font-style: italic;
}

#app .content-html s {
    color: #888;
}

#app .content-html code {
    background: #dacfb1c6;
    color: #83604dc1;
    padding: 2px 6px;
    font-weight: 600;
    border-radius: 8px;
    font-family: monospace;
}

#app .content-html img {
    width: 100%;
    height: auto;
    border-radius: 4px;
    border-left: 0.5vw solid var(--thirdary-color);
    box-sizing: border-box;
    margin: 2rem 0;
}

@media (prefers-color-scheme: dark){
	#app .content-html code {
        background: #83604dc1;
        color: #dacfb1c6;
    }
}
</style>