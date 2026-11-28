<template>
	<div class="slide-page">
		<div class="home-page">
			<div id="home-decoration-box">
				<Logo logo-class="home-logo" :width="logoSize" :height="logoSize"></Logo>
				<span v-for="index in 6" class="home-star none-select" :id="`home-s${index}`"
				:key="index">✦</span>
			</div>
			<div class="home-divider" id="home-d1"></div>
			<div id="home-link-box">
				<div class="home-link none-select" v-for="item in linkList" :key="item.index"
				@click="goPage(item.page)">
					<span class="home-link-label">•{{ item.label }}•</span>
					<img class="home-link-icon" :src="`/icon/${item.typeKey}.png`">
				</div>
			</div>
			<div class="home-divider" id="home-d2"></div>
			
		</div>
	</div>
</template>

<script setup>
import Logo from '../components/Logo.vue';
import { useGoPage } from '../utils/index.js';

const { goPage, backPage, goPageByName } = useGoPage()

const logoSize = '20vh'

const linkList = [
	{ index: 0, typeKey: "mcMod", label: "模 组", page: "McMod" },
	{ index: 1, typeKey: "music", label: "音 乐", page: "Music" },
	{ index: 2, typeKey: "essay", label: "文 章", page: "Article" },
	{ index: 3, typeKey: "note" , label: "随 笔", page: "Pass" },
	{ index: 4, typeKey: "drawLot", label: "占 卜", page: "DrawLots" } 
]
</script>

<style>
.home-logo {
	position: absolute;
	top: 50%;
	left: 50%;
	transform: translateY(-50%) translateX(-50%);
	user-select: none;
	-webkit-user-select: none;
}
</style>
<style scoped>
#home-decoration-box {
	position: absolute;
	top: var(--navbar-height);
	width: 100vw;
	height: 30vh;
}

.home-divider {
	width: 100vw;
	height: 0;
	border-top: 5px double var(--secondary-color);
	position: relative;
}

#home-d1 {
	margin-top: calc(30vh + var(--navbar-height));
}

#home-d2 {
	margin-top: 37vh;
}

.home-star {
	position:absolute;
	top: 50%;
	transform: translateY(-50%);
	font-size: 6vh;
	color: var(--secondary-color);
}

#home-s1 {
	position: absolute;
	left: 8vw;
}

#home-s2 {
	position: absolute;
	left: 32vw;
	opacity: 1;
}

#home-s3 {
	position: absolute;
	left: 20vw;
}

#home-s4 {
	position: absolute;
	right: 8vw;
}

#home-s5 {
	position: absolute;
	right: 20vw;
}

#home-s6 {
	position: absolute;
	right: 32vw;
	opacity: 1;
}

@media (min-width: 1px) and (orientation: portrait) {
	#home-s2,#home-s6{
		opacity: 0;
	}
}

@media screen and (max-aspect-ratio: 0.47/1) {
	#home-s3,#home-s5{
		opacity: 0;
	}
}

@media screen and (max-aspect-ratio: 0.361/1) {
	#home-s1,#home-s4{
		opacity: 0;
	}
}

#home-link-box {
	position: absolute;
	top: calc(30vh + var(--navbar-height) + 5px);
	left: 0;
	height: 37vh;
	width: 100vw;
	display: flex;
	justify-content: center;
	align-items: center;
	overflow-x: auto;
	
}

.home-link {
	cursor: pointer;
	background: var(--primary-color);
	border-left: 3px double var(--secondary-color);
	border-right: 3px double var(--secondary-color);
	border-top: 10px solid var(--secondary-color);
	border-bottom: 10px solid var(--secondary-color);
	box-sizing: border-box;
	box-shadow: 8px 10px 25px rgb(180, 145, 80, 1);
	height: 90%;
	width: 8vh;
	margin: 0 15px;
	display: flex;
	justify-content: center;
}

.home-link-label {
	position: absolute;
	top: 12%;
	font-family:  monospace;
	color: var(--secondary-color);
	font-size: 4vh;
	text-align: center;
	writing-mode: vertical-rl;
	text-orientation: upright;
}

.home-link-icon {
	position: absolute;
	top: 80%;
	width: 3vh;
}

.home-link:hover {
	border-top: 3px double var(--secondary-color);
	border-bottom: 3px double var(--secondary-color);
	transform: translateY(-3%);
	transition: transform 0.1s ease;
}
</style>