<template>
	<div class="slide-page">
		<div class="home-page">
			<div id="home-decoration-box">
				<Logo logo-class="home-logo" :width="logoSize" :height="logoSize"></Logo>
				<span v-for="index in 6" class="home-star none-select" :id="`home-s${index}`"
				:key="index">✦</span>
			</div>
			<div class="home-divider" id="home-d1"></div>
			<div class="home-divider" id="home-d2"></div>
			
		</div>
	</div>
</template>

<script setup>
import Logo from '../components/Logo.vue';
import { ref } from 'vue';
import { isPortrait } from '../utils/index.js';

const logoSize = ref(isPortrait.value ? '10vh' : '20vh')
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

#home-icon-box {
	width: 100vw;
	height: 6vh;
	position: relative;
	margin-top: 2.5vh;
	display: flex;
	justify-items: center;
	justify-content: center;
}
 
.home-icon {
	height: 40vh;
	width: auto;
	margin: 0 calc(2 * var(--design-vh, 4.57px));
	display: flex;
	transition: scale 0.3s ease;	
}

.home-icon:hover {
	transform: scale(1.05);
}
</style>