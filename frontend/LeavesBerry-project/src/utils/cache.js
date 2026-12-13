import { openDB } from 'idb'
import api from "./api";
import { disposeReturn } from './request';

const DB_NAME = 'CacheDB';
const DB_VERSION = 1;

const getDB = async() => {
    const db = await openDB(DB_NAME, DB_VERSION, {
        upgrade(db) {
            const cacheStore = db.createObjectStore('cache', {
                keyPath: 'key'
            });
            cacheStore.createIndex('expireAt', 'expireAt');
            cacheStore.createIndex('createAt', 'createAt');
        }
    })
    return db
}

export const localDB = {
    async setCache(key, value, ttl = 0) {
        const db = await getDB()
        const createAt = Date.now()
        const expireAt = ttl === 0 ? 0 : Date.now() + ttl;
        await db.put('cache', {
            key,
            value,
            expireAt,
            createAt
        });
    },

    async getCache(key, checkUpdate = false) {
        const db = await getDB()
        const row = await db.get('cache', key);
        if (!row) return null;
        if (checkUpdate) {
            const createAt = row.createAt
            let updateColumn = await db.get('cache', 'updateColumn')
            updateColumn = updateColumn.value
            const updateAt = updateColumn[key]
            if (isFinite(updateAt) && updateAt > createAt) {
                await db.delete('cache', key)
                return null
            }
        }
        const now = Date.now()
        if (row.expireAt !== 0 && row.expireAt < now) {
            await db.delete('cache', key)
            return null
        }
        return row.value
    },

    async deleteCache(key) {
        const db = await getDB()
        await db.delete('cache', key)
    },

    async clearExpiredCache() {
        const db = await getDB()
        const now = Date.now()
        const expiredKeys = await db.getAllKeysFromIndex(
            'cache',
            'expireAt',
            IDBKeyRange.upperBound(now)
        );
        const tx = db.transaction('cache', 'readwrite');
        for (const key of expiredKeys) {
            await tx.store.delete(key);
        }
        await tx.done;
    },


    async getUpdateColumn() {
        const res = await api.get('/api/getUpdateColumn')
        const data = res.data
        if(!disposeReturn(res)) {
            await this.setCache("updateColumn", data,  7*24*60*60*1000)
        }
    }
}
