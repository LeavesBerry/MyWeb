<template>
    <div class="page" id="proto-page">
        <div class="slide-page">
            <div class="content-container">
                <div id="sum-box">
                    <p id="proto-title">下面长达1mol的协议的概述,阅完此不视为你已阅读下方协议</p>
                    <div id="proto-text-box">
                        <p class="proto-text" v-for="(item, index) in protoSumList" :key="`${index}-${item}`">•{{ item }}
                        </p>
                    </div>
                </div>
                <div id="detail-box">
                    <p id="proto-title">有1mol字的协议正文</p>
                    <div id="proto-text-box">
                        <p class="proto-text" id="detail-text">{{ protoDetail }}</p>
                    </div>
                </div>
                <div class="blank"></div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { apiRequest, disposeReturn, localDB } from '../utils'
import { ref, onMounted, onUnmounted, toRaw } from 'vue'

const protoSumList = ref([])
const protoDetail = ref("")

function applyProto(data) {

    protoSumList.value = Array.isArray(data?.sum) ? data.sum : []
    protoDetail.value = data?.detail ?? ""
}

async function getProto() {
    async function backFetch() {
        try {
            const res = await fetch('/text/proto.json')
            const data = await res.json() 
            applyProto(data)
            await localDB.setCache("proto_cache", {
                sum: toRaw(protoSumList.value),
                detail: toRaw(protoDetail.value)
            })
        } catch (e) {
            console.log(e)
            const res = await apiRequest.getTextResourse("proto")

            if (!disposeReturn(res)) {
                applyProto(res)
                await localDB.setCache("proto_cache", {
                    sum: toRaw(protoSumList.value),
                    detail: toRaw(protoDetail.value)
                }, 7*24*60*60*1000)
            }    
        }    
    }
    const raw = await localDB.getCache("proto_cache", true)

    if (raw && raw.length !==0) {
        try {
            applyProto(raw)
        }
        catch {
            await backFetch()
            await localDB.deleteCache("proto_cache")
        }
    }
    else {
        await backFetch()
        if (raw) await localDB.deleteCache("proto_cache")
    }
}

onMounted(async () => {
    await getProto()
})

</script>

<style scoped>
#proto-title {
    color: var(--secondary-color);
    font-size: 25px;
    font-weight: 800;
    padding-top: 18.3px;
}

.content-container {
    border-radius: 0;
    border: 6px double #3a251a;
}

#proto-text-box {
    margin-top: 18.3px;
    width: 90vw;
    height: fit-content;
    padding: 20px 0;
    border-top: 1px solid var(--secondary-color);
    border-bottom: 1px solid var(--secondary-color);
}

.proto-text {
    left: 10vw;
    width: 80vw;
    height: fit-content;
    text-align: left;
    color: var(--secondary-color);
    font-size: 15px;
    font-weight: 600;
    
}

#sum-box, #detail-box {
    display: flex;
    flex-direction: column;
    align-items: center;
}

#detail-text {
    white-space: pre-line;
    word-break: break-all;
    word-wrap: break-word;
}
</style>
