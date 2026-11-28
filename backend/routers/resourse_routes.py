from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from limiter_config import limiter

from cache import cache
from config import CACHE_TTL_LONG
from database import get_db
from exceptions import APIError
from models import TextRes, UpdateColumn
from schemas import TextResRequest

router = APIRouter()


@router.post("/api/getTextResourse")
@limiter.limit("10/10seconds")
async def get_text_resourse(request: Request, data: TextResRequest, db: AsyncSession = Depends(get_db)):
    cache_key = cache.build_key("text_res", data.text_name)

    async def load_text():
        stmt = select(TextRes).where(TextRes.name == data.text_name)
        res = await db.execute(stmt)
        text_res = res.scalars().first()
        if not text_res:
            raise APIError("未找到文本")
        return text_res.text

    result = await cache.remember(cache_key, load_text, CACHE_TTL_LONG)
    return JSONResponse(result)

@router.get("/api/getUpdateColumn")
@limiter.limit("10/10seconds")
async def get_update_column(request: Request, db: AsyncSession = Depends(get_db)):
    cache_key = cache.build_key("update_column")

    async def load_update_column():
        stmt = select(UpdateColumn)
        res = await db.execute(stmt)
        update_column = res.scalars().all()
        if not update_column:
            raise APIError("更新失败")
        return {
                item.field: item.update_time for item in update_column
            } 

    result = await cache.remember(cache_key, load_update_column, CACHE_TTL_LONG)
    return JSONResponse(result)
