import { watch } from "vue"
import { localDB } from "./cache"

const timers = {}

async function save(key, value, ttl = 0) {
    await localDB.setCache(key, value, ttl)
}

async function saveDelay(key, value, delay, ttl = 0) {
    clearTimeout(timers[key])
    timers[key] = setTimeout(async () => {
        await save(key, value, ttl)
        delete timers[key]
    }, delay)
}

export async function restorePersist(state, config) {
    for (const [field, option] of Object.entries(config)) {
        const key = option.key ?? field
        const rawValue = await localDB.getCache(key)
        if (rawValue === null) continue
        try {
            state[field] = rawValue
        } catch (error) {
            console.warn(`[persist] 恢复字段 "${field}" 失败`, error)
            await localDB.deleteCache(key)
        }
    }
}

export async function setupPersist(state, config) {
    for (const [field, option] of Object.entries(config)) {
        if (option.type === "rare") continue
        const key = option.key ?? field
        if (option.type === "frequent") {
            watch(
                () => state[field],
                async value => await save(key, value, option.ttl),
                { deep: option.deep ?? false }
            )
            continue
        }
        if (option.type === "burst") {
            watch(
                () => state[field],
                async value => await saveDelay(
                    key,
                    value,
                    option.delay ?? 1000,
                    option.ttl
                ),
                { deep: option.deep ?? false }
            )
        }
    }
}

export async function updatePersistFields(state, values, config) {
    const result = {
        updated: [],
        skipped: []
    }
    for (const [field, value] of Object.entries(values)) {
        const option = config[field]
        if (!option) {
            console.warn(`[persist] 字段 "${field}" 没有持久化配置`)
            result.skipped.push(field)
            continue
        }
        state[field] = value
        if (option.type !== "rare") {
            result.updated.push(field)
            continue
        }
        try {
            await save(option.key ?? field, value, option.ttl)
            result.updated.push(field)
        } catch (error) {
            console.error(`[persist] 保存字段 "${field}" 失败`, error)
            result.skipped.push(field)
        }
    }
    return result
}

export async function removePersistFields(fields, config) {
    const fieldList = Array.isArray(fields) ? fields : [fields]
    for (const field of fieldList) {
        const option = config[field]
        if (!option) continue
        const key = option.key ?? field
        await localDB.deleteCache(key)
        clearTimeout(timers[key])
        delete timers[key]
    }
}

export const persistConfig = {
    isLogined: {
        type: "rare",
        ttl: 60 * 60 * 1000 * 24,
    },
    userName: {
        type: "rare", 
        ttl: 60 * 60 * 1000 * 24,
    },
    userId: {
        type: "rare",
        ttl: 60 * 60 * 1000 * 24,
    },
    userEmail: {
        type: "rare",
        ttl: 60 * 60 * 1000 * 24,
    },
    bio: {
        type: "rare",
        ttl: 60 * 60 * 1000 * 24,
    },
    userAccessToken: {
        type: "rare",
        ttl: 60 * 60 * 1000 * 24,
    },
    avatarUrl: {
        type: "rare",
        ttl: 60 * 60 * 1000 * 24,
    },
    level: {
        type: "rare",
        ttl: 60 * 60 * 1000 * 24,
    },
    xp: {
        type: "burst",
        delay: 500,
        ttl: 60 * 60 * 1000 * 24,
    }
}
